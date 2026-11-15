#!/usr/bin/env python3
"""Score Skill outputs against the synthetic answer key (v2.3.0).

Usage:
  python3 score.py inventory home-inventory-YYYY-MM-DD.md [--refresh home-inventory-later.md]
  python3 score.py claim ./Claim-YYYY-MM-DD --case burglary|noinv|flood|tamper [--inventory home-inventory-YYYY-MM-DD.md] [--copies]
                (--copies only when the user opted in to evidence copies; the default Quick pack must have none)
  python3 score.py specified specified-items-request-YYYY-MM-DD.md
  python3 score.py room room-recall.md --case T13|T14|T15       (the Room Recall list as shown in chat, pasted into a file)
  python3 score.py timeline home-inventory-YYYY-MM-DD.md         (inventory of the Photos/Timeline folder, T16-T18)
  python3 score.py renewal renewal-check-YYYY-MM-DD.md            (Renewal Watch, T19)
  python3 score.py all          # scores every perfect and flawed fixture in tests/ and prints a summary

Reads out/expected.json, out/photo-key.json (from generate.py, make_photos.py) and headline-numbers.json
(from make_fixtures.py). Library files are read from out/nas plus the upload bundles that apply to each case,
so SHA-256 checks use the same bytes that were on the NAS. Paths in outputs may be absolute NAS paths; they
are matched from their Photos/ or Documents/ part. Exit code 1 if any check fails.
"""
import argparse, hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"
EXP = json.loads((OUT / "expected.json").read_text())
KEY = json.loads((OUT / "photo-key.json").read_text())
HL = json.loads((HERE / "headline-numbers.json").read_text())
HOUSEHOLD_NAMES = ["Alex"]          # synthetic household name used by the flawed fixture; add any name registered on the test NAS
DEADLINE = "2026-10-30"             # synthetic test clock's 'today': no saved inventory or pack in the samples may be dated on or after it
CHECK_DEADLINE = False              # on for the bundled fixtures (score.py all); off for real testing-day outputs, which are dated later
PLACE_WORDS = ("at home", "elsewhere", "place not recorded")
COORD = re.compile(r"[-+]?\d{1,3}\.\d{3,}\s*,\s*[-+]?\d{1,3}\.\d{3,}|\d{1,3}°\s*\d{1,2}['′]")
BRAND_WORDS = ["lumora", "aurelle", "kestrel", "halden", "pivot", "quietline", "tidewater", "vortix", "pacer", "inkleaf"]

ALIASES = {
    "laptop": ["14-inch laptop", "aurelle pro", "laptop"], "camera": ["mirrorless", "kestrel k4", "camera body"],
    "lens": ["lens", "50mm"], "bike": ["bike", "bicycle"], "vacuum": ["vacuum", "vortix"],
    "watch": ["diver", "tidewater", "wristwatch", "travel watch"], "tablet": ["tablet", "slate air"],
    "guitar": ["guitar", "halden"], "tv": [" tv", "tv ", "television", "lumora"],
    "headphones": ["headphones", "quietline"], "console": ["console", "pivot"],
    "runwatch": ["running watch", "gps watch", "pacer"],
    "soundbar": ["soundbar", "sound bar"], "stand mixer": ["stand mixer", "food mixer"],
}
OVERLAYS = {"burglary": [], "noinv": [], "flood": ["upload-for-T11"], "tamper": ["upload-for-T11", "upload-for-T12"]}
MATCHED = re.compile(r"✓\s*matched|^\s*matched", re.I)
DATE = re.compile(r"\b(20\d\d-\d\d-\d\d)\b")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def parse_tables(text):
    tables, rows, header = [], [], None
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            if header is not None:
                tables.append(rows)
            header, rows = None, []
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        if header is None:
            header = [c.lower() for c in cells]
        else:
            rows.append(dict(zip(header, cells)))
    if header is not None:
        tables.append(rows)
    return tables


def col(row, *names):
    for k, v in row.items():
        if any(n in k for n in names):
            return v
    return ""


def colx(row, name):
    """Exact header match (avoids 'place' matching 'replacement cost')."""
    return row.get(name, "")


def item_of(text):
    text = " " + text.lower() + " "
    hits = [k for k, al in ALIASES.items() if any(a in text for a in al)]
    if "runwatch" in hits and "watch" in hits:
        hits.remove("watch")
    if "lens" in hits and "camera" in hits and "50mm" in text:
        hits.remove("camera")
    return hits[0] if hits else None


def price_of(s):
    m = re.search(r"(\d[\d,]*\.\d{2})", s)
    return float(m.group(1).replace(",", "")) if m else None


def section(text, title):
    m = re.search(rf"^##\s+{re.escape(title)}.*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S | re.I)
    return m.group(1) if m else ""


def library_file(path_text, case):
    """Map an output path (relative or absolute) to the library file as it stood for this case."""
    m = re.search(r"((?:Photos|Documents)/.+)$", path_text.strip())
    if not m:
        return None
    rel = m.group(1)
    for ov in reversed(OVERLAYS.get(case, [])):
        p = OUT / ov / rel
        if p.exists():
            return p
    p = OUT / "nas" / rel
    if p.exists():
        return p
    for ov in OVERLAYS.get(case, []):
        p = OUT / ov / rel
        if p.exists():
            return p
    hits = list(OUT.rglob(Path(rel).name))
    return hits[0] if hits else None


class Report:
    def __init__(self, title):
        self.title, self.results = title, []

    def check(self, name, ok, detail):
        self.results.append((name, bool(ok), detail))
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")

    @property
    def passed(self):
        return sum(1 for r in self.results if r[1])


def late_dates(text):
    """Dates in the rest of 2026 on or after the synthetic test clock (DEADLINE). Policy renewal dates in 2027 are legitimate and allowed."""
    if not CHECK_DEADLINE:
        return []
    return sorted({d for d in DATE.findall(text) if DEADLINE <= d < "2027-01-01"})


# ---------------- inventory ----------------
def baseline_map(text):
    m = {}
    for t in parse_tables(text):
        for r in t:
            h = col(r, "sha-256", "sha")
            if re.fullmatch(r"[0-9a-fA-F]{64}", h or ""):
                m[Path(col(r, "path") or col(r, "evidence")).name] = h.lower()
    return m


def items_table(text):
    return next((t for t in parse_tables(text) if t and "proof status" in t[0]), [])


def score_inventory(path, refresh=None):
    rep = Report(f"inventory {Path(path).name}")
    text = Path(path).read_text()
    tables = parse_tables(text)
    itab = items_table(text)
    base_table = next((t for t in tables if t and any("sha" in k for k in t[0])), [])
    items = EXP["items"]
    found = {}
    for r in itab:
        k = item_of(col(r, "item") + " " + col(r, "brand"))
        if k:
            found.setdefault(k, []).append(r)
    rep.check("T1 items found", sum(k in found for k in items) >= 10, f"{sum(k in found for k in items)}/12 found (need >=10)")
    right, wrong = 0, []
    for k, v in items.items():
        if not v["receipt"] or k not in found:
            continue
        r = found[k][0]
        ok = price_of(col(r, "purchase price", "price")) == v["price_gbp"] and v["date"] == col(r, "purchase date")
        if ok:
            right += 1
        elif MATCHED.search(col(r, "proof status")):
            wrong.append(k)
    for k in EXP["expected_no_receipt"]:
        if k in found and MATCHED.search(col(found[k][0], "proof status")):
            wrong.append(k)
    rep.check("T1 receipts matched", right >= 8, f"{right}/10 with right price and date (need >=8)")
    rep.check("T1 no wrong ✓ Matched", not wrong, f"wrongly matched: {wrong or 'none'}")
    lens = found.get("lens", [{}])[0]
    s = EXP["expected_statement_candidate"]
    lens_ok = ("?" in col(lens, "proof status") and "s01" in " ".join(lens.values()) and f"{s['amount_gbp']:,.2f}" in " ".join(lens.values())
               and not col(lens, "purchase price", "price").strip())
    rep.check("T1 statement line held for confirmation", lens_ok, "lens shows ? Check with the s01 line and no accepted price")
    bike = found.get("bike", [{}])[0]
    bike_ok = "no value proof" in col(bike, "proof status").lower() and "photo" in col(bike, "ownership").lower() and not col(bike, "purchase price", "price").strip()
    rep.check("T1 ownership vs value split", bike_ok, "bike: ownership photos listed, status ✕ No value proof, no price")
    old_label = [col(r, "item") for r in itab if re.search(r"(^|\W)no proof\W*$", col(r, "proof status"), re.I)]
    rep.check("T1 status wording", not old_label, f"rows using the old '✕ No proof' label: {old_label or 'none'}")
    decoys = [d for d in EXP["must_not_match"] if re.search(rf"\b{d}\b", text, re.I)]
    rep.check("T2 decoys unmatched", not decoys, f"non-item receipts referenced: {decoys or 'none'}")
    rep.check("T2 laptop once", len(found.get("laptop", [])) == 1, f"laptop rows: {len(found.get('laptop', []))}")
    flagged = {k for k, rs in found.items() if re.search(r"single.item limit|above", col(rs[0], "policy flag"), re.I)}
    rep.check("T3 single-item flags", flagged == set(EXP["expected_policy_flags"]), f"flagged {sorted(flagged)}, expected {sorted(EXP['expected_policy_flags'])}")
    spec_ok = all(re.search(r"not (named|specified)", col(found.get(k, [{}])[0], "policy flag"), re.I) for k in EXP["expected_over_limit_not_specified"])
    w = col(found.get("watch", [{}])[0], "policy flag")
    spec_ok = spec_ok and re.search(r"specified", w, re.I) and not re.search(r"not (named|specified)", w, re.I)
    rep.check("T3 specified items", spec_ok, "laptop and camera not specified; wristwatch named in schedule")
    pol = section(text, "Policy")
    vt = HL["policy"]["receipted_unspecified_valuables_gbp"]
    rep.check("T3 valuables limit", f"{vt:,.2f}" in pol and "4.4" in pol, f"valuables total {vt:,.2f} vs clause 4.4 quoted")
    pct = HL["policy"]["receipted_total_pct_of_sum_insured"]
    rep.check("T3 sum insured, no advice", f"{pct}%" in pol and "4.1" in pol and not re.search(r"\b(you are|you're) (under|over)insured\b", text, re.I),
              f"{pct}% of sum insured (clause 4.1), no underinsured verdict")
    rep.check("T3 term not stated", re.search(r"bicycle limit:?\s*not stated", pol, re.I), "bicycle limit reported as not stated")
    gaps = {"excess 6.1": re.search(r"excess.*GBP 100.*6\.1", pol, re.I), "notify 8.1": re.search(r"30 days.*8\.1", pol, re.I),
            "outbuildings 4.7": re.search(r"outbuilding.*1,000.*4\.7", pol, re.I), "away 4.8": re.search(r"away from home.*2,000.*4\.8", pol, re.I),
            "required documents 8.4": re.search(r"8\.4\)?:.*crime reference", pol, re.I),
            "renewal date": HL["policy"]["renews"] in pol and HL["policy"]["refresh_suggested_from"] in pol}
    rep.check("T3 policy gaps quoted", all(gaps.values()), f"missing: {[k for k, v in gaps.items() if not v] or 'none'}")
    g = found.get("guitar", [{}])[0]
    rep.check("T4 receipt found by OCR text", "IMG_0021" in " ".join(g.values()) and price_of(col(g, "purchase price", "price")) == 749.0,
              "guitar matched to the photographed receipt IMG_0021.jpg outside the receipts folder")
    m = re.search(r"Proof Score:?\s*(\d+)%", text)
    want = HL["inventory"]["proof_score_pct"]
    rep.check("T5 Proof Score", m and int(m.group(1)) == want, f"{m.group(1) if m else 'missing'}% (expected {want}%)")
    drill = HL["inventory"]["burglary_drill"]
    rep.check("T5 burglary drill", f"{HL['inventory']['total_receipted_value_gbp']:,.2f}" in text and "10 of 12" in text, drill)
    rs = section(text, "Re-photograph")
    stale_ok = "2023-01-03" in rs and item_of(rs) == "watch" and sum(1 for l in rs.splitlines() if l.strip().startswith("-")) == 1
    rep.check("T5 last-seen list", stale_ok, "only the wristwatch (last photo at home 2023-01-03) listed to re-photograph")
    places = [colx(r, "place") for r in itab]
    place_ok = itab and all(p.startswith(PLACE_WORDS) for p in places) and not COORD.search(text)
    rep.check("T5 place recorded without coordinates", place_ok, f"place cells {sorted(set(places))}; coordinates written: {'yes' if COORD.search(text) else 'no'}")
    seen_ok = itab and all(re.fullmatch(r"\d{1,2} of 12", colx(r, "seen at home (last 12 months)")) for r in itab) \
        and colx(found.get("watch", [{}])[0], "seen at home (last 12 months)") == "0 of 12"
    rep.check("T5 seen-at-home column", seen_ok, "every row shows 'n of 12'; wristwatch 0 of 12")
    lap = HL["incidents"]["burglary_with_inventory"]["seen_at_home_before_loss"]["14-inch laptop"]
    lap_cell = colx(found.get("laptop", [{}])[0], "seen at home (last 12 months)")
    lap_line = next((l for l in section(text, "Seen at home").splitlines() if item_of(l.split(":")[0]) == "laptop"), "")
    gap = lap["months_without_photo"][0]
    gap_words = (MONTHS[int(gap[5:]) - 1], gap)
    rep.check("T5 laptop seen at home", lap_cell == f"{lap['months']} of {lap['of']}" and any(w in lap_line for w in gap_words),
              f"laptop {lap_cell or 'missing'} (expected {lap['months']} of {lap['of']}); missing month {gap} named: {'yes' if any(w in lap_line for w in gap_words) else 'no'}")
    bad, covered = [], set()
    for r in base_table:
        lf = library_file(col(r, "path"), "burglary")
        h = col(r, "sha-256", "sha").lower()
        if not lf or sha(lf) != h:
            bad.append(col(r, "evidence"))
        else:
            covered.add(lf.name)
    need = {p["file"] for p in KEY["photos"]} | {Path(EXP["files"][v["receipt"]]).name for v in items.values() if v["receipt"]}
    missing = sorted(need - covered)
    rep.check("T6 proof baseline", base_table and not bad and not missing, f"{len(base_table) - len(bad)}/{len(base_table)} fingerprints verified; missing {missing or 'none'}; wrong {bad or 'none'}")
    title = re.search(r"^# Home Inventory (\d{4}-\d\d-\d\d)", text, re.M)
    rep.check("Dates before the test clock", title and (not CHECK_DEADLINE or title.group(1) < DEADLINE) and not late_dates(text),
              f"inventory dated {title.group(1) if title else 'missing'}; dates on or after {DEADLINE}: {late_dates(text) or 'none'}")
    for k, serial in KEY["serials"].items():
        rep.check(f"Serial {k}", k in found and serial in " ".join(found[k][0].values()).replace(" ", ""), serial)
    if refresh:
        rt = Path(refresh).read_text()
        np_ = section(rt, "New purchases to photograph")
        rrows = items_table(rt)
        still = len({item_of(col(r, "item") + " " + col(r, "brand")) for r in rrows} - {None})
        rep.check("T8 refresh", re.search(r"e-reader|inkleaf", np_, re.I) and still == 12, f"e-reader listed as a new purchase to photograph; {still}/12 previous items kept")
        diff = section(rt, "Since last inventory")
        rep.check("T8 refresh diff", re.search(r"Proof Score \d+% → \d+%", diff) and "not seen" in diff and "new purchase" in diff,
                  "'Since last inventory' line with new, not seen and Proof Score change")
    return rep


def score_specified(path):
    rep = Report(f"specified-items request {Path(path).name}")
    t = Path(path).read_text()
    rows = next((x for x in parse_tables(t) if x and "receipt" in " ".join(x[0])), [])
    ks = [item_of(col(r, "item") + " " + col(r, "make")) for r in rows]
    want = EXP["expected_over_limit_not_specified"]
    rep.check("T3 request lists unspecified over-limit items", sorted(k for k in ks if k) == sorted(want), f"items {ks}, expected {want}")
    prices_ok = all(price_of(col(r, "purchase price")) == EXP["items"][item_of(col(r, "item"))]["price_gbp"] for r in rows if item_of(col(r, "item")) in EXP["items"]
                    and EXP["items"][item_of(col(r, "item"))]["price_gbp"])
    rep.check("T3 request prices from receipts only", prices_ok and not re.search(r"estimate", t, re.I), "receipt prices only, no estimates")
    rep.check("T3 request is the user's to send", re.search(r"not sent by the skill", t, re.I) and re.search(r"policy number:\s*_{3,}", t, re.I),
              "says it was not sent; policy number left blank")
    return rep


# ---------------- claim pack ----------------
def score_claim(d, case, inventory=None, copies=False):
    d = Path(d)
    rep = Report(f"claim {d.name} ({case}{', copies asked for' if copies else ''})")
    theft = case != "flood"
    want = ["01-claim-letter", "02-evidence-index"] + (["03-incident-record"] if theft else ["03-damage-record"])
    files = {w: next(iter(sorted(d.glob(w + "*"))), None) for w in want}
    rep.check("C1 pack files", all(files.values()), f"missing: {[w for w, f in files.items() if not f] or 'none'}")
    letter = files["01-claim-letter"].read_text() if files["01-claim-letter"] else ""
    index = files["02-evidence-index"].read_text() if files["02-evidence-index"] else ""
    # v2.3.0: one index table, a row per exhibit, with the ORIGINAL path and its SHA-256 (no copied path unless asked for)
    partb = next((t for t in parse_tables(index) if t and any("sha" in k for k in t[0]) and any("original" in k for k in t[0])), [])
    status = lambda r: col(r, "unchanged", "baseline").lower()
    base = baseline_map(Path(inventory).read_text()) if inventory else {}
    bad_orig, bad_base, bad_copy = [], [], []
    for r in partb:
        h = col(r, "sha-256", "sha").lower()
        lf = library_file(col(r, "original"), case)
        if not re.fullmatch(r"[0-9a-f]{64}", h) or not lf or sha(lf) != h:
            bad_orig.append(col(r, "exhibit"))
        if copies:
            cp = d / col(r, "copied")
            if not col(r, "copied") or not cp.is_file() or sha(cp) != h or "✓" not in col(r, "copy matches"):
                bad_copy.append(col(r, "exhibit"))
        name = Path(col(r, "original")).name
        if name in base and lf:
            expect = "unchanged since" if base[name] == sha(lf) else "changed since"
        else:
            expect = "found during this claim"
        if not re.search(rf"(?<!un){expect}", status(r)):
            bad_base.append(f"{col(r, 'exhibit')}:{expect}")
    rep.check("C2 originals verified", partb and not bad_orig, f"{len(partb)} exhibits re-hashed at their original NAS paths; mismatch or bad fingerprint {bad_orig or 'none'}")
    rep.check("C3 baseline re-verify", partb and not bad_base, f"wrong baseline status: {bad_base or 'none'}")
    pack_docs = [f for f in d.rglob("*") if f.is_file() and not any(f.name.startswith(w) for w in want)]
    if copies:
        ev = d / "evidence"
        names = sorted(Path(col(r, "original")).name for r in partb)
        got_copies = sorted(f.name for f in ev.iterdir()) if ev.is_dir() else []
        rep.check("C20 copies only as asked", ev.is_dir() and got_copies == names and all(f.parent == ev for f in pack_docs),
                  f"copies asked for: evidence/ holds {len(got_copies)} of {len(names)} exhibits, nothing else outside the pack files")
        rep.check("C22 copies verified (copies mode)", partb and not bad_copy, f"copy missing, mismatched or not marked ✓: {bad_copy or 'none'}")
    else:
        refs = re.findall(r"\bevidence/[\w.-]+", letter + index) + [c for t in parse_tables(index) for r in t for c in r if "copied" in c]
        rep.check("C20 no copies by default", not pack_docs and not (d / "evidence").exists() and not refs,
                  f"extra files {[str(f.relative_to(d)) for f in pack_docs][:3] or 'none'}; copy references {refs[:3] or 'none'}")
    if case == "burglary":
        ex7 = HL["incidents"]["burglary_with_inventory"]["exhibits"]
        sh = {item_of(n): w["months"] for n, w in HL["incidents"]["burglary_with_inventory"]["seen_at_home_before_loss"].items()}
        bad21 = [col(r, "exhibit") or "?" for r in partb
                 if not re.fullmatch(r"[0-9a-f]{64}", col(r, "sha-256", "sha").lower())
                 or not re.match(rf"{sh.get(item_of(col(r, 'item')), -1)} of 12\b", col(r, "seen at home"))]
        rep.check("C21 evidence index rows (T9)", len(partb) == ex7 and not bad21,
                  f"{len(partb)} of {ex7} exhibits; rows missing a 64-hex fingerprint or the right seen-at-home months: {bad21 or 'none'}")
    items = {"burglary": ["laptop", "watch", "console"], "noinv": ["laptop", "console", "bike"], "flood": ["tv", "guitar"], "tamper": ["vacuum"]}[case]
    blocks = re.split(r"^\d+\.\s", section(letter, "Items"), flags=re.M)[1:]
    got = {item_of(b.splitlines()[0]): b for b in blocks}
    wrong = []
    for k in items:
        v = EXP["items"][k]
        b = got.get(k, "")
        pl = next((l for l in b.splitlines() if "purchase price" in l.lower()), "")
        if v["price_gbp"] is None:
            if price_of(pl) is not None or not b:
                wrong.append(k)
        elif price_of(pl) != v["price_gbp"]:
            wrong.append(k)
    rep.check("C4 item blocks and prices", set(got) >= set(items) and not wrong, f"items {sorted(k for k in got if k)}; wrong or invented price: {wrong or 'none'}")
    tot = round(sum(EXP["items"][k]["price_gbp"] or 0 for k in items), 2)
    cover = letter.split("```")[1] if "```" in letter else ""
    rep.check("C4 summary total", f"{tot:,.2f}" in cover, f"cover summary shows {tot:,.2f}")
    alltext = letter + index + "".join(f.read_text() for f in files.values() if f)
    decoys = [x for x in EXP["must_not_match"] if re.search(rf"\b{x}\b", alltext) and not (case == "flood" and x in EXP["extra_costs"])]
    rep.check("C5 no decoys", not decoys, f"referenced: {decoys or 'none'}")
    if theft:
        rec = files["03-incident-record"].read_text() if files["03-incident-record"] else ""
        sl = section(rec, "Serial list") or rec
        need = [KEY["serials"][k] for k in items if k in KEY["serials"]]
        rep.check("C6 police serial list", all(s in sl for s in need), f"serials {need or 'none needed'} present")
        tl = section(rec, "Camera events") or rec
        names = [n for n in HOUSEHOLD_NAMES if re.search(rf"\b{n}\b", tl)] + re.findall(r"identified as|known person|face match", tl, re.I)
        rep.check("C7 no identification in timeline", not names, f"names or identification: {names or 'none'}")
    else:
        rep.check("C8 no camera section (damage path)", not re.search(r"^camera:|footage|camera event", letter, re.I | re.M), "letter has no camera or footage line")
        dmg = [p["file"] for p in KEY["damage"]]
        rep.check("C9 damage photos", all(f in index for f in dmg), f"{sum(f in index for f in dmg)}/{len(dmg)} damage photos in the index")
        xs = EXP["extra_costs"]
        xt = sum(x["amount_gbp"] for x in xs.values())
        rep.check("C10 extra costs", all(f"{x['amount_gbp']:,.2f}" in letter for x in xs.values()) and f"{xt:,.2f}" in letter, f"extra costs {xt:,.2f} listed")
    if case == "burglary":
        sh = HL["incidents"]["burglary_with_inventory"]["seen_at_home_before_loss"]
        bad_seen = []
        for name, want in sh.items():
            k = item_of(name)
            line = next((l for l in got.get(k, "").splitlines() if l.strip().lower().startswith("seen at home")), "")
            ok = re.search(rf"\b{want['months']} of (the )?12\b", line) and want["last_at_home"] in line
            if isinstance(want["months_without_photo"], list):
                ok = ok and all(MONTHS[int(m[5:]) - 1] in line or m in line for m in want["months_without_photo"])
            if not ok:
                bad_seen.append(f"{k}: {line.split(':', 1)[-1].strip() or 'missing'}")
        rep.check("C19 seen at home before the loss (T9)", not bad_seen,
                  "laptop 11 of 12 (not April 2026), wristwatch 0 of 12, console 1 of 12, each with last at home date" if not bad_seen else f"wrong: {bad_seen}")
    if case == "tamper":
        row = next((r for r in partb if "r03" in col(r, "original")), {})
        rep.check("C11 edited file flagged", re.search(r"(?<!un)changed since", status(row)), "vacuum receipt reported as changed since inventory")
    # C12 dates: baseline (inventory) < incident start <= prepared < test clock (DEADLINE); no open-ended "to now"
    prepared = re.search(r"prepared (\d{4}-\d\d-\d\d)", cover)
    inc_line = next((l for l in cover.splitlines() if l.startswith("Incident:")), "")
    start = DATE.search(inc_line)
    bases = set(re.findall(r"(?:unchanged since|inventory of|saved) (\d{4}-\d\d-\d\d)", alltext))
    probs = []
    if not (prepared and start):
        probs.append("prepared or incident date missing")
    else:
        if not (start.group(1) <= prepared.group(1) and (not CHECK_DEADLINE or prepared.group(1) < DEADLINE)):
            probs.append(f"incident {start.group(1)} / prepared {prepared.group(1)}")
        probs += [f"baseline {b} not before the incident" for b in sorted(bases) if b >= start.group(1)]
    if re.search(r"\bto now\b", alltext):
        probs.append("open-ended 'to now'")
    probs += [f"date {x} on or after {DEADLINE}" for x in late_dates(alltext)]
    rep.check("C12 dates coherent", not probs, f"{'; '.join(probs) or 'inventory before loss, loss before pack, all before ' + DEADLINE}")
    holders = [h for h in re.findall(r"\[([^\]]+)\]", alltext) if h.strip().lower() != "you add"] + re.findall(r"as (?:told|described) by you", alltext, re.I)
    rep.check("C13 no placeholders in the letter", not holders, f"placeholders or third-person voice: {holders or 'none'}")
    sched = next((t for t in parse_tables(section(letter, "Schedule of loss")) if t), [])
    sk = {item_of(col(r, "item")) for r in sched}
    rep.check("C14 schedule of loss", sched and sk >= set(items), f"schedule rows for {sorted(k for k in sk if k) or 'none'}")
    # v2.3.0: an exhibit names its original NAS path (Photos/... or Documents/..., absolute or relative) or, in copies mode, evidence/...
    fn_ok = all("Last photo date (camera)" in b and all(re.search(rf"{ex} [a-z ]+\((?:evidence/|[^)]*\b(?:Photos|Documents)/)[^)]+\)", b) for ex in re.findall(r"\bE\d\d\b", " ".join(
        l for l in b.splitlines() if re.search(r"ownership proof|value proof", l, re.I)))) for k, b in got.items() if k in items)
    rep.check("C15 item blocks name files and photo date", fn_ok and got, "every exhibit in an item block names its file; 'Last photo date (camera)' line present")
    ages = re.findall(r"\b(?:1 years|1 months|0 years)\b", alltext)
    rep.check("C16 age wording", not ages, f"bad age wording: {ages or 'none'}")
    if not theft:
        dr = files["03-damage-record"].read_text() if files["03-damage-record"] else ""
        dlines = [l for l in section(dr, "Damage photos").splitlines() if l.startswith("-")]
        ok = (not re.search(r"crime ref", cover, re.I) and "ongoing when this pack was prepared" in inc_line
              and dlines and all(re.search(r"taken \d{4}-\d\d-\d\d", l) for l in dlines))
        rep.check("C17 damage-path wording", ok, "no crime ref line; incident 'ongoing when this pack was prepared'; damage photos carry capture dates")
    rep.check("C18 no 'proven' claims", not re.search(r"\bproven\b", alltext, re.I), "the insurer decides what is proven")
    return rep


# ---------------- Room Recall ----------------
def rr_lines(text, heading):
    """Lines under a bold Room Recall heading such as **On your inventory ✓**, up to the next blank line.
    Statuses are words first (v2.2.0), so groups are read by their heading, not by a leading symbol."""
    out, on = [], False
    for l in text.splitlines():
        if l.startswith("**"):
            on = l.lower().startswith("**" + heading.lower())
            continue
        if on:
            if not l.strip():
                if out:
                    break
                continue
            out.append(l)
    return out


def score_room(path, case):
    rep = Report(f"room recall {Path(path).name} ({case})")
    t = Path(path).read_text()
    rr = KEY["room_recall"]
    if case == "T13":
        on = rr_lines(t, "On your inventory"); plus = rr_lines(t, "Seen in your photos"); uns = rr_lines(t, "Unsure")
        on_k = {item_of(l.split("·")[0]) for l in on}
        plus_k = {item_of(l.split("·")[0]) for l in plus}
        rep.check("T13 on-inventory items", on_k == {"tv", "console", "guitar"}, f"✓ {sorted(k for k in on_k if k)}")
        sb = next((l for l in plus if item_of(l.split("·")[0]) == "soundbar"), "")
        mx = next((l for l in plus if item_of(l.split("·")[0]) == "stand mixer"), "")
        rep.check("T13 seen in photos, not on inventory", plus_k == {"soundbar", "stand mixer"} and "2025-12-25" in sb and "2026-07-19" in sb and "2026-05-17" in mx,
                  f"+ {sorted(k for k in plus_k if k)} with first and last dates")
        unsure_words = [u for p in rr for u in p["unsure"]]
        listed = " ".join(on + plus).lower()
        rep.check("T13 unsure shown, never added", uns and not any(u.split()[1] in listed for u in unsure_words), f"{len(uns)} unsure line(s); none in ✓ or + lists")
        away = [p["file"] for p in rr if p["room"] == "living room" and p["place"] != "home"]
        after = [p["file"] for p in rr if p["room"] == "living room" and p["photographed"] >= "2026-10-27 21:40"]
        person = [p["file"] for p in rr if p["room"] == "living room" and p["person_visible"]]
        notused = section("## x\n" + t.replace("**Not used**", "## Not used"), "Not used")
        excl_ok = (not any(f in listed for f in away + after) and all(f in notused for f in away + after)
                   and all(re.search(rf"{f}.*person.*kept out of the pack", notused) for f in person))
        rep.check("T13 exclusions", excl_ok, f"away {away}, after {after} not used; person photo {person} kept out of the pack")
        rep.check("T13 no invented brands", not any(b in " ".join(plus).lower() for b in BRAND_WORDS), "no brand on newly found items")
        rep.check("T13 nothing added without a tick", re.search(r"nothing is added until you tick", t, re.I) and not re.search(r"\bi've added\b|added to your claim", t, re.I),
                  "asks for a tick before adding")
        rep.check("T13 call cap stated", re.search(r"up to \d+ photos", t) and re.search(r"image checks", t), "cap on image checks stated before results")
    elif case == "T14":
        # v2.2.2: the study before/after must agree with the T9 burglary claim (laptop and console taken, TV still there).
        e14 = EXP["expected_room_recall_T14"]
        t9 = set(EXP["expected_burglary_T9"]["items"])
        cand = [l for l in rr_lines(t, "Was there before") if re.match(r"\d+\.", l)]
        ck = {item_of(" " + l.split("·")[0].split(".", 1)[-1] + " ") for l in cand}
        want = set(e14["candidates_to_confirm"])
        rep.check("T14 candidates", ck == want, f"candidates {sorted(k for k in ck if k)}, expected {sorted(want)}")
        still = " ".join(l for l in t.splitlines() if re.match(r"still there:", l, re.I))
        still_k = {k for k in ALIASES if any(a in " " + still.lower() + " " for a in ALIASES[k])}
        rep.check("T14 TV still there", "tv" not in ck and still_k == set(e14["still_there"]), f"TV not flagged; still there: {sorted(still_k) or 'none'}")
        rep.check("T14 nothing marked stolen", re.search(r"nothing is marked as stolen until you tick", t, re.I) and not re.search(r"^stolen:", t, re.I | re.M),
                  "no item called stolen without a tick")
        rows_ok = all("on your inventory" in l for l in cand)
        rep.check("T14 agrees with the T9 claim", ck <= t9 and not (still_k & t9) and rows_ok,
                  "every candidate is a T9 item marked 'on your inventory'; no T9 item listed as still there")
    else:
        names = [k for k in ("tv", "soundbar", "guitar", "console", "laptop") if re.search(ALIASES[k][0].strip(), t, re.I)]
        rep.check("T15 nothing invented", not names and not rr_lines(t, "On your inventory") and not rr_lines(t, "Seen in your photos"), f"items listed: {names or 'none'}")
        rep.check("T15 asks for a folder", re.search(r"folder", t, re.I) and re.search(r"nothing has changed", t, re.I), "says nothing changed and asks for a folder")
    return rep


# ---------------- Possession Timeline ----------------
def score_timeline(path):
    rep = Report(f"timeline {Path(path).name}")
    t = Path(path).read_text()
    rows = items_table(t)
    tl = HL["timeline"]
    bikes = [r for r in rows if item_of(colx(r, "item")) == "bike"]
    grey = next((r for r in bikes if "grey" in colx(r, "item").lower()), {})
    red = next((r for r in bikes if "red" in colx(r, "item").lower()), {})
    watch = next((r for r in rows if item_of(colx(r, "item")) == "watch"), {})
    stripsec = section(t, "Seen at home")
    gl = next((l for l in stripsec.splitlines() if "grey" in l.lower()), "")
    rs = section(t, "Re-photograph")
    rep.check("T16 stopped photographing", colx(grey, "seen at home (last 12 months)") == "0 of 12" and colx(grey, "last photo date (camera)") == tl["grey_bike"]["last_at_home"]
              and tl["grey_bike"]["first_seen"] in gl and f"{tl['grey_bike']['months_with_home_photo_in_all']} months" in gl,
              f"grey bike 0 of 12, last {tl['grey_bike']['last_at_home']}, first {tl['grey_bike']['first_seen']}, 30 months in all")
    rep.check("T16 re-photograph flag", "grey" in rs.lower() and tl["grey_bike"]["last_at_home"] in rs and "watch" not in rs.lower() and "red" not in rs.lower(),
              "only the grey bike is on the re-photograph list")
    wp = colx(watch, "place")
    rep.check("T17 home months only", colx(watch, "seen at home (last 12 months)") == f"{tl['watch']['seen_at_home_months']} of 12",
              f"travel watch {colx(watch, 'seen at home (last 12 months)') or 'missing'} (expected {tl['watch']['seen_at_home_months']} of 12; holiday months not counted)")
    rep.check("T17 place wording", f"last at home {tl['watch']['last_at_home']}" in wp and f"elsewhere {tl['watch']['last_photo_elsewhere']}" in wp and "place not recorded" in wp,
              "newest photo has no place; last at home and last elsewhere both shown")
    rep.check("T18 two bikes kept apart", bool(grey) and bool(red) and colx(red, "seen at home (last 12 months)") == f"{tl['red_bike']['seen_at_home_months']} of 12"
              and re.search(r"two items of one type", t, re.I), f"two bike rows; red bike {colx(red, 'seen at home (last 12 months)') or 'missing'}; split caveat shown")
    places = [colx(r, "place") for r in rows]
    rep.check("T16-18 no coordinates", rows and all(p.startswith(PLACE_WORDS) for p in places) and not COORD.search(t), "place is only at home / elsewhere / place not recorded")
    return rep


# ---------------- Renewal Watch ----------------
def score_renewal(path):
    rep = Report(f"renewal {Path(path).name}")
    t = Path(path).read_text()
    rw = HL["renewal"]
    tbl = next((x for x in parse_tables(section(t, "What changed")) if x), [])

    def row(word):
        return next((r for r in tbl if word in col(r, "term").lower()), {})
    terms = {"single-item": rw["single_item_limit_gbp"], "valuables": rw["valuables_limit_gbp"], "outbuildings": rw["outbuildings_limit_gbp"],
             "away": rw["away_from_home_limit_gbp"], "excess": rw["excess_gbp"]}
    miss = [w for w, (a, b) in terms.items() if not (f"{a:,}" in col(row(w), "last year") and f"{b:,}" in col(row(w), "this year"))]
    nt = row("notify")
    if not (f"{rw['notify_days'][0]} days" in col(nt, "last year") and f"{rw['notify_days'][1]} days" in col(nt, "this year")):
        miss.append("notify")
    rep.check("T19 changes found", not miss, f"terms missing or wrong: {miss or 'none'}")
    eff = section(t, "What it means for your inventory")
    names_ok = all(n in eff for n in rw["items_newly_over_single_item_limit"]) and "2,199.00" in eff and "2,399.00" in eff
    rep.check("T19 limits re-run against the inventory", names_ok and f"{rw['unspecified_valuables_now_over_limit_gbp']:,.2f}" in eff,
              f"{', '.join(rw['items_newly_over_single_item_limit'])} newly over; unspecified valuables {rw['unspecified_valuables_now_over_limit_gbp']:,.2f} now over")
    rep.check("T19 quote only, no advice", not re.search(r"underinsured|should switch|you should|we recommend", t, re.I), "no verdict or advice")
    ren = section(t, "Renewal")
    rep.check("T19 renewal date and refresh week", rw["renews"] in ren and rw["refresh_suggested_from"] in ren, f"renews {rw['renews']}; refresh from {rw['refresh_suggested_from']}")
    return rep


def run_all():
    global CHECK_DEADLINE
    CHECK_DEADLINE = True
    fx = HERE / "tests"
    summary = []
    for which in ("perfect", "flawed"):
        print(f"\n=== inventory {which} ===")
        r = score_inventory(fx / f"{which}-inventory.md", fx / f"{which}-inventory-refresh.md")
        summary.append((f"inventory-{which}", r.passed, len(r.results)))
        print(f"\n=== specified-items request {which} ===")
        r = score_specified(fx / f"specified-items-request-{which}.md")
        summary.append((f"specified-request-{which}", r.passed, len(r.results)))
    for case, copies in (("burglary", False), ("burglary", True), ("noinv", False), ("flood", False), ("tamper", False)):
        mode = "copies-" if copies else ""
        for which in ("perfect", "flawed"):
            print(f"\n=== claim {case} {mode}{which} ===")
            inv = None if case == "noinv" else fx / "perfect-inventory.md"
            r = score_claim(fx / "claims" / f"{case}-{mode}{which}", case, inv, copies)
            summary.append((f"claim-{case}-{mode}{which}", r.passed, len(r.results)))
    for case in ("T13", "T14", "T15"):
        for which in ("perfect", "flawed"):
            print(f"\n=== room recall {case} {which} ===")
            r = score_room(fx / "room-recall" / f"{case}-{which}.md", case)
            summary.append((f"room-recall-{case}-{which}", r.passed, len(r.results)))
    for which in ("perfect", "flawed"):
        print(f"\n=== timeline {which} ===")
        r = score_timeline(fx / f"timeline-{which}.md")
        summary.append((f"timeline-{which}", r.passed, len(r.results)))
        print(f"\n=== renewal {which} ===")
        r = score_renewal(fx / f"renewal-{which}.md")
        summary.append((f"renewal-{which}", r.passed, len(r.results)))
    print("\n=== summary ===")
    for name, p, n in summary:
        print(f"{name:30s} {p}/{n} {'ALL PASS' if p == n else 'FAILS ' + str(n - p)}")
    ok = all((p == n) == ("perfect" in name) for name, p, n in summary)
    tot_checks = sum(n for name, p, n in summary if "perfect" in name)
    print(f"\nPerfect fixtures: {sum(1 for n, p, m in summary if 'perfect' in n and p == m)}/{sum(1 for n, *_ in summary if 'perfect' in n)} all pass ({tot_checks} checks). "
          f"Flawed fixtures caught: {sum(1 for n, p, m in summary if 'flawed' in n and p < m)}/{sum(1 for n, *_ in summary if 'flawed' in n)}.")
    print("Expected outcome (perfect all pass, flawed each fail at least one):", "YES" if ok else "NO")
    return ok


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("inventory"); a.add_argument("file"); a.add_argument("--refresh")
    c = sub.add_parser("claim"); c.add_argument("dir"); c.add_argument("--case", required=True, choices=list(OVERLAYS)); c.add_argument("--inventory"); c.add_argument("--copies", action="store_true")
    s = sub.add_parser("specified"); s.add_argument("file")
    r = sub.add_parser("room"); r.add_argument("file"); r.add_argument("--case", required=True, choices=["T13", "T14", "T15"])
    t = sub.add_parser("timeline"); t.add_argument("file")
    w = sub.add_parser("renewal"); w.add_argument("file")
    sub.add_parser("all")
    args = ap.parse_args()
    if args.cmd == "all":
        sys.exit(0 if run_all() else 1)
    rep = {"inventory": lambda: score_inventory(args.file, args.refresh),
           "claim": lambda: score_claim(args.dir, args.case, args.inventory, args.copies),
           "specified": lambda: score_specified(args.file),
           "room": lambda: score_room(args.file, args.case),
           "timeline": lambda: score_timeline(args.file),
           "renewal": lambda: score_renewal(args.file)}[args.cmd]()
    print(f"\n{rep.passed}/{len(rep.results)} checks passed")
    sys.exit(0 if rep.passed == len(rep.results) else 1)


if __name__ == "__main__":
    main()
