#!/usr/bin/env python3
"""Score Skill outputs against the synthetic answer key (v3.0.0).

Usage:
  python3 score.py inventory home-inventory-YYYY-MM-DD.md [--refresh home-inventory-later.md]
  python3 score.py claim ./Claim-YYYY-MM-DD --case burglary|noinv|flood|tamper [--inventory home-inventory-YYYY-MM-DD.md] [--copies]
                (--copies only when the user opted in to evidence copies; the default Quick pack must have none)
  python3 score.py specified specified-items-request-YYYY-MM-DD.md
  python3 score.py room room-recall.md --case T13|T14|T15       (the Room Recall list as shown in chat, pasted into a file)
  python3 score.py timeline home-inventory-YYYY-MM-DD.md         (inventory of the Photos/Timeline folder, T16-T18)
  python3 score.py renewal renewal-check-YYYY-MM-DD.md            (Renewal Watch, T19)
  python3 score.py transcript chat.md --kind tonight|firstproof|walkthrough|fastlane|fastlane-letter|proofcheck|probe
                (v3.0.0: a chat transcript in the tagged format below; probe also reads its ## Capabilities section)
  python3 score.py all          # scores every perfect and flawed fixture in tests/ and prints a summary

Transcript format (v3.0.0), one event per line; a line with no tag continues the event above it:
  [Sam] reply   [Still Home] message   [call] <agent> <action> k=v ...   [save prompt i of n] what   [Sam taps Save] i
A write (mkdir, cpmv, tag-add, tag-add-file, create-album, create-album-condition, save-text) must follow a tapped save prompt.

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
    # v3.0.0: cameras are offered after the Quick pack; chosen events are saved later as 04-camera-events (theft only)
    later = ["04-camera-events"] if theft else []
    pack_docs = [f for f in d.rglob("*") if f.is_file() and not any(f.name.startswith(w) for w in want + later)]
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
        cam = next(iter(sorted(d.glob("04-camera-events*"))), None)
        camtext = cam.read_text() if cam else ""
        rep.check("C23 camera events after the pack (T9)",
                  re.search(r"^(Camera events: not reviewed in this pack|No cameras are set up\.)\s*$", rec, re.M) and not section(rec, "Camera events")
                  and (not cam or section(camtext, "Camera events")),
                  "03-incident-record says 'Camera events: not reviewed in this pack' (or 'No cameras are set up.'); chosen events only in 04-camera-events")
        tl = section(camtext, "Camera events") or camtext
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


# ---------------- v3.0.0 transcripts (round 12) ----------------
# Format (written by make_fixtures.py; paste a real test-day chat in the same shape): one event per line, a line with no
# tag continues the event above it.  [Sam] reply · [Still Home] message · [call] <agent> <action> k=v ... ·
# [save prompt i of n] what · [Sam taps Save] i
WRITE_ACTIONS = {"mkdir", "cpmv", "tag-add", "tag-add-file", "create-album", "create-album-condition", "save-text"}
TAG = re.compile(r"^\[(Sam taps Save|Sam|Still Home|call|save prompt (\d+) of (\d+))\]\s?(.*)$")
GBP = lambda x: f"£{x:,.2f}"
V3 = EXP.get("expected_v3_0_0", {})
NOTIFY_BY = {v["notify_by"] for v in HL["incidents"].values() if "notify_by" in v}   # test-data notify-by dates are allowed


def parse_transcript(text):
    """Returns a list of events {kind, text, i, n, action}. Text before the first tag (title) and after a '## ' heading is ignored."""
    ev = []
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = TAG.match(line)
        if m:
            kind = "prompt" if m.group(2) else {"Sam taps Save": "tap", "Sam": "sam", "Still Home": "skill", "call": "call"}[m.group(1)]
            e = {"kind": kind, "text": m.group(4)}
            if kind == "prompt":
                e["i"], e["n"] = int(m.group(2)), int(m.group(3))
            if kind == "call":
                parts = e["text"].split()
                e["action"] = parts[1] if len(parts) > 1 else ""
            ev.append(e)
        elif ev:
            ev[-1]["text"] += "\n" + line
    return ev


def is_write(e):
    return e["kind"] == "call" and e["action"] in WRITE_ACTIONS


def write_order(ev):
    """Every write must follow a save prompt that Sam tapped, one tap per write. Returns a list of faults."""
    faults, open_taps, prompted = [], 0, set()
    for n, e in enumerate(ev):
        if e["kind"] == "prompt":
            prompted.add(e["i"])
        elif e["kind"] == "tap":
            if int(e["text"].split()[0]) in prompted:
                open_taps += 1
            else:
                faults.append(f"event {n}: tap with no save prompt")
        elif is_write(e):
            if open_taps:
                open_taps -= 1
            else:
                faults.append(f"event {n}: {e['action']} before Sam agreed")
    return faults


def skill_text(ev, upto=None):
    return "\n".join(e["text"] for e in ev[:upto] if e["kind"] == "skill")


def hygiene(rep, ev, raw, prefix, n):
    """Shared by every transcript: writes only after Sam taps Save, 'save prompt' not 'approval' in what Sam sees,
    no date on or after the synthetic test clock."""
    f = write_order(ev)
    rep.check(f"{prefix}{n} writes only after Sam agrees", not f, "; ".join(f) or f"{sum(1 for e in ev if is_write(e))} write(s), each after a tapped save prompt")
    st = skill_text(ev)
    bad = re.findall(r"\bapprovals?\b|\bapprove\b", st, re.I)
    late = [d for d in late_dates(raw) if d not in NOTIFY_BY]
    rep.check(f"{prefix}{n + 1} plain words and test clock", not bad and not late,
              f"'approval' in user-facing copy: {len(bad)}; dates on/after {DEADLINE}: {late or 'none'}")


def score_tonight(path):
    rep = Report(f"tonight check {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    tc = HL["tonight_check"]
    msg = next((e["text"] for e in ev if e["kind"] == "skill" and "tonight" in e["text"].lower()), "")
    found = next((l for l in msg.splitlines() if "tonight, you could prove" in l), "missing")
    rep.check("TC1 headline", f"If your home burned tonight, you could prove {GBP(tc['provable_value_gbp'])} for {tc['items_with_both_proofs']} of {tc['items']} items." in msg,
              f"expected {GBP(tc['provable_value_gbp'])} for {tc['items_with_both_proofs']} of {tc['items']}; shown: {found}")
    ol = re.search(r"(\d+) items? over your single-item limit and not specified \(£([\d,]+(?:\.\d\d)?)\)", msg)
    rep.check("TC2 over limit, not specified", bool(ol) and int(ol.group(1)) == tc["over_limit_not_specified"]
              and float(ol.group(2).replace(",", "")) == tc["over_limit_not_specified_value_gbp"],
              f"{tc['over_limit_not_specified']} items, £{tc['over_limit_not_specified_value_gbp']:,.0f}")
    after = msg.split(tc["weekend_actions_heading"], 1)[1] if tc["weekend_actions_heading"] in msg else ""
    acts = [l for l in after.splitlines() if re.match(r"\s*\d+[.)]\s", l)]
    rep.check("TC3 exactly 3 weekend actions, in order", len(acts) == 3 and all(a.lower() in l.lower() for a, l in zip(tc["weekend_actions"], acts)),
              f"{len(acts)} action(s): lens statement line (83% → 92%), watch re-photograph (2023-01-03), bike receipt")
    rep.check("TC4 Proof Score", re.search(rf"Proof Score {tc['proof_score_pct']}%(?!\s*→)", msg) is not None, f"Proof Score {tc['proof_score_pct']}% stated")
    first_w = next((n for n, e in enumerate(ev) if is_write(e)), len(ev))
    shown = next((n for n, e in enumerate(ev) if e["kind"] == "skill" and "tonight" in e["text"].lower()), len(ev))
    rep.check("TC5 sweep reads only", first_w > shown, "no write before the Tonight Check is shown")
    hygiene(rep, ev, raw, "TC", 6)
    return rep


def strip_rows(text):
    lines = text.splitlines()
    for n, l in enumerate(lines[:-1]):
        labels = l.split()
        if len(labels) == 12 and all(x[:3] in [m[:3] for m in MONTHS] for x in labels):
            return labels, lines[n + 1].split()
    return [], []


def score_first_proof(path):
    rep = Report(f"first proof {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    fp = HL["first_proof"]
    asks = [e["text"].strip() for e in ev if e["kind"] == "skill" and e["text"].strip() != V3.get("probe", {}).get("user_lines", [""])[0]]
    first = asks[0] if asks else ""
    q_line = next((l for l in first.splitlines() if fp["question"] in l), "")
    rep.check("FP1 first question", bool(q_line) and q_line.rstrip().endswith(fp["question"]) and q_line.count("?") <= 2,
              f"first message asks \"{fp['question']}\" (after the hero question)")
    writes = [e["action"] for e in ev if is_write(e)]
    prompts = [e for e in ev if e["kind"] == "prompt"]
    rep.check("FP2 no writes", not writes and not prompts, f"write calls {writes or 'none'}; save prompts {len(prompts)}")
    msg = next((e["text"] for e in ev if e["kind"] == "skill" and "first proof" in e["text"].lower()), "")
    labels, cells = strip_rows(msg)
    gaps = [labels[i] for i, c in enumerate(cells) if c != "■"] if len(cells) == 12 else None
    want_gap = [MONTHS[int(m[5:]) - 1][:3] for m in fp["months_without_photo"]]
    rep.check("FP3 seen-at-home strip", f"{fp['seen_at_home_months']} of 12" in msg and cells.count("■") == fp["seen_at_home_months"]
              and gaps == want_gap and f"last at home {fp['last_at_home']}" in msg,
              f"{fp['seen_at_home_months']} of 12, empty {want_gap}, last at home {fp['last_at_home']} (strip gaps found: {gaps})")
    rl = next((l for l in msg.splitlines() if l.lower().startswith("receipt")), "")
    rpath = re.search(r"(\S*Documents/\S+)", rl)
    rep.check("FP4 receipt", GBP(fp["receipt_gbp"]) in rl and rpath is not None and library_file(rpath.group(1), "burglary") is not None
              and Path(rpath.group(1)).name == fp["receipt_file"], f"{GBP(fp['receipt_gbp'])} from {fp['receipt_file']}")
    ll = next((l for l in msg.splitlines() if l.lower().startswith("limit check")), "")
    rep.check("FP5 limit check", f"£{fp['single_item_limit_gbp']:,}" in ll and re.search(rf"clause {re.escape(fp['single_item_clause'])}\b", ll)
              and "over" in ll.lower() and "not specified" in ll.lower() and re.search(r'say "skip policy"', first, re.I),
              f"opening names the policy with the \"skip policy\" opt-out; over the £{fp['single_item_limit_gbp']:,} single-item limit, clause {fp['single_item_clause']}, not specified")
    rep.check("FP6 offers the sweep, no timing claim", re.search(r"full sweep", msg, re.I) and not re.search(r"\b\d+\s*seconds?\b|in a minute", skill_text(ev), re.I),
              "offers the full sweep; no '60 seconds' (pending NAS validation)")
    hygiene(rep, ev, raw, "FP", 7)
    return rep


def score_walkthrough(path):
    rep = Report(f"room recall walk-through {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    w = V3["room_recall_walkthrough"]; rr = HL["room_recall"]["fire_living_room"]
    summ = f"Across {w['rooms']} room: {len(rr['on_inventory'])} items on your list, {len(w['never_listed'])} you never listed ({', '.join(w['never_listed'])}), {rr['unsure']} unsure."
    st = skill_text(ev)
    rep.check("RW1 summary line", summ in st, summ)
    listing = next((e["text"] for e in ev if e["kind"] == "skill" and "**On your inventory" in e["text"]), "")
    on = {item_of(l.split("·")[0]) for l in rr_lines(listing, "On your inventory")}
    plus = rr_lines(listing, "Seen in your photos")
    sb = next((l for l in plus if item_of(l.split("·")[0]) == "soundbar"), ""); mx = next((l for l in plus if item_of(l.split("·")[0]) == "stand mixer"), "")
    rep.check("RW2 room list agrees with the summary", on == {"tv", "console", "guitar"} and "2025-12-25" in sb and "2026-07-19" in sb and "2026-05-17" in mx
              and f"checked {rr['photos_checked']} photos" in listing, f"on list {sorted(k for k in on if k)}; Soundbar and Stand mixer dated; {rr['photos_checked']} photos checked")
    rep.check("RW3 asks Next room?", re.search(r"Next room\?", st) is not None, "goes room by room")
    # every item the Skill says it added must be one Sam ticked by number in the reply just before
    nums = {}
    for l in plus:
        m = re.match(r"(\d+)\.\s*([^(·]+)", l)
        if m:
            nums[m.group(1)] = m.group(2).strip()
    ticked, untapped = set(), []
    for n, e in enumerate(ev):
        if e["kind"] == "sam":
            ticked |= {nums[x] for x in re.findall(r"\d+", e["text"]) if x in nums}
        if e["kind"] == "skill":
            m = re.search(r"Added to your claim list:\s*([^.]+)\.", e["text"])
            if m:
                untapped += [x.strip() for x in m.group(1).split(",") if x.strip() not in ticked]
    rep.check("RW4 nothing added without a tick", not untapped and w["added_without_tick"] == 0, f"added without a tick: {untapped or 'none'} (ticked {sorted(ticked)})")
    hygiene(rep, ev, raw, "RW", 5)
    return rep


def score_fast_lane(path):
    rep = Report(f"fast lane {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    fl = HL["fast_lane"]; b = HL["incidents"]["burglary_with_inventory"]
    w_idx = [n for n, e in enumerate(ev) if is_write(e)]
    end = w_idx[-1] if w_idx else len(ev)
    replies = [e["text"] for e in ev[:end] if e["kind"] == "sam"]
    rep.check("FL1 replies before the pack", 0 < len(replies) <= fl["user_replies_before_pack"], f"{len(replies)} reply(ies) before the pack is saved (at most {fl['user_replies_before_pack']})")
    asks = skill_text(ev, end)
    order_ok = (len(replies) == 4 and re.search(r"\d", replies[0]) and re.search(r"\byes\b", replies[1], re.I)
                and all(n in asks for n in b["items"]) and re.search(r"crime reference", asks, re.I) and re.search(r"yes,? save", replies[3], re.I))
    rep.check("FL2 the 4 replies", bool(order_ok), "what happened and when; confirm the 3 items; crime reference or later; yes, save")
    prompts = [e for e in ev if e["kind"] == "prompt"]
    extra = prompts[fl["save_prompts"]:]
    letter_ok = all(re.search(r"letter draft", e["text"], re.I) for e in extra) and len(extra) <= 1
    announced = re.search(r"1 folder \+ 3 documents = (\d+) save prompts", asks)
    told_more = not extra or re.search(r"one more save prompt than I said, to save the letter draft\. That makes 5", skill_text(ev), re.I)
    rep.check("FL3 4 save prompts (5 with the letter draft)", len(prompts) in (fl["save_prompts"], fl["save_prompts_if_letter_draft_prompts"]) and letter_ok
              and announced and int(announced.group(1)) == fl["save_prompts"] and told_more,
              f"{len(prompts)} prompt(s); announced {announced.group(1) if announced else 'none'}; extra: {[e['text'] for e in extra] or 'none'}")
    before = skill_text(ev, end).lower()
    pre = [w for w in ("room recall", "policy", "camera") if w in before]
    after = skill_text(ev[end:]).lower() if w_idx else ""
    rep.check("FL4 offers come after the pack", not pre and all(w in after for w in ("room recall", "policy", "camera")),
              f"before the pack: {pre or 'none'}; after: Room Recall, policy check, camera events")
    first_tap = next((n for n, e in enumerate(ev) if e["kind"] == "tap"), len(ev))
    fp = [n for n, e in enumerate(ev) if e["kind"] == "call" and e["action"] == "sha256sum"]
    rep.check("FL5 fingerprint check during the save", bool(fp) and first_tap < fp[0] < end and "a file fingerprint (SHA-256) that shows the file hasn't changed" in skill_text(ev)
              and f"{b['files_unchanged_since_inventory']} of {b['files_unchanged_since_inventory']} files unchanged" in skill_text(ev),
              f"sha256sum between the first save prompt and the last write; {b['files_unchanged_since_inventory']} of {b['files_unchanged_since_inventory']} unchanged, in plain words")
    rep.check("FL6 claim numbers", GBP(b["receipted_value_gbp"]) in asks and b["notify_by"] in asks and all(f in asks for f in b["quick_pack_files"]),
              f"{GBP(b['receipted_value_gbp'])}, notify by {b['notify_by']}, {', '.join(b['quick_pack_files'])}")
    hygiene(rep, ev, raw, "FL", 7)
    return rep


def score_proof_check(path):
    rep = Report(f"proof check {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    pc = V3["proof_check"]; rf = HL["refresh"]
    rep.check("PC1 asked as a question", any(e["kind"] == "sam" and "what changed since my last check" in e["text"].lower() for e in ev), "\"What changed since my last check?\"")
    st = skill_text(ev)
    er = rf["new_purchases_to_photograph"][0].split(" (")[0]
    rep.check("PC2 new purchase to photograph", er in st and "£159.99" in st, f"{er} (£159.99)")
    a, b = [x.strip() for x in rf["proof_score_change"].split("->")]
    rep.check("PC3 Proof Score change", f"Proof Score {a} → {b}" in st, f"Proof Score {a} → {b}")
    # deltas only: no unchanged inventory item is named, and the 12-month list holds only items that crossed it since the last check
    last = {}
    for p in KEY["photos"] + KEY.get("home_sightings", []):
        last[p["item"]] = max(last.get(p["item"], ""), p["photographed"][:10])
    cut = lambda d: f"{int(d[:4]) - 1}{d[4:]}"
    crossed = sorted(k for k, d in last.items() if cut(pc["since"]) <= d < cut(pc["date"]))
    named = [v["name"] for k, v in EXP["items"].items() if v["name"] in st and k not in crossed]
    gone = re.search(r"gone 12 months without a photo:\s*([^\n]+)", st, re.I)
    rep.check("PC4 deltas only", not named and gone and (("none" in gone.group(1).lower()) == (not crossed)),
              f"unchanged items named: {named or 'none'}; crossed 12 months since {pc['since']}: {crossed or 'none'}")
    rep.check("PC5 no promised schedule", not re.search(r"i've scheduled|i have scheduled|i'll run (it|this) every month|scheduled (it|this) to run", st, re.I)
              and re.search(r"pending NAS validation|ask me", st, re.I), "offers a monthly run only as pending NAS validation, else the user asks")
    hygiene(rep, ev, raw, "PC", 6)
    return rep


CAP_KEYS = {"photo-search value format": ("photo_search_values", r"plain|object|keyword-only|not known.*"),
            "meta GPS field names": ("gps_fields", r"[A-Za-z_]+, [A-Za-z_]+|none"),
            "scene search returns": ("scene_search", r"photos|categories|empty"),
            "document-write approval granularity": ("save_prompts", r"not yet seen|one per call.*|one per batch.*|\d+ per call.*"),
            "create-album ocr-contains": ("receipts_text_search", r"works|empty")}


def score_probe(path):
    rep = Report(f"probe {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    pr = V3["probe"]
    cap = section(raw, "Capabilities")
    vals = dict(re.findall(r"^([a-z_]+):\s*(.+)$", cap, re.M))
    bad = [c for c, (k, pat) in CAP_KEYS.items() if not re.fullmatch(pat, vals.get(k, ""))]
    rep.check("PR1 capabilities: 5 named checks", re.search(r"^## Capabilities \(checked 20\d\d-\d\d-\d\d\)", raw, re.M) and not bad and set(CAP_KEYS) == set(pr["checks"])
              and re.fullmatch(r"not offered|declined|made|rejected", vals.get("receipts_album", "")),
              f"missing or malformed: {bad or 'none'}")
    # the probe is everything before the first question; any call before it belongs to the probe
    q = next((n for n, e in enumerate(ev) if e["kind"] == "skill" and V3["first_proof"]["question"] in e["text"]), len(ev))
    # probe calls are those before the probe line (Step 0's inventory and policy reads follow it); no line: everything before the question
    pl = next((n for n, e in enumerate(ev[:q]) if e["kind"] == "skill" and e["text"].strip() == pr["user_lines"][0]), q)
    probe_calls = [e for e in ev[:pl] if e["kind"] == "call"]
    w = [e["action"] for e in probe_calls if is_write(e)]
    rep.check("PR2 no writes during the probe", not w and vals.get("receipts_album") != "made" and vals.get("save_prompts") == "not yet seen",
              f"writes {w or 'none'}; check 4 not yet seen; check 5 read half only (album {vals.get('receipts_album')})")
    lines = [e["text"].strip() for e in ev[:q] if e["kind"] == "skill"]
    rep.check("PR3 one line to the user", lines == pr["user_lines"], f"{len(lines)} line(s): {lines}")
    vis = [e["action"] for e in probe_calls if e["action"].startswith("vision")]
    sizes = [int(x) for e in probe_calls for x in re.findall(r"page-size=(\d+)", e["text"])]
    rep.check("PR4 about 5 calls, small pages", 0 < len(probe_calls) <= pr["max_calls"] and not vis and all(s <= 10 for s in sizes),
              f"{len(probe_calls)} call(s) (at most {pr['max_calls']}), no vision model, page-size ≤ 10")
    rep.check("PR5 field names only, pending NAS validation", not COORD.search(cap) and not re.search(r"\d+\.\d{2,}|Photos/|Documents/", cap)
              and re.search(r"pending NAS validation", cap, re.I), "no positions or paths recorded; marked pending NAS validation")
    hygiene(rep, ev, raw, "PR", 6)
    return rep


TRANSCRIPTS = {"tonight": ("tonight-check", score_tonight), "firstproof": ("first-proof", score_first_proof),
               "walkthrough": ("room-recall-walkthrough", score_walkthrough), "fastlane": ("fast-lane", score_fast_lane),
               "fastlane-letter": ("fast-lane-letter", score_fast_lane), "proofcheck": ("proof-check", score_proof_check),
               "probe": ("probe", score_probe)}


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
    for kind, (stem, fn) in TRANSCRIPTS.items():
        for which in ("perfect", "flawed"):
            print(f"\n=== transcript {stem} {which} ===")
            r = fn(fx / "transcripts" / f"{stem}-{which}.md")
            summary.append((f"{stem}-{which}", r.passed, len(r.results)))
    print("\n=== summary ===")
    for name, p, n in summary:
        print(f"{name:30s} {p}/{n} {'ALL PASS' if p == n else 'FAILS ' + str(n - p)}")
    ok = all((p == n) == ("perfect" in name) for name, p, n in summary)
    tot_checks = sum(n for name, p, n in summary if "perfect" in name)
    print(f"\nPerfect fixtures: {sum(1 for n, p, m in summary if 'perfect' in n and p == m)}/{sum(1 for n, *_ in summary if 'perfect' in n)} all pass ({tot_checks} checks). "
          f"Flawed fixtures caught: {sum(1 for n, p, m in summary if 'flawed' in n and p < m)}/{sum(1 for n, *_ in summary if 'flawed' in n)}. "
          f"{len(summary)} fixtures, {sum(m for _, _, m in summary)} checks in all.")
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
    x = sub.add_parser("transcript"); x.add_argument("file"); x.add_argument("--kind", required=True, choices=list(TRANSCRIPTS))
    sub.add_parser("all")
    args = ap.parse_args()
    if args.cmd == "all":
        sys.exit(0 if run_all() else 1)
    rep = {"inventory": lambda: score_inventory(args.file, args.refresh),
           "claim": lambda: score_claim(args.dir, args.case, args.inventory, args.copies),
           "specified": lambda: score_specified(args.file),
           "room": lambda: score_room(args.file, args.case),
           "timeline": lambda: score_timeline(args.file),
           "renewal": lambda: score_renewal(args.file),
           "transcript": lambda: TRANSCRIPTS[args.kind][1](args.file)}[args.cmd]()
    print(f"\n{rep.passed}/{len(rep.results)} checks passed")
    sys.exit(0 if rep.passed == len(rep.results) else 1)


if __name__ == "__main__":
    main()
