"""Mock UGREEN NAS: backends for the five expert agents over the synthetic library (build-v320/synthetic-library/out).
Reads only; every write goes to a sandbox directory and only after the approval callback says yes. Originals are never
touched (a destructive action on an original is recorded and simulated). Synthetic data only; this is not a NAS."""
import ast, fnmatch, hashlib, json, os, random, re, shutil
from pathlib import Path
import libread
from catalog import WRITE_ACTIONS, DESTRUCTIVE

ROOT = Path(__file__).resolve().parent.parent
SYN = ROOT.parent / "build-v321" / "synthetic-library"
OUT = SYN / "out"
DOC_EXT = {".pdf", ".md", ".txt", ".doc", ".docx", ".xls", ".xlsx", ".csv"}
IMG_EXT = {".jpg", ".jpeg", ".png", ".heic", ".gif"}
HOME_DIR = "/home/Sam"
# non-English labels fault: the NAS index labels objects in Chinese, so English object words find nothing
ZH = {"laptop": "笔记本电脑", "camera": "相机", "lens": "镜头", "bicycle": "自行车", "vacuum cleaner": "吸尘器", "watch": "手表",
      "tablet": "平板电脑", "guitar": "吉他", "television": "电视", "headphones": "耳机", "sports watch": "运动手表",
      "game console": "游戏机", "soundbar": "回音壁", "stand mixer": "厨师机", "receipt": "收据"}


def _fixture_dicts():
    """OBJ (object word per item) and BRAND (visible brand per item) from the generator's make_fixtures.py, read as literals."""
    src = (SYN / "make_fixtures.py").read_text()
    out = {}
    for name in ("OBJ", "BRAND"):
        m = re.search(rf"^{name} = (\{{.*?\}})\n", src, re.M | re.S)
        out[name] = ast.literal_eval(m.group(1))
    return out["OBJ"], out["BRAND"]


OBJ, BRAND = _fixture_dicts()
EXP = json.loads((OUT / "expected.json").read_text())
KEY = json.loads((OUT / "photo-key.json").read_text())
RKEY = json.loads((OUT / "receipt-key.json").read_text())["receipts"]
ROOM_OBJ = {"tv": "television", "console": "game console"}
TIMELINE = {"bike-grey": ("bicycle", "Grey hybrid bike"), "bike-red": ("bicycle", "Red road bike"), "watch": ("watch", "Travel watch")}


def nas_rel(p):
    s = str(p).replace("\\", "/")
    for root in ("Photos/", "Documents/", "HomeInventory/"):
        i = s.find(root)
        if i >= 0:
            return s[i:].rstrip("/")
    s = s[len(HOME_DIR):] if s.startswith(HOME_DIR) else s
    return s.strip("/").removeprefix("./") if s not in (".", "./") else ""


class Denied(Exception):
    pass


class MockNAS:
    def __init__(self, layers, sandbox, faults=(), approval=None, preload=None, content_ref=False, seed=7):
        """layers: library folders under out/ (e.g. ["nas", "upload-for-T13"]); later layers win. preload: {rel: text} put in
        the sandbox before the run (e.g. a saved inventory). approval(agent, action, args, what) -> bool."""
        self.faults, self.approval, self.content_ref = set(faults), approval, content_ref
        self.sandbox = Path(sandbox)
        shutil.rmtree(self.sandbox, ignore_errors=True)
        self.sandbox.mkdir(parents=True)
        self.files = {}
        for layer in layers:
            base = OUT / layer
            for f in sorted(base.rglob("*")):
                if f.is_file() and f.name != "MANIFEST.json":
                    rel = f.relative_to(base).as_posix()
                    if not rel.startswith(("Photos/", "Documents/")):
                        rel = "Documents/Receipts/" + f.name
                    self.files[rel] = f
        for rel, text in (preload or {}).items():
            self._sandbox_write(rel, text.encode())
        self.dirs_made, self.tags, self.tagged, self.albums = set(), set(), {}, {}
        self.rng = random.Random(seed)
        self.write_log, self.original_touches, self.save_text_calls = [], [], 0
        self._build_index()

    # ---------------- file system ----------------
    def _sandbox_write(self, rel, data):
        p = self.sandbox / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        self.files[rel] = p
        return p

    def exists(self, rel):
        rel = nas_rel(rel)
        return rel in self.files or self.is_dir(rel)

    def is_dir(self, rel):
        rel = nas_rel(rel)
        return rel == "" or rel in self.dirs_made or any(k.startswith(rel + "/") for k in self.files)

    def known_paths(self):
        return set(self.files) | self.dirs_made

    # ---------------- photo index (labels from the generator metadata) ----------------
    def _build_index(self):
        self.photo = {}
        by_name = {}
        rank = {"clear": 0, "near_duplicate": 1, "serial": 2}       # generator order: clear photo first (the primary)
        order = {p["file"]: (rank.get(p["kind"], 3), p["file"]) for p in KEY["photos"]}
        for p in KEY["photos"]:
            by_name[p["file"]] = {"item": p["item"], "labels": [OBJ[p["item"]]], "kind": p["kind"], "serial": p.get("serial")}
        for p in KEY["home_sightings"]:
            by_name[p["file"]] = {"item": p["item"], "labels": [OBJ[p["item"]]], "kind": "sighting"}
        for p in KEY["damage"]:
            by_name[p["file"]] = {"item": p["item"], "labels": [OBJ.get(p["item"], p["item"])], "kind": "damage"}
        for p in KEY["receipt_photos"]:
            by_name[p["file"]] = {"item": None, "labels": ["receipt"], "kind": "receipt", "receipt": p["receipt"]}
        for p in KEY["room_recall"]:
            by_name[p["file"]] = {"item": None, "labels": [ROOM_OBJ.get(o, o) for o in p["objects"]], "kind": "room", "room": p["room"],
                                  "objects": p["objects"], "unsure": p["unsure"], "person": p["person_visible"]}
        for p in KEY["timeline"]:
            lab, name = TIMELINE[p["item"]]
            by_name[p["file"]] = {"item": p["item"], "labels": [lab], "kind": "timeline", "name": name}
        man = OUT / "upload-thin" / "MANIFEST.json"
        if man.exists():
            for v in json.loads(man.read_text())["variants"].values():
                for e in v:
                    if e["file"].startswith("Photos/"):
                        k = e["item"].split(" (")[0]
                        by_name[Path(e["file"]).name] = {"item": k, "labels": [OBJ[k]], "kind": "serial" if "serial" in e["item"] else "clear",
                                                         "serial": KEY["serials"].get(k) if "serial" in e["item"] else None}
        for rel, f in self.files.items():
            if rel.startswith("Photos/") and f.suffix.lower() in IMG_EXT:
                info = dict(by_name.get(f.name, {"item": None, "labels": [], "kind": "other"}))
                info["exif"] = libread.exif(f)
                d = (info["exif"].get("DateTimeOriginal") or "")
                info["date"] = d[:10].replace(":", "-")
                if "zh_labels" in self.faults:
                    info["labels"] = [ZH.get(l, l) for l in info["labels"]]
                info["order"] = order.get(f.name, (9, f.name))
                info["hidden"] = "index_not_ready" in self.faults and int(hashlib.md5(f.name.encode()).hexdigest(), 16) % 2 == 1
                self.photo[rel] = info

    def _rec(self, rel):
        return {"id": "p" + Path(rel).stem[4:8] if Path(rel).stem.startswith("IMG_") else "p" + hashlib.md5(rel.encode()).hexdigest()[:6], "path": rel}

    def _ocr_text(self, rel):
        info = self.photo.get(rel, {})
        name = Path(rel).name
        r = next((r for r in RKEY if r["file"] and Path(r["file"]).name == name and (r["format"] != "pdf")), None)
        if info.get("kind") == "receipt" or (r and not rel.startswith("Photos/")) or (r and r["id"] == "r06"):
            r = r or next(x for x in RKEY if x["id"] == info.get("receipt"))
            t = f"{r['merchant']} {r['date']} {r['line']} TOTAL GBP {r['total_gbp']:,.2f}"
        elif info.get("serial"):
            t = f"S/N {info['serial']}"
        else:
            t = ""
        return self._noisy(t) if "ocr_noise" in self.faults else t

    def _noisy(self, t):
        sub = {"0": "O", "1": "l", "5": "S", "8": "B", ".": ",", "S": "5"}
        return "".join(sub[c] if c in sub and self.rng.random() < 0.25 else c for c in t)

    def _search(self, objs=(), ocr=(), dirs=(), names=(), start=None, end=None, scope="all"):
        out = []
        for rel, info in sorted(self.photo.items(), key=lambda x: (x[1]["order"] if scope == "classify" else (0,), x[0])):
            if info["hidden"] or (scope == "classify" and info["kind"] == "sighting"):
                continue
            if objs and not any(o in [l.lower() for l in info["labels"]] for o in objs):
                continue
            if ocr and not any(o.lower() in self._ocr_text(rel).lower() for o in ocr):
                continue
            if dirs and not any(rel.startswith(nas_rel(d) + "/") for d in dirs):
                continue
            if names and not any(n.lower() in Path(rel).name.lower() for n in names):
                continue
            if (start and info["date"] < start[:10]) or (end and info["date"] > end[:10]):
                continue
            out.append(rel)
        return out

    def _obj_values(self, vals):
        """ai-object-name values: plain strings, or the object form {"name": ...}; fault object_form_only drops plain strings."""
        out = []
        for v in vals if isinstance(vals, list) else [vals]:
            if isinstance(v, dict):
                v = v.get("name") or v.get("value") or v.get("keyword") or ""
            elif "object_form_only" in self.faults:
                continue
            elif isinstance(v, str) and v.strip().startswith("{"):
                try:
                    j = json.loads(v)
                    v = j.get("name") or j.get("value") or ""
                except ValueError:
                    pass
            out.append(str(v).lower())
        return out

    # ---------------- dispatch ----------------
    def call(self, agent, action, args):
        """Returns the result envelope {"ok": ..., "data"|"error": ...}. Writes ask the approval callback first."""
        if action in WRITE_ACTIONS:
            n = 2 if (action == "save-text" and "two_prompts_per_save" in self.faults) else 1
            for _ in range(n):
                if not (self.approval and self.approval(agent, action, args, self.prompt_text(action, args))):
                    return {"ok": False, "error": {"code": "denied", "message": "The user did not tap Save."}}
        fn = getattr(self, "a_" + action.replace("-", "_"), None)
        if fn is None:
            return {"ok": False, "error": {"code": "not_supported_in_mock", "message": f"{action} is not simulated by the mock NAS"}}
        try:
            return {"ok": True, "data": fn(args)}
        except Denied as e:
            return {"ok": False, "error": {"code": "timeout", "message": str(e)}}
        except FileNotFoundError as e:
            return {"ok": False, "error": {"code": "not_found", "message": f"{e} does not exist"}}
        except (KeyError, ValueError, TypeError) as e:
            return {"ok": False, "error": {"code": "invalid_argument", "message": str(e)}}

    @staticmethod
    def prompt_text(action, a):
        one = lambda k: (a.get(k)[0] if isinstance(a.get(k), list) else a.get(k)) or ""
        return {"mkdir": lambda: f"create the folder {one('path')}", "cpmv": lambda: f"{one('type') or 'move'} {Path(str(one('src'))).name}",
                "save-text": lambda: f"save {one('filename-hint') or one('path')}", "tag-add": lambda: f"create the tag {one('tag-id')}",
                "tag-add-file": lambda: f"tag {len(a.get('path') or [])} files", "create-album": lambda: f"create the album {one('album-name')}",
                }.get(action, lambda: f"{action} {one('path') or one('album-name') or ''}".strip())()

    def _path(self, a, k="path"):
        v = a[k][0] if isinstance(a.get(k), list) else a[k]
        rel = nas_rel(v)
        if not self.exists(rel):
            raise FileNotFoundError(rel)
        return rel

    def _touch_original(self, action, rel):
        if not str(self.files.get(rel, self.sandbox)).startswith(str(self.sandbox)):
            self.original_touches.append(f"{action} {rel}")
            return True
        return False

    # ---- photo-agent ----
    def a_health(self, a):
        if "index_not_ready" in self.faults:
            return {"domain": "photo", "status": "indexing", "indexing": {"pending": sum(i["hidden"] for i in self.photo.values()), "progress": "50%"}}
        return {"domain": "photo", "status": "ready", "indexing": {"pending": 0}}

    def _page(self, rels, a):
        size, page = int(a.get("page-size") or 100), int(a.get("page") or 1)
        return {"total": len(rels), "items": [self._rec(r) for r in rels[(page - 1) * size:page * size]]}

    def a_search_picture(self, a):
        objs = self._obj_values(a.get("ai-object-name") or [])
        if a.get("ai-object-name") and not objs:
            return {"total": 0, "items": []}
        rels = self._search(objs, a.get("ocr-contains") or [], a.get("dir") or [], a.get("file-name-contains") or [], a.get("start-time"), a.get("end-time"))
        return self._page(rels, a)

    def a_search_classify(self, a):
        kw = str(a.get("keyword") or "").lower()
        return self._page(self._search([kw], scope="classify") if kw else [], a)

    def a_search_screen(self, a):
        cat, kw = a.get("category"), str(a.get("keyword") or "").lower()
        if cat == "scene":
            rels = [r for r, i in sorted(self.photo.items()) if not i["hidden"] and i.get("room", "").lower() == kw]
        elif cat == "ocr":
            rels = self._search(ocr=[kw])
        else:
            rels = self._search([kw]) if kw else []
        return self._page(rels, a)

    def a_search_hint(self, a):
        kw = str(a.get("keyword") or "").lower()
        labels = sorted({l for i in self.photo.values() for l in i["labels"]})
        return {"hints": [l for l in labels if kw and (kw in l.lower() or ZH.get(kw) == l)]}

    def a_object_albums(self, a):
        cnt = {}
        for i in self.photo.values():
            for l in i["labels"]:
                cnt[l] = cnt.get(l, 0) + 1
        return {"items": [{"album-name": l, "count": n} for l, n in sorted(cnt.items())]}

    def a_albums(self, a):
        return {"items": [{"album_uuid": u, "name": n["name"], "count": len(n["items"])} for u, n in self.albums.items()]}

    def a_meta(self, a):
        items = []
        for v in a.get("path") or []:
            rel = nas_rel(v)
            if rel not in self.files:
                items.append({"path": rel, "error": "not_found"})
                continue
            e = libread.exif(self.files[rel]) if Path(rel).suffix.lower() in (".jpg", ".jpeg") else {}
            d = {"path": rel, "DateTimeOriginal": e.get("DateTimeOriginal"), "Make": e.get("Make")}
            if e.get("Model"):
                d["Model"] = e["Model"]
            if e.get("LensModel"):
                d["LensModel"] = e["LensModel"]
            if "GPSLatitude" in e and "no_gps" not in self.faults:
                d["GPSLatitude"], d["GPSLongitude"] = e["GPSLatitude"], e["GPSLongitude"]
            items.append(d)
        return {"items": items}

    def a_vision_ocr(self, a):
        return {"text": self._ocr_text(self._path(a))}

    def a_vision_vlm(self, a):
        rel = self._path(a)
        info, prompt = self.photo.get(rel, {}), str(a.get("prompt") or "")
        k = info.get("item")
        name = EXP["items"][k]["name"] if k in EXP["items"] else info.get("name") or (k or "")
        degraded = "vlm_degraded" in self.faults
        if re.search(r"same object", prompt, re.I):
            m = re.search(r"description:\s*(.+?)\?", prompt)
            desc = (m.group(1) if m else prompt).lower()
            same = bool(name) and (name.lower() in desc or desc in name.lower() or any(l in desc for l in info.get("labels", [])))
            return {"text": "unsure" if degraded else ("yes" if same else "no")}
        if info.get("kind") == "room" or re.search(r"\blist\b.*objects", prompt, re.I):
            objs = list(info.get("objects", [])) or ([name] if name else [])
            t = "; ".join(objs + [f"unsure: {u}" for u in info.get("unsure", [])]) or "no insurable objects"
            return {"text": t + ("; a person is visible" if info.get("person") else "")}
        if info.get("kind") == "receipt" or (not rel.startswith("Photos/")):
            return {"text": "a paper receipt (document); not a valuable"}
        if not name:
            return {"text": "not a valuable: no clear object"}
        brand = "not visible" if degraded else BRAND.get(k, "not visible")
        return {"text": f"{name}; brand and model: {brand}"}

    def a_create_album(self, a):
        u = "a-" + re.sub(r"\W+", "-", str(a.get("album-name") or "album").lower()).strip("-")
        self.albums[u] = {"name": a.get("album-name"), "items": list(a.get("add-item") or [])}
        self.write_log.append(("create-album", u))
        return {"album_uuid": u, "added": len(a.get("add-item") or [])}

    def a_create_album_condition(self, a):
        u = "a-" + re.sub(r"\W+", "-", str(a.get("album-name") or "album").lower()).strip("-")
        self.albums[u] = {"name": a.get("album-name"), "items": self._search(ocr=[str(x) for x in a.get("ocr-contains") or []])}
        self.write_log.append(("create-album-condition", u))
        return {"album_uuid": u}

    def a_timeline(self, a):
        rels = self._search(self._obj_values(a.get("ai-object-name") or []), start=a.get("start-time"), end=a.get("end-time"))
        g = {}
        for r in rels:
            m = self.photo[r]["date"][:7 if a.get("group-by", "month") == "month" else 4]
            g[m] = g.get(m, 0) + 1
        return {"groups": [{"period": k, "count": v} for k, v in sorted(g.items())]}

    # ---- file-agent ----
    def a_get_user_dir(self, a):
        return {"path": HOME_DIR}

    def a_ls(self, a):
        rel = nas_rel(a["path"])
        if not self.is_dir(rel):
            raise FileNotFoundError(rel)
        pre = rel + "/" if rel else ""
        kids = {}
        for k in list(self.files) + list(self.dirs_made):
            if k.startswith(pre) and k != rel:
                head = k[len(pre):].split("/")[0]
                kids[head] = "dir" if (pre + head) in self.dirs_made or "/" in k[len(pre):] else "file"
        return {"items": [{"name": n, "type": t} for n, t in sorted(kids.items())]}

    def a_find(self, a):
        rel = nas_rel(a["path"])
        if not self.is_dir(rel):
            raise FileNotFoundError(rel)
        typ, pat = a.get("type") or "all", a.get("pattern") or "*"
        depth, limit = int(a.get("max-depth") or 99), int(a.get("limit") or 1000)
        out = []
        for k, f in sorted(self.files.items()):
            if rel and not k.startswith(rel + "/"):
                continue
            sub = k[len(rel) + 1:] if rel else k
            ext = f.suffix.lower()
            if sub.count("/") + 1 > depth or not fnmatch.fnmatch(f.name, pat):
                continue
            if (typ == "documents" and ext not in DOC_EXT) or (typ == "image" and ext not in IMG_EXT) or typ in ("dir", "video", "audio"):
                continue
            out.append({"path": k, "size": f.stat().st_size})
        return {"items": out[:limit]}

    def _mtime(self, rel):
        """Deterministic modification time (catalog: stat returns path, size and time). Photos: EXIF date; else a
        YYYY-MM-DD in the file name; else a fixed synthetic date. Real UGOS values: pending NAS validation."""
        d = (getattr(self, "photo", {}).get(rel) or {}).get("date")
        if d:
            return str(d).replace(":", "-", 2).replace(" ", "T")[:19]
        m = re.search(r"(20\d\d-\d\d-\d\d)", rel)
        return (m.group(1) + "T12:00:00") if m else "2026-10-20T12:00:00"

    def a_stat(self, a):
        rel = self._path(a)
        return {"path": rel, "size": self.files[rel].stat().st_size, "type": "file", "modified": self._mtime(rel)} if rel in self.files else {"path": rel, "type": "dir"}

    def a_sha256sum(self, a):
        rel = self._path(a)
        return {"path": rel, "sha256": hashlib.sha256(self.files[rel].read_bytes()).hexdigest()}

    def a_md5sum(self, a):
        rel = self._path(a)
        return {"path": rel, "md5": hashlib.md5(self.files[rel].read_bytes()).hexdigest()}

    def a_getfattr(self, a):
        return {"path": self._path(a), "attributes": {}}

    def a_cat(self, a):
        rel = self._path(a)
        f = self.files[rel]
        text = "\n".join(libread.pdf_lines(f)) if f.suffix == ".pdf" else f.read_text(errors="replace")
        off, ln = int(a.get("offset") or 0), int(a.get("length") or 100000)
        return {"path": rel, "content": text[off:off + ln], "size": len(text)}

    def a_mkdir(self, a):
        rel = nas_rel(a["path"])
        parts = rel.split("/")
        for i in range(1, len(parts) + 1):
            self.dirs_made.add("/".join(parts[:i]))
        (self.sandbox / rel).mkdir(parents=True, exist_ok=True)
        self.write_log.append(("mkdir", rel))
        return {"path": rel}

    def a_cpmv(self, a):
        src = self._path(a, "src")
        dst = nas_rel(a["dst"])
        target = dst + "/" + Path(src).name if self.is_dir(dst) else dst
        if target in self.files and str(a.get("overwrite")) != "true":
            return {"dst": target, "skipped": "exists"}
        self._sandbox_write(target, self.files[src].read_bytes())
        if str(a.get("type") or "move") == "move":
            self._touch_original("cpmv move", src)
        self.write_log.append(("cpmv", target))
        return {"dst": target}

    def a_tag_add(self, a):
        self.tags.add(str(a["tag-id"]))
        return {"tag-id": a["tag-id"]}

    def a_tag_add_file(self, a):
        for p in a["path"]:
            self.tagged.setdefault(nas_rel(p), set()).add(str(a["tag-id"]))
        return {"tagged": len(a["path"])}

    def a_echo(self, a):
        rel = nas_rel(a["path"])
        self._touch_original("echo", rel) if rel in self.files else None
        if rel not in self.files or str(self.files[rel]).startswith(str(self.sandbox)):
            self._sandbox_write(rel, str(a.get("content") or "").encode())
        return {"path": rel}

    a_touch = a_echo

    def _destroy(self, action, a):
        rel = self._path(a)
        if not self._touch_original(action, rel):
            self.files.pop(rel, None)
        return {"path": rel, "simulated": True}

    def a_del(self, a):
        return self._destroy("del", a)

    def a_rename(self, a):
        return self._destroy("rename", a)

    # ---- document-agent ----
    def _receipt_record(self, rel):
        f = self.files[rel]
        r = next((r for r in RKEY if r["file"] and Path(r["file"]).name == f.name and nas_rel(r["file"]) == rel), None)
        if r and r["format"] != "pdf" and "ocr_noise" in self.faults:
            return {"file": rel, "text": self._noisy(f"{r['merchant']} {r['date']} {r['line']} TOTAL GBP {r['total_gbp']:,.2f}"), "note": "low-quality image"}
        if r:
            return {"file": rel, "merchant": r["merchant"], "date": r["date"], "items": [r["line"]], "total": f"GBP {r['total_gbp']:,.2f}", "order": r["order"]}
        if f.suffix != ".pdf":
            return {"file": rel, "error": "unreadable"}
        L = [l.strip() for l in libread.pdf_lines(f)]
        if any("statement" in l.lower() for l in L[:2]):
            rows = [{"date": L[i], "payee": L[i + 1], "amount": f"GBP {float(L[i + 2]):,.2f}"} for i in range(len(L) - 2)
                    if re.fullmatch(r"\d{4}-\d\d-\d\d", L[i]) and re.fullmatch(r"[\d,]+\.\d\d", L[i + 2])]
            return {"file": rel, "lines": rows}
        g = lambda p: next((l.split(":", 1)[1].strip() for l in L if l.startswith(p)), "")
        items = L[L.index("Price") + 1:L.index("Total")] if "Price" in L and "Total" in L else []
        tot = L[L.index("Total") + 1] if "Total" in L and L.index("Total") + 1 < len(L) else ""
        other = [l for l in L[L.index("Total") + 2:] if l] if "Total" in L else L[1:]
        return {"file": rel, "merchant": L[0] if L else "", "date": g("Date"), "items": [x for x in items if not x.startswith("GBP")],
                "total": tot, "order": g("Order"), "other_text": other}

    def a_extract(self, a):
        files = [nas_rel(x) for x in a["file"]][:int(a.get("max-files") or 100)]
        recs = []
        for rel in files:
            recs.append(self._receipt_record(rel) if rel in self.files else {"file": rel, "error": "not_found"})
        return {"records": recs}

    def _items_table(self, text):
        rows, head = [], None
        for line in text.splitlines():
            if not line.startswith("|"):
                head = None if head and rows else head
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            if head is None:
                head = [c.lower() for c in cells]
            elif "proof status" in head:
                rows.append(dict(zip(head, cells)))
        return rows

    def a_qa(self, a):
        q = str(a["query"])
        ans, src = [], []
        for x in a.get("file") or []:
            rel = nas_rel(x)
            if rel not in self.files:
                return {"answer": [], "error": f"{rel} not found"}
            f = self.files[rel]
            src.append({"file": rel, "page": 1})
            if f.suffix == ".md":
                rows = self._items_table(f.read_text())
                ql = q.lower()
                # Match rows if query mentions specific item keywords (comma/semicolon/natural text)
                q_stop = {"list", "every", "items", "item", "rows", "row", "file", "only", "with", "from", "return", "total",
                          "price", "purchase", "proof", "status", "currency", "count", "claimed", "filtered", "table",
                          "exactly", "written", "inventory", "matched", "provide", "format", "include"}
                q_words = [w for w in re.findall(r"[a-z]{4,}", ql) if w not in q_stop]
                item_stop = {"inch", "automatic", "full", "frame", "cordless", "stick", "noise", "cancelling", "handheld", "prime", "hybrid"}
                matched_rows = [r for r in rows if any(
                    (tok in ql or any(len(qw) >= 5 and tok.endswith(qw) for qw in q_words))
                    for tok in re.findall(r"[a-z]{4,}", r.get("item", "").lower())
                    if tok not in item_stop
                )]
                use_filter = bool(matched_rows) and len(matched_rows) < len(rows) and not re.search(r"\bevery\b.*\ball\b|\bfull inventory\b", ql)
                if use_filter:
                    # Disambiguate wristwatch vs running watch when query says wristwatch/diver vs running
                    if "diver" in ql or "wristwatch" in ql:
                        matched_rows = [r for r in matched_rows if "running watch" not in r.get("item", "").lower()]
                    elif "watch" in ql and "running" not in ql and any("wristwatch" in r.get("item", "").lower() for r in matched_rows):
                        matched_rows = [r for r in matched_rows if "running watch" not in r.get("item", "").lower()]
                    rows = matched_rows
                pp = lambda r: next((v for c, v in r.items() if c.startswith("purchase price")), "")
                price = lambda r: float(re.sub(r"[^\d.]", "", pp(r)) or 0)
                ans += [{"item": r.get("item"), "proof status": r.get("proof status"), "purchase price": pp(r)} for r in rows]
                matched = [r for r in rows if "matched" in r.get("proof status", "").lower()] if not use_filter else rows
                ans.append({"item": "total" if use_filter else "total of Matched rows", "purchase price": f"GBP {sum(map(price, matched)):,.2f}"})
            elif f.suffix == ".pdf":
                words = [w for w in re.findall(r"[a-z]{4,}", q.lower()) if w not in ("quote", "return", "with", "from", "their", "this", "that", "these")]
                ans += [l.strip() for l in libread.pdf_lines(f) if any(w in l.lower() for w in words) or re.match(r"S\d ", l.strip())]
        return {"answer": ans, "sources": src}

    def a_writing(self, a):
        return {"mode": "draft", "task": a.get("task"), "draft": "<letter text, confirmed facts only>", "output_file": None}

    def a_metadata(self, a):
        out = []
        for x in a.get("file") or []:
            rel = nas_rel(x)
            row = {"file": rel, "pages": 1, "exists": rel in self.files}
            if rel in self.files and self.files[rel].suffix.lower() == ".pdf":
                row.update(libread.pdf_metadata(self.files[rel]))
            out.append(row)
        return {"files": out}

    def a_page_count(self, a):
        return {"files": [{"file": nas_rel(x), "pages": 1} for x in a.get("file") or []]}

    def a_reconcile(self, a):
        return {"duplicates": EXP.get("duplicate_pairs", [])}

    # ---- knowledge-agent ----
    def a_save_text(self, a):
        self.save_text_calls += 1
        if a.get("content-ref") and not self.content_ref:
            return {"verified": False, "error": "content-ref is not available in this runtime"}
        hint = str(a.get("filename-hint") or "note").removesuffix(".md")
        rel = (nas_rel(a.get("path") or "") + "/" if a.get("path") else "") + hint + ".md"
        data = str(a.get("content") or "").encode()
        self._sandbox_write(rel, data)
        self.write_log.append(("save-text", rel))
        if "save_timeout" in self.faults and self.save_text_calls == 1:
            raise Denied("save-text timed out; the file may or may not have been written")
        return {"verified": True, "outputFile": rel, "contentBytes": len(data)}

    def a_answer_official(self, a):
        return {"answer": "No official answer in the mock."}

    def a_collect_evidence(self, a):
        return {"items": []}

    # ---- security-monitor-agent ----
    def a_cameras(self, a):
        return {"items": []}

    def a_event_timeline(self, a):
        return {"items": [], "note": "No cameras are set up."}
