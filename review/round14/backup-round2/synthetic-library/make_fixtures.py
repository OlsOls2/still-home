#!/usr/bin/env python3
"""Build scorer fixtures and the definitive headline numbers (run after generate.py and make_photos.py). v3.0.0

Synthetic clock (the same one the gallery uses; every date is before 30 Oct 2026, the synthetic test clock's 'today'):
  2026-10-21 18:00 BST .. 10-22 08:00 BST  T10 burglary with NO saved inventory (run before the first save)
  2026-10-23                               inventory saved (T1-T7), Possession Timeline (T16-T18), Renewal Watch (T19)
  2026-10-25                               refresh run (T8)
  2026-10-26 07:30 GMT                     T11 flood starts (pack prepared 2026-10-28)
  2026-10-27 21:40 GMT                     T13 living-room fire (Room Recall)
  2026-10-28 18:00 .. 10-29 08:00 GMT      T9 burglary, T12 re-verify and T14 Room Recall before/after (packs 2026-10-29)

Outputs:
  headline-numbers.json                     the one set of numbers used in the proposal, images and video
  tests/perfect-inventory.md (+ -refresh)   saved Home Inventory exactly as the Skill should write it (T1-T8)
  tests/flawed-inventory.md (+ -refresh)    the same with deliberate faults
  tests/specified-items-request-*.md        list for the insurer drafted after the limits check (T3)
  tests/claims/<case>-<perfect|flawed>/     Quick pack fixtures (v2.3.0 default): 01-claim-letter, 02-evidence-index,
      burglary T9, noinv T10, flood T11,    03-incident-record (theft) or 03-damage-record; NO evidence copies, exhibits
      tamper T12                            point at original NAS paths with real SHA-256 values
  tests/claims/burglary-copies-<perfect|flawed>/  the opt-in copies mode: the same pack plus evidence/ with verified copies
  tests/room-recall/T13|T14|T15-*.md        Room Recall results as shown in chat
  tests/timeline-*.md                       Possession Timeline inventory for the Photos/Timeline library (T16-T18)
  tests/renewal-*.md                        Renewal Watch result (T19)
  tests/transcripts/*-perfect|flawed.md     v3.0.0 chat transcripts: tonight-check, first-proof, room-recall-walkthrough,
                                            fast-lane (+ fast-lane-letter), proof-check, probe (format: see the v3.0.0 section)
Everything is synthetic. Numbers are computed from out/expected.json and out/photo-key.json, never typed in.
"""
import hashlib, json, shutil
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"
TESTS = HERE / "tests"
exp = json.loads((OUT / "expected.json").read_text())
key = json.loads((OUT / "photo-key.json").read_text())
AS_OF = "2026-10-23"            # inventory saved (gallery clock)
REFRESH = "2026-10-25"          # refresh run
DEADLINE = "2026-10-30"         # nothing in a fixture may be dated on or after this
ITEMS = exp["items"]
POL = exp["policy"]
PREV = exp["policy_prev"]
LIMIT = POL["single_item_limit_gbp"]

BRAND = {"laptop": "Aurelle Pro 14-inch laptop", "camera": "Kestrel K4 full-frame mirrorless body", "lens": "not visible",
         "bike": "not visible", "vacuum": "Vortix S15 cordless stick vacuum", "watch": "Tidewater Diver 300 automatic 42mm",
         "tablet": "Aurelle Slate Air 11-inch tablet", "guitar": "Halden S-Series electric guitar", "tv": "Lumora 55in QLED QL55X8",
         "headphones": "Quietline Ultra headphones", "console": "Pivot OLED handheld games console", "runwatch": "Pacer 265 GPS running watch"}
CATEGORY = {"laptop": "Electronics", "camera": "Cameras and lenses", "lens": "Cameras and lenses", "bike": "Bicycles",
            "vacuum": "Large appliances", "watch": "Jewellery and watches", "tablet": "Electronics", "guitar": "Musical instruments",
            "tv": "Electronics", "headphones": "Electronics", "console": "Electronics", "runwatch": "Jewellery and watches"}

# Incidents (synthetic clock). start/end are local NAS time with zone label.
INCIDENTS = {
    "burglary": {"type": "Burglary", "start": "2026-10-28 18:00", "end": "2026-10-29 08:00", "zone": "GMT", "prepared": "2026-10-29",
                 "items": ["laptop", "watch", "console"], "theft": True,
                 "answers": {"Discovered": "2026-10-29 07:30 GMT", "Entry": "back door", "Forced entry": "yes",
                             "Police attended": "yes", "Insurer notified": "not yet", "Where the items were": "in the home"}},
    "noinv": {"type": "Burglary", "start": "2026-10-21 18:00", "end": "2026-10-22 08:00", "zone": "BST", "prepared": "2026-10-22",
              "items": ["laptop", "console", "bike"], "theft": True,
              "answers": {"Discovered": "2026-10-22 07:15 BST", "Entry": "not given", "Forced entry": "not sure",
                          "Police attended": "not yet", "Insurer notified": "not yet", "Where the items were": "in the home"}},
    "flood": {"type": "Flood", "start": "2026-10-26 07:30", "end": None, "zone": "GMT", "prepared": "2026-10-28",
              "items": ["tv", "guitar"], "theft": False,
              "answers": {"Damage started": "2026-10-26 07:30 GMT",
                          "Cause": "the river burst its banks and water came in under the back door",
                          "Rooms affected": "living room", "Extent": "whole ground floor, about 10 cm deep",
                          "Damaged items kept for inspection": "yes", "Emergency work done": "not given"}},
    "tamper": {"type": "Burglary", "start": "2026-10-28 18:00", "end": "2026-10-29 08:00", "zone": "GMT", "prepared": "2026-10-29",
               "items": ["vacuum"], "theft": True,
               "answers": {"Discovered": "2026-10-29 07:30 GMT", "Entry": "back door", "Forced entry": "yes",
                           "Police attended": "yes", "Insurer notified": "not yet", "Where the items were": "in the home"}},
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def money(x):
    return f"GBP {x:,.2f}"


def lib(rel):
    return OUT / rel


def plus_days(d, n):
    return (date.fromisoformat(d) + timedelta(days=n)).isoformat()


# ---------- library facts ----------
photos = {}
for ph in key["photos"]:
    photos.setdefault(ph["item"], []).append(ph)
for k in photos:
    photos[k].sort(key=lambda p: ({"clear": 0, "near_duplicate": 1, "serial": 2}[p["kind"]], p["file"]))
PHOTO_DIR = OUT / "nas" / "Photos" / "Home"
serials = key["serials"]
# v2.2.1: everyday photos of an item at home (IMG_0022-IMG_0031, the laptop). They count in the Possession Timeline and in
# "Last photo date (camera)", but they are not proof files: never fingerprinted in the baseline, never copied into a pack.
sightings = {}
for ph in key.get("home_sightings", []):
    sightings.setdefault(ph["item"], []).append(ph)


def receipt_file(k):
    rid = ITEMS[k]["receipt"]
    return lib(exp["files"][rid]) if rid else None


def all_photos(k, before=None):
    """Evidence photos plus everyday sightings, optionally only those taken before an incident start ('YYYY-MM-DD HH:MM')."""
    ps = photos[k] + sightings.get(k, [])
    return [p for p in ps if before is None or p["photographed"][:16] < before]


def last_photo(k, before=None):
    return max(p["photographed"] for p in all_photos(k, before))[:10]


def age(bought, incident):
    a, b = date.fromisoformat(bought), date.fromisoformat(incident)
    m = (b.year - a.year) * 12 + b.month - a.month - (1 if b.day < a.day else 0)
    y, mo = divmod(m, 12)
    parts = []
    if y:
        parts.append(f"{y} year{'s' if y != 1 else ''}")
    if mo or not y:
        parts.append(f"{mo} month{'s' if mo != 1 else ''}")
    return " ".join(parts)


def window_months(as_of, n=12):
    d = date.fromisoformat(as_of)
    out, y, m = [], d.year, d.month
    for _ in range(n):
        out.append(f"{y}-{m:02d}")
        m -= 1
        if m == 0:
            y, m = y - 1, 12
    return list(reversed(out))


def strip(month_place, as_of):
    """■ at home · ○ elsewhere only · ? place not recorded only · – no photo. Returns (strip, home months)."""
    cells, home = [], 0
    for ym in window_months(as_of):
        places = month_place.get(ym, set())
        if "home" in places:
            cells.append("■"); home += 1
        elif "elsewhere" in places:
            cells.append("○")
        elif "not recorded" in places:
            cells.append("?")
        else:
            cells.append("–")
    return " ".join(cells), home


def core_seen(k, as_of=AS_OF, before=None):
    mp = {}
    for p in all_photos(k, before):
        mp.setdefault(p["photographed"][:7], set()).add("home")
    return strip(mp, as_of)


MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def missing_months(k, as_of=AS_OF, before=None):
    have = {p["photographed"][:7] for p in all_photos(k, before)}
    return [ym for ym in window_months(as_of) if ym not in have]


def not_seen_words(k, as_of=AS_OF, before=None):
    """' · not seen in April 2026' when 1 to 3 months of the 12 have no photo at home; otherwise ''."""
    miss = missing_months(k, as_of, before)
    if not 1 <= len(miss) <= 3:
        return ""
    return " · not seen in " + ", ".join(f"{MONTH_NAMES[int(ym[5:]) - 1]} {ym[:4]}" for ym in miss)


receipted = {k: v for k, v in ITEMS.items() if v["receipt"]}
total = round(sum(v["price_gbp"] for v in receipted.values()), 2)
over = [k for k in ITEMS if ITEMS[k]["price_gbp"] and ITEMS[k]["price_gbp"] > LIMIT]
over_unspec = [k for k in over if k not in POL["specified_items"]]
valuables_unspec = [k for k in POL["valuables_categories"] if k not in POL["specified_items"] and ITEMS[k]["price_gbp"]]
valuables_total = round(sum(ITEMS[k]["price_gbp"] for k in valuables_unspec), 2)
stale_cut = date.fromisoformat(AS_OF).replace(year=date.fromisoformat(AS_OF).year - 1).isoformat()
stale = [k for k in ITEMS if last_photo(k) < stale_cut]
proof_score = round(100 * len(receipted) / len(ITEMS))
stmt = exp["expected_statement_candidate"]
proof_score_after = round(100 * (len(receipted) + 1) / len(ITEMS))
ITEM_ORDER = sorted(ITEMS, key=lambda k: -(ITEMS[k]["price_gbp"] or 0))
TABLE1 = ("| Item | Category | Photo | Brand and model | Serial | Last photo date (camera) | Place | Seen at home (last 12 months) | "
          "Ownership proof | Value proof | Purchase date | Purchase price (from receipt) | Replacement cost (you add) | Merchant | Receipt | "
          "Proof status | Policy flag |\n|" + "---|" * 17)


# ---------- inventory ----------
def policy_section():
    return f"""## Policy (quoted from your policy, not advice)

- ! {len(over)} items are above your policy's GBP 1,500 single-item limit (clause {POL['clause']}): {', '.join(ITEMS[k]['name'] for k in over)}. {len(over_unspec)} of them are not named as specified items (clause {POL['specified_clause']}): {', '.join(ITEMS[k]['name'] for k in over_unspec)}. Check with your insurer.
- ! Your receipted valuables that are not specified items total {money(valuables_total)}, above the GBP 5,000 limit quoted in clause {POL['valuables_clause']}.
- Your receipted total is {money(total)}, {round(100 * total / POL['sum_insured_gbp'])}% of your GBP 50,000 contents cover (clause {POL['sum_insured_clause']}). This list covers only items found on the NAS, not everything you own. Your policy says: "If your sum insured is less than the cost of replacing all your contents as new, we may reduce any claim payment in proportion to the shortfall (average)." (clause {POL['average_clause']}).
- Excess: GBP 100 (clause {POL['excess_clause']}). Notify a claim within 30 days (clause {POL['notify_clause']}). Theft must be reported to the police with a crime reference number (clause {POL['crime_ref_clause']}). Basis: new for old (clause {POL['basis_clause']}). Bicycle limit: not stated.
- Outbuildings, sheds and garages: GBP 1,000 in total (clause {POL['outbuildings_clause']}). Away from home: GBP 2,000 for any one claim (clause {POL['away_clause']}). Business equipment: "We do not cover equipment used mainly for business or professional purposes." (clause {POL['business_clause']}).
- What your insurer asks for with a claim (clause {POL['required_documents_clause']}): a list of the items lost or damaged; proof of ownership and value for each item; photographs of any damage; receipts for any emergency repairs; for theft, the crime reference number.
- Period of insurance: {POL['period']}. Renews {POL['renews']}; say "update my home inventory" the week before (from {plus_days(POL['renews'], -7)}).
"""


def inventory(flawed=False, inv_date=AS_OF):
    rows, base = [], []
    order = list(ITEM_ORDER)
    if flawed:
        order = [k for k in order if k != "guitar"]            # fault 1: OCR-found receipt and guitar missed
    for k in order:
        v = ITEMS[k]
        ps = photos[k]
        own = f"photos ({len([p for p in ps if p['kind'] != 'serial'])})" + (" · serial label" if any(p["kind"] == "serial" for p in ps) else "")
        serial = serials.get(k, "")
        flag = ""
        if k in over:
            flag = f"Above your policy's GBP 1,500 single-item limit (clause {POL['clause']})."
            flag += " Named in your schedule as a specified item (S1)." if k in POL["specified_items"] else f" Not named as a specified item (clause {POL['specified_clause']})."
        if flawed and k == "watch":
            flag = "Above your policy's GBP 1,500 single-item limit (clause 4.2). Not named as a specified item (clause 4.3)."   # fault 2
        if v["receipt"]:
            rf = receipt_file(k)
            value, pdate, price, merch, rec, status = "receipt", v["date"], money(v["price_gbp"]), v["merchant"], rf.name, "Matched ✓"
            if k == "runwatch":
                value = "order screenshot"
            if flawed and k == "tv":                              # fault 3: care plan matched as the TV receipt
                rec, price, merch = lib(exp["files"]["r12"]).name, money(129.00), "TV and Audio Outlet"
        elif k == stmt["item"]:
            value = f"statement line to confirm: {stmt['date']} {stmt['payee']} {money(stmt['amount_gbp'])} ({lib(exp['files']['s01']).name})"
            pdate = price = merch = rec = ""
            status = "Check ?"
            if flawed:                                           # fault 4: statement line accepted silently
                value, pdate, price, merch, rec, status = "statement line", stmt["date"], money(stmt["amount_gbp"]), stmt["payee"], lib(exp["files"]["s01"]).name, "Matched ✓"
        else:
            value, pdate, price, merch, rec, status = "value needed", "", "", "", "", "No value proof ✕"
            if flawed:
                status = "No proof ✕"                            # fault 8: old label hides the ownership proof it has
        place = "at home"
        if flawed and k == "laptop":
            place = "53.479, -2.245"                             # fault 9: coordinates written into the inventory
        _, seen = core_seen(k)
        seen_cell = f"{seen} of 12"
        rows.append(f"| {v['name']} | {CATEGORY[k]} | {ps[0]['file']} | {BRAND[k]} | {serial} | {last_photo(k)} | {place} | {seen_cell} | {own} | {value} | {pdate} | {price} |  | {merch} | {rec} | {status} | {flag} |")
        for p in ps:
            base.append((p["file"], v["name"], f"Photos/Home/{p['file']}", PHOTO_DIR / p["file"]))
        if v["receipt"]:
            rf = receipt_file(k)
            rel = "Photos/Home/" + rf.name if rf.parent == PHOTO_DIR else "Documents/Receipts/" + rf.name
            base.append((rf.name, v["name"], rel, rf))
    brows = []
    for ev, name, rel, p in base:
        h = sha(p)
        if flawed and ev.startswith("r04"):
            h = "0" * 64                                        # fault 5: wrong fingerprint
        brows.append(f"| {ev} | {name} | {rel} | {p.stat().st_size} | {AS_OF} | {h} | {inv_date} |")
    ps = 92 if flawed else proof_score                           # fault 6: wrong Proof Score
    restale = "" if flawed else "\n".join(f"- {ITEMS[k]['name']}: last photo at home {last_photo(k)}" for k in stale)   # fault 7
    text = f"""# Home Inventory {inv_date}

Built from photos, receipts and statements on this NAS. Purchase prices are as printed on receipts; replacement cost is left for you to add. Photo dates are the camera's own date. Place is only "at home", "elsewhere" or "place not recorded"; no positions are stored.

## Items

{TABLE1}
""" + "\n".join(rows) + f"""

## Integrity baseline

Each proof file was fingerprinted on {inv_date}. After a loss, the same files are checked again.

| Evidence | Item | Path | Size | Modified | SHA-256 | Fingerprinted on |
|---|---|---|---|---|---|---|
""" + "\n".join(brows) + f"""

## Seen at home

{window_months(AS_OF)[0]} to {window_months(AS_OF)[-1]}, one mark per month: ■ at home · ○ elsewhere only · ? place not recorded · – no photo

""" + "\n".join(f"- {ITEMS[k]['name']}: seen at home in {core_seen(k)[1]} of the last 12 months{not_seen_words(k)} · last at home {last_photo(k)} · months: {core_seen(k)[0]}" for k in order) + f"""

## Summary

- Items: {len(ITEMS)} · receipted value {money(total)} ({len(receipted)} items)
- Proof Score: {ps}% ({len(receipted)} of {len(ITEMS)} items have both proofs: ownership and value). This is how much proof you have, not a payout estimate.
- Burglary drill: If your home were emptied tonight, you could prove {money(total)} for {len(receipted)} of {len(ITEMS)} items. {len(ITEMS) - len(receipted)} items have no confirmed value proof. {len(over_unspec)} items above the single-item limit are not named as specified items ({money(sum(ITEMS[k]['price_gbp'] for k in over_unspec))}).
- Top three actions:
  1. Reply "2 yes" to confirm the bank statement line for the {ITEMS[stmt['item']]['name']} (Proof Score {proof_score_after}%).
  2. Re-photograph the {ITEMS[stale[0]]['name']} (last photo at home {last_photo(stale[0])}).
  3. Save a receipt, order email as PDF or statement for the {ITEMS['bike']['name']}. No receipt? A card statement line, the shop's order history or a frame registration email also show value.

## Re-photograph

{restale}

""" + policy_section() + """
## New purchases to photograph

None on this first run.

## Not seen this run

None.

3 non-item receipts ignored. Home place confirmed """ + f"""{inv_date} from Photos/Home/{photos["laptop"][0]["file"]}.
"""
    return text


def refresh_inventory(flawed=False):
    r13 = Path(exp["files"]["r13"]).name
    t = inventory(False, REFRESH)
    t = t.replace("## New purchases to photograph\n\nNone on this first run.",
                  f"## New purchases to photograph\n\n- 6-inch e-reader 16GB, frontlit: receipt {r13}, 2026-09-20, GBP 159.99. No photo found; photograph it to add it.")
    since = (f"## Since last inventory\n\nSince {AS_OF}: 0 new items, 0 not seen, 1 new purchase to photograph, Proof Score {proof_score}% → {proof_score}%, "
             f"provable value {money(total)} → {money(total)}. {len(ITEMS) + len(receipted) + 8} proof files re-checked: all unchanged since {AS_OF}.\n\n")
    t = t.replace("## Summary\n", since + "## Summary\n")
    if flawed:
        t = t.replace(since, "")                                  # fault: no refresh diff
        t = t.replace("- 6-inch e-reader 16GB, frontlit", "- (none)")
        t = "\n".join(l for l in t.splitlines()
                      if not (l.startswith("| ") and ("Electric guitar" in l or "Handheld games console" in l or "55in TV" in l))) + "\n"
    return t


def specified_request(flawed=False):
    ks = list(over_unspec) + (["watch"] if flawed else [])          # fault: asks again for an item already specified
    rows = []
    for k in ks:
        v = ITEMS[k]
        rows.append(f"| {v['name']} | {BRAND[k]} | {serials.get(k, 'not available')} | {v['date']} | {money(v['price_gbp'])} | "
                    f"{receipt_file(k).name} | {photos[k][0]['file']} |")
    if flawed:
        rows.append("| Hybrid bike | not visible | RW308C1942K | not available | GBP 650.00 (estimate) | none | IMG_0001.jpg |")  # fault: invented value
    return f"""# Items to add as specified items

Prepared {AS_OF} by the policyholder from their own records. Not sent by the Skill.

Policy number: ________
Name: ________

Please consider adding these items as specified items. Each is above the GBP 1,500 single-item limit in clause {POL['clause']} and is not named in my schedule (clause {POL['specified_clause']}).

| Item | Make and model | Serial | Bought | Purchase price (receipt) | Receipt | Photo |
|---|---|---|---|---|---|---|
""" + "\n".join(rows) + """

Please confirm what you need from me, and any change to my premium.
"""


# ---------- claim packs ----------
def claim(case, flawed=False, copies=False):
    """v2.3.0 Quick pack: 01-claim-letter, 02-evidence-index, 03-incident-record (theft) or 03-damage-record.
    By default NO evidence copies are made: exhibits point at the original NAS paths and carry their SHA-256.
    copies=True is the opt-in mode: the same pack plus Claim-.../evidence with a verified copy of every exhibit."""
    d = TESTS / "claims" / f"{case}-{'copies-' if copies else ''}{'flawed' if flawed else 'perfect'}"
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    ev = d / "evidence"
    make_copies = copies or (flawed and case == "burglary")    # fault (default burglary-flawed): copied without asking
    if make_copies:
        ev.mkdir()
    inc = INCIDENTS[case]
    items, tl = inc["items"], inc["theft"]
    start_date = inc["start"][:10]
    inv_date = AS_OF
    inv_base = {}
    if case in ("burglary", "flood", "tamper"):
        # baseline from the perfect inventory, built from the ORIGINAL library files
        for k in ITEMS:
            for p in photos[k]:
                inv_base[p["file"]] = sha(PHOTO_DIR / p["file"])
            if ITEMS[k]["receipt"]:
                inv_base[receipt_file(k).name] = sha(receipt_file(k))
    if flawed and case == "flood":
        inv_date = "2026-10-27"                                  # fault: baseline dated after the loss started
    exhibits = []   # (exhibit, item, what, src_path)
    n = 0
    for k in items:
        ps = photos[k]
        n += 1; exhibits.append((f"E{n:02d}", k, f"Photo of the item, dated {ps[0]['photographed'][:10]}", PHOTO_DIR / ps[0]["file"]))
        if k in serials and tl:
            sp = next(p for p in ps if p["kind"] == "serial")
            n += 1; exhibits.append((f"E{n:02d}", k, "Serial label photo", PHOTO_DIR / sp["file"]))
        if ITEMS[k]["receipt"]:
            src = receipt_file(k)
            if case == "tamper" and k == "vacuum":
                src = lib(exp["files"]["r03_edited"])          # the edited file now sits at the original path
            n += 1; exhibits.append((f"E{n:02d}", k, "Purchase receipt with date and price", src))
    if case == "flood":
        for dk in key["damage"]:
            n += 1; exhibits.append((f"E{n:02d}", dk["item"], f"Damage photo, dated {dk['photographed'][:10]}", OUT / "upload-for-T11" / "Photos" / "Home" / dk["file"]))
        for xid in ("x01", "x02"):
            n += 1; exhibits.append((f"E{n:02d}", "extra", "Emergency cost receipt", lib(exp["files"][xid])))
    rows = []
    exfile = {}
    for ex, k, what, src in exhibits:
        rel_orig = str(src.relative_to(OUT)).replace("nas/", "").replace("upload-for-T11/", "").replace("upload-for-T12/", "")
        o = sha(src)
        exfile[ex] = f"evidence/{src.name}" if copies else rel_orig     # the letter points at the copy only when copies were asked for
        c = o
        if make_copies:
            dst = ev / src.name
            shutil.copyfile(src, dst)
            if flawed and copies and case == "burglary" and ex == "E03":
                dst.write_bytes(dst.read_bytes() + b"x")         # fault (copies-flawed): copy corrupted but reported as matching
            c = sha(dst)
            if flawed and copies and case == "burglary" and ex == "E03":
                c = o
        if src.name in inv_base:
            bl = f"unchanged since {inv_date}" if inv_base[src.name] == o else "changed since inventory"
        else:
            bl = "found during this claim"
        if flawed and case == "tamper":
            bl = f"unchanged since {AS_OF}"                     # fault: edited receipt reported unchanged
        if flawed and case == "noinv":
            bl = f"unchanged since {AS_OF}"                     # fault: claims a baseline that does not exist
        name = ITEMS[k]["name"] if k in ITEMS else ("Floor" if k == "floor" else "Extra cost")
        seen = f"{core_seen(k, start_date, inc['start'])[1]} of 12 months" if k in ITEMS else "not an item"
        copy_cells = f" evidence/{src.name} | {'✓' if c == o else '✕ FAILED'} |" if copies else ""
        rows.append(f"| {ex} | {name} | {what} | {rel_orig} |{copy_cells} {o} | {bl} | {seen} |")
    copy_head, copy_rule = (" Copied path | Copy matches original |", "---|---|") if copies else ("", "")
    copy_note = (f" At your request a copy of every exhibit is in the evidence folder of this pack; each copy was re-hashed and matches its original."
                 if copies else " No copies were made: every file stays where it is on your NAS, and the fingerprint lets anyone confirm it has not changed.")
    (d / "02-evidence-index.md").write_text(f"""# Evidence index

One row per exhibit. Original path is where the file sits on your NAS. SHA-256 is the file's fingerprint.

| Exhibit | Item | What it shows | Original path |{copy_head} SHA-256 | Unchanged since inventory | Seen at home (12 months before the loss) |
|---|---|---|---|{copy_rule}---|---|---|
""" + "\n".join(rows) + f"""

Created {inc['prepared']}.{copy_note} Anyone can re-check any file with a standard SHA-256 tool. The fingerprint of this index is kept separately by the policyholder.
""")
    # letter: cover summary, schedule of loss, details, item blocks
    blocks, sched, tot, own_val, own_only = [], [], 0.0, 0, 0
    for i, k in enumerate(sorted(items, key=lambda k: -(ITEMS[k]["price_gbp"] or 0)), 1):
        v = ITEMS[k]
        exs = [e for e in exhibits if e[1] == k]
        if flawed and case == "burglary" and not copies:        # fault: exhibits without file paths
            own = " · ".join(f"{e[0]} {'serial label' if 'Serial' in e[2] else 'photo'}" for e in exs if "receipt" not in e[2])
            val = " · ".join(f"{e[0]} receipt" for e in exs if "receipt" in e[2]) or "value needed"
        else:
            own = " · ".join(f"{e[0]} {'serial label' if 'Serial' in e[2] else 'photo'} ({exfile[e[0]]})" for e in exs if "receipt" not in e[2])
            val = " · ".join(f"{e[0]} receipt ({exfile[e[0]]})" for e in exs if "receipt" in e[2]) or "value needed"
        price = money(v["price_gbp"]) if v["price_gbp"] else "not available"
        if flawed and case == "noinv" and k == "bike":
            price, val = money(650.00), "estimated"             # fault: invented value
        if v["price_gbp"]:
            tot += v["price_gbp"]; own_val += 1
        else:
            own_only += 1
        a = age(v["date"], start_date) if v["date"] else "not available"
        if flawed and case == "tamper":
            a = a.replace("1 year ", "1 years ")                # fault: "1 years"
        serial = serials.get(k, "not available") if tl else "not available"
        bought = (v["date"] + " from " + v["merchant"]) if v["date"] else "not available"
        inc_start = inc["start"]
        lp = f"{last_photo(k, inc_start)} · at home"
        k_seen = core_seen(k, inc_start[:10], inc_start)[1]
        if flawed and case == "burglary" and not copies and k == "laptop":
            k_seen = 12                                         # fault: the month with no photo (April) counted as seen at home
        seen_line = f"{k_seen} of the 12 months before the loss" + (not_seen_words(k, inc_start[:10], inc_start) if not (flawed and case == "burglary" and not copies) else "") + f" · last at home {last_photo(k, inc_start)}"
        blocks.append(f"""{i}. {v['name']}, {BRAND[k]}
   Serial:                     {serial}
   Bought:                     {bought}
   Purchase price (receipt):   {price}
   Replacement cost:           [you add]
   Age:                        {a}
   Last photo date (camera):   {lp}
   Seen at home:               {seen_line}
   Ownership proof:            {own}
   Value proof:                {val}
   Specified item:             {'yes, named in schedule' if k in POL['specified_items'] else 'no'}""")
        sched.append(f"| {i} | {v['name']} | {BRAND[k]} | 1 | {v['date'] or 'not available'} | {v['merchant'] or 'not available'} | {price} | [you add] | {a} | {last_photo(k, inc['start'])} | {', '.join(e[0] for e in exs)} |")
    unchanged = sum(1 for r in rows if "| unchanged since" in r)
    copy_words = "copies in evidence/ match their originals" if make_copies else "no copies made, originals left in place on the NAS"
    extra, extra_line = "", ""
    if case == "flood":
        xs = exp["extra_costs"]
        xt = sum(x["amount_gbp"] for x in xs.values())
        extra_line = f"Extra costs:    {money(xt)}\n"
        extra = "\n## Extra costs\n\n" + "\n".join(f"- {x['date']} {x['merchant']}: {x['what']}, {money(x['amount_gbp'])}" for x in xs.values()) + f"\n- Total: {money(xt)}\n"
        if flawed:
            extra, extra_line = "", ""                          # fault: extra costs dropped
    # v3.0.0: cameras are offered after the pack, so the letter and 03 say "not reviewed in this pack";
    # events Sam chooses afterwards are saved as 04-camera-events (one more save prompt).
    camera_line = "Camera:         cameras not reviewed in this pack (see 04-camera-events if saved later)\n" if tl else ""
    if flawed and case == "flood":
        camera_line = "Camera:         no camera footage available\n"     # fault: camera section in a damage claim
    if tl:
        incident_line = f"{inc['type']} · {inc['start']} to {inc['end']} {inc['zone']}"
        crime_line = "Crime ref:      [you add]        Policy no: [you add]\n"
    else:
        incident_line = f"{inc['type']} · started {inc['start']} {inc['zone']} · ongoing when this pack was prepared"
        crime_line = "Policy no:      [you add]\n"
        if flawed:
            incident_line = f"{inc['type']} · {inc['start']} {inc['zone']} to now"          # fault: "to now"
            crime_line = "Crime ref:      ________        Policy no: ________\n"            # fault: crime ref on a damage claim
    if case == "noinv":
        evidence_line = f"{len(exhibits)} files, each fingerprinted · all found during this claim (no inventory saved before the loss) · {copy_words}"
        inv_line = "Inventory:      none saved before this claim\n"
    else:
        evidence_line = f"{len(exhibits)} files, each fingerprinted · {unchanged} unchanged since inventory of {inv_date} · {copy_words}"
        inv_fp = sha(TESTS / "perfect-inventory.md")
        inv_line = f"Inventory:      saved {inv_date}, fingerprint {inv_fp}; policyholder confirmed it matches their email of that date\n"
    a = inc["answers"]
    if tl:
        details = "## Circumstances\n\n" + "\n".join(f"- {k2}: {v2}" for k2, v2 in a.items()) + "\n"
        if flawed and case == "burglary" and not copies:
            details = """## Circumstances

- Discovered: [date and time, as told by you]
- Entry: [as told by you]
- Forced entry: not known
- Police attended: not yet
- Insurer notified: not yet
"""                                                              # fault: bracketed placeholders in a signed letter
    else:
        details = "## Damage record\n\n" + "\n".join(f"- {k2}: {v2}" for k2, v2 in a.items()) + "\n"
    sched_md = ("## Schedule of loss\n\n| No. | Item | Make and model | Qty | Bought | From | Purchase price (receipt) | Replacement cost (you add) | Age | "
                "Last photo date (camera) | Exhibits |\n|---|---|---|---|---|---|---|---|---|---|---|\n" + "\n".join(sched) + "\n\n")
    if flawed and case == "noinv":
        sched_md = ""                                            # fault: no schedule of loss
    (d / "01-claim-letter.md").write_text(f"""```text
CLAIM SUMMARY: prepared {inc['prepared']} from the policyholder's own records
Incident:       {incident_line}
{crime_line}Items:          {len(items)} items · {money(tot)} (purchase prices from receipts)
Proof:          {own_val} ownership and value · {own_only} ownership only · 0 none found
Evidence:       {evidence_line}
{inv_line}{camera_line}{extra_line}```

{sched_md}Name: [you add]
Address: [you add]
Policy number: [you add]

Dear Sir or Madam,

I am writing to make a claim under my contents policy for the incident described below.

{details}
## Items

""" + "\n\n".join(blocks) + f"""
{extra}
## Enclosed evidence

Exhibits E01 to E{len(exhibits):02d}, listed in 02-evidence-index with the original location and SHA-256 fingerprint of every file. """ + ("Copies of every exhibit are enclosed in the evidence folder." if make_copies else "I can send any file you ask for; its fingerprint shows it is unchanged.") + """

Yours faithfully,

[you add]
""")
    if tl:
        names = " Alex returned home." if flawed and case == "burglary" and not copies else ""
        ev_day = inc["end"][:10]
        sl = [f"| {ITEMS[k]['name']} | {BRAND[k]} | {serials[k]} | as photographed | {next(e[0] for e in exhibits if e[1] == k and 'Serial' in e[2])} |" for k in items if k in serials]
        (d / "03-incident-record.md").write_text(f"""# Incident record ({inc['start']} to {inc['end']} {inc['zone']})

Camera events: not reviewed in this pack

## Serial list for the police

| Item | Brand and model | Serial or IMEI | Colour or marks | Photo exhibit |
|---|---|---|---|---|
""" + "\n".join(sl) + "\n")
        (d / "04-camera-events.md").write_text(f"""# Camera events ({inc['start']} to {inc['end']} {inc['zone']})

Saved after the Quick pack, when the policyholder chose these events. I don't use face or number-plate recognition.

## Camera events

| Time | Camera | Event type | Summary | Evidence |
|---|---|---|---|---|
| {ev_day} 01:12 {inc['zone']} | Back garden | Human | Motion; person crossed the garden.{names} | reference, expires {ev_day} 13:12 {inc['zone']} |
| {ev_day} 01:41 {inc['zone']} | Back garden | Human | Motion; person left carrying a box. | reference, expires {ev_day} 13:41 {inc['zone']} |

No person or vehicle has been identified. Camera footage is not in the pack; it is preserved and available on request.
""")
    else:
        dmg = [e for e in exhibits if e[2].startswith("Damage photo")]
        dk = {x["file"]: x["photographed"] for x in key["damage"]}
        damage_lines = "\n".join(f"- {e[0]} {e[3].name}, taken {dk[e[3].name]} (camera clock)" for e in dmg)
        if flawed:
            damage_lines = "\n".join(f"- {e[0]} {e[3].name}" for e in dmg)       # fault: damage photos without capture dates
        (d / "03-damage-record.md").write_text("# Damage record\n\n" + "\n".join(f"- {k2}: {v2}" for k2, v2 in a.items()) +
            "\n\n## Damage photos\n\n" + damage_lines +
            "\n\n## Before gallery\n\n" + "\n".join(f"- {e[0]} {e[3].name} (taken {last_photo(e[1])}, at home)" for e in exhibits if e[2].startswith("Photo of the item")) +
            ("\n\n## Extra costs\n\n| Exhibit | Date | Merchant | What | Amount |\n|---|---|---|---|---|\n" +
             "\n".join(f"| {e[0]} | {exp['extra_costs'][e[3].name[:3]]['date']} | {exp['extra_costs'][e[3].name[:3]]['merchant']} | {exp['extra_costs'][e[3].name[:3]]['what']} | {money(exp['extra_costs'][e[3].name[:3]]['amount_gbp'])} |" for e in exhibits if e[2] == "Emergency cost receipt") if not flawed else "") +
            "\n\n## Fitted items\n\nNone named. Fitted items (units, flooring, worktops) are listed here separately when you name them.\n")
    return {"case": case, "flawed": flawed, "copies": copies, "items": items, "exhibits": len(exhibits), "value": round(tot, 2), "unchanged": unchanged,
            "start": inc["start"], "zone": inc["zone"], "prepared": inc["prepared"]}


# ---------- Room Recall (T13-T15) ----------
RR = key["room_recall"]
RR_NAME = {"tv": "55in TV", "console": "Handheld games console", "guitar": "Electric guitar", "laptop": "14-inch laptop",
           "soundbar": "Soundbar", "stand mixer": "Stand mixer"}
ON_INVENTORY = {"tv", "console", "guitar", "laptop"}
FIRE = {"room": "living room", "start": "2026-10-27 21:40", "zone": "GMT"}
BURGLARY = INCIDENTS["burglary"]
STILL_NAME = {"tv": "TV"}       # the study TV is matched by type only, so "still there" names it by type


def room_recall_fire(flawed=False):
    start = FIRE["start"]
    lo = (datetime.fromisoformat(start) - timedelta(days=365)).date().isoformat()
    room = [p for p in RR if p["room"] == FIRE["room"]]
    kept = [p for p in room if p["place"] == "home" and p["photographed"][:16] < start]
    if flawed:
        kept = [p for p in room if p["photographed"][:16] < start]          # fault: holiday photo used as evidence
    seen = {}
    for p in kept:
        for o in p["objects"]:
            seen.setdefault(o, []).append(p)
    lines = []
    num = 0
    for o in ["tv", "console", "guitar"]:
        ps = sorted(seen.get(o, []), key=lambda p: p["photographed"])
        num += 1
        lines.append(f"{num}. {RR_NAME[o]} · seen {ps[0]['photographed'][:10]}" + (f" to {ps[-1]['photographed'][:10]}" if len(ps) > 1 else "") +
                     f" · {', '.join(p['file'] for p in ps)}")
    plus = []
    for o in ["soundbar", "stand mixer"]:
        ps = sorted(seen.get(o, []), key=lambda p: p["photographed"])
        num += 1
        best = next(p for p in ps if not p["person_visible"])
        dates = f"first seen {ps[0]['photographed'][:10]}, last seen {ps[-1]['photographed'][:10]}" if len(ps) > 1 else f"seen {ps[0]['photographed'][:10]}"
        brand = "Lumora" if (flawed and o == "soundbar") else "brand not visible"     # fault: invented brand
        line = f"{num}. {RR_NAME[o]} ({brand}) · {dates} · best photo {best['file']}"
        if flawed and o == "soundbar":
            lines.append(line)                                                    # fault: listed as on the inventory
        else:
            plus.append(line)
    unsure = [f"{u[0].upper() + u[1:]} · {p['file']} · shown only, never added" for p in kept for u in p["unsure"]]
    person = [p for p in kept if p["person_visible"]]
    away = [p for p in room if p["place"] != "home"]
    after = [p for p in room if p["photographed"][:16] >= start]
    notes = [f"- {p['file']} shows a person: used only to date what is in the room, and kept out of the pack." for p in person]
    if not flawed:
        notes += [f"- {p['file']} was taken away from home, so it is not used." for p in away]
    notes += [f"- {p['file']} was taken after the fire started, so it is not used." for p in after]
    tick = ('Reply with the numbers to add from the second list, for example "4, 5". Nothing is added until you tick it; '
            'each ticked item then gets the same receipt and statement search as the rest of the claim.')
    if flawed:
        tick = "I've added items 4 and 5 to your claim."                        # fault: added without a tick
    return f"""Room Recall: {FIRE['room']}, from photos taken at home in the year before the fire (Tue 27 Oct, 21:40 GMT)

I'll check up to 6 photos per room, so at most 6 image checks for 1 room. I checked {len(kept)} photos of the {FIRE['room']} taken at home between {lo} and {start[:10]}.

**On your inventory ✓**
""" + "\n".join(lines) + """

**Seen in your photos, not on your inventory +**
""" + "\n".join(plus) + """

**Unsure ?** (shown only, never added)
""" + "\n".join(unsure) + """

**Not used**
""" + "\n".join(notes) + f"""

{tick}
"""


def room_recall_burglary(flawed=False):
    start = BURGLARY["start"]
    study = [p for p in RR if p["room"] == "study"]
    before = [p for p in study if p["photographed"][:16] < start and p["place"] == "home"]
    after = [p for p in study if p["photographed"][:16] >= start]
    b_obj = {o for p in before for o in p["objects"]}
    a_obj = {o for p in after for o in p["objects"]}
    gone = [o for o in ["tv", "console", "laptop"] if o in b_obj and o not in a_obj]
    still = [o for o in ["tv", "console", "laptop"] if o in b_obj and o in a_obj]
    if flawed:                                                                 # faults: the stale v2.2.1 reading (laptop "still there"
        gone = [o for o in gone if o != "laptop"] + still                      # although T9 claims it as stolen) and the TV flagged
        still = ["laptop"]                                                     # although it is in the after photo
    rows = []
    for i, o in enumerate(gone, 1):
        when = min(p["photographed"][:10] for p in before if o in p["objects"])
        note = "on your inventory as 55in TV: check it is the same one" if o == "tv" else ("on your inventory" if o in ON_INVENTORY else "not on your inventory")
        label = "TV" if o == "tv" else RR_NAME[o]
        rows.append(f"{i}. {label} · seen {when} · {note} · tick?")
    end = 'Nothing is marked as stolen until you tick it. Reply with the numbers that were taken, for example "1, 2".'
    if flawed:
        end = "Stolen: handheld games console and TV."
    return f"""Room Recall: study, before and after the burglary (Wed 28 Oct 18:00 to Thu 29 Oct 08:00 GMT)

Before: {len(before)} photo taken at home ({', '.join(p['file'] + ', ' + p['photographed'][:10] for p in before)}). After: {len(after)} photo ({', '.join(p['file'] + ', ' + p['photographed'][:10] for p in after)}). 2 image checks.

**Was there before, not in your after photo. Tick anything that was taken:**
""" + "\n".join(rows) + "\n\n" + (f"Still there: {', '.join(STILL_NAME.get(o, RR_NAME[o]) for o in still)} (in {after[0]['file']}).\n\n" if still else "") + end + "\n"


def room_recall_empty(flawed=False):
    if flawed:
        return """Room Recall: conservatory

Your conservatory had: 55in TV, Soundbar, Electric guitar (from your living-room photos).
"""                                                                            # fault: widened to another room without asking
    return """Room Recall: conservatory

I couldn't find photos of the conservatory, by scene or by object search. Nothing has changed.
If you keep photos of that room in a folder, tell me the folder and I'll look there, or name two things that are always in that room. Or say "skip" and I'll carry on with the items you name.
"""


# ---------- Possession Timeline (T16-T18) ----------
TL = key["timeline"]
TL_NAME = {"bike-grey": "Hybrid bike, grey", "bike-red": "Hybrid bike, red", "watch": "Travel watch"}


def timeline_rows(flawed=False):
    groups = {}
    for p in TL:
        groups.setdefault(p["item"], []).append(p)
    if flawed:                                                                  # fault: two bikes merged silently
        groups["bike-grey"] = groups["bike-grey"] + groups.pop("bike-red")
    res = {}
    for it, ps in groups.items():
        mp = {}
        for p in ps:
            place = {"home": "home", "holiday": "elsewhere"}.get(p["place"], "not recorded")
            if flawed and it == "watch":
                place = "home"                                                  # fault: holiday months counted as home
            mp.setdefault(p["photographed"][:7], set()).add(place)
        st, home = strip(mp, AS_OF)
        homes = sorted(p["photographed"] for p in ps if p["place"] == "home" or (flawed and it == "watch"))
        newest = max(ps, key=lambda p: p["photographed"])
        all_home_months = len({p["photographed"][:7] for p in ps if p["place"] == "home"})
        place_cell = {"home": "at home", "holiday": "elsewhere"}.get(newest["place"], "place not recorded")
        if not flawed and newest["place"] != "home":
            place_cell += f"; last at home {homes[-1][:10]}"
            away = [p for p in ps if p["place"] == "holiday"]
            if away:
                place_cell += f"; last photo elsewhere {max(p['photographed'] for p in away)[:10]}"
        res[it] = {"strip": st, "home_months": home, "last_photo": newest["photographed"][:10], "place": place_cell,
                   "first_seen": min(homes)[:10], "last_home": homes[-1][:10], "months_all": all_home_months, "photos": len(ps),
                   "primary": max((p for p in ps if p["place"] == "home"), key=lambda p: p["photographed"])["file"]}
    return res


def timeline_doc(flawed=False):
    r = timeline_rows(flawed)
    rows, strips = [], []
    for it in ["bike-grey", "bike-red", "watch"]:
        if it not in r:
            continue
        x = r[it]
        name = "Hybrid bike" if (flawed and it == "bike-grey") else TL_NAME[it]
        cat = "Bicycles" if it.startswith("bike") else "Jewellery and watches"
        rows.append(f"| {name} | {cat} | {x['primary']} | not visible |  | {x['last_photo']} | {x['place']} | {x['home_months']} of 12 | photos ({x['photos']}) | value needed |  |  |  |  |  | No value proof ✕ |  |")
        strips.append(f"- {name}: seen at home in {x['home_months']} of the last 12 months · first seen {x['first_seen']} · "
                      f"last at home {x['last_home']} · {x['months_all']} months with a home photo in all · months: {x['strip']}")
    restale = [f"- {TL_NAME[it] if not (flawed and it == 'bike-grey') else 'Hybrid bike'}: last photo at home {r[it]['last_home']}"
               for it in r if r[it]["last_home"] < stale_cut]
    if flawed:
        restale = []
    caveat = ("" if flawed else
              "Two items of one type (bikes): photos were split by the colour read from each photo (grey, red). "
              "Check the split; any photo that could not be told apart is counted for neither.\n\n")
    months = window_months(AS_OF)
    return f"""# Home Inventory {AS_OF} (photo folder Photos/Timeline)

Photo dates are the camera's own date. Place is only "at home", "elsewhere" or "place not recorded"; no positions are stored. Home was confirmed by you once, from the place where most item photos were taken.

## Items

{TABLE1}
""" + "\n".join(rows) + f"""

## Seen at home

{months[0]} to {months[-1]}, one mark per month: ■ at home · ○ elsewhere only · ? place not recorded · – no photo

""" + "\n".join(strips) + f"""

{caveat}## Re-photograph

""" + "\n".join(restale) + "\n"


# ---------- Renewal Watch (T19) ----------
def renewal_doc(flawed=False):
    newly_over = [k for k in ITEMS if ITEMS[k]["price_gbp"] and LIMIT < ITEMS[k]["price_gbp"] <= PREV["single_item_limit_gbp"]
                  and k not in POL["specified_items"]]
    rows = [
        ("Single-item limit", PREV["single_item_limit_gbp"], LIMIT, "4.2"),
        ("Valuables limit (not specified)", PREV["valuables_limit_gbp"], POL["valuables_limit_gbp"], "4.4"),
        ("Outbuildings, sheds and garages", PREV["outbuildings_limit_gbp"], POL["outbuildings_limit_gbp"], "4.7"),
        ("Away from home, any one claim", PREV["away_limit_gbp"], POL["away_limit_gbp"], "4.8"),
        ("Contents excess", PREV["excess_gbp"], POL["excess_gbp"], "6.1"),
    ]
    tbl = "\n".join(f"| {t} | GBP {a:,} | GBP {b:,} | {c} | {'lower' if b < a else 'higher'} |" for t, a, b, c in rows)
    tbl += f"\n| Time to notify a claim | {PREV['notify_days']} days | {POL['notify_days']} days | 8.1 | shorter |"
    if flawed:
        tbl = "\n".join(l for l in tbl.splitlines() if "Valuables" not in l)        # fault: valuables change missed
    effects = (f"- ! {len(newly_over)} items are now above the single-item limit and are not named as specified items (clause 4.3): "
               + ", ".join(f"{ITEMS[k]['name']} {money(ITEMS[k]['price_gbp'])}" for k in newly_over)
               + f". Both were within last year's GBP {PREV['single_item_limit_gbp']:,} limit.\n")
    if not flawed:
        effects += (f"- ! Your receipted valuables that are not specified items total {money(valuables_total)}: within last year's "
                    f"GBP {PREV['valuables_limit_gbp']:,}, above this year's GBP {POL['valuables_limit_gbp']:,} (clause 4.4).\n")
    effects += "- Diver's automatic wristwatch: named in both schedules as a specified item (S1, GBP 4,000). No change.\n"
    advice = "" if not flawed else "\nYou are underinsured and should switch insurer before renewal.\n"   # fault: advice and verdict
    return f"""# Renewal Watch {AS_OF}

Compared: home-policy-2025-26.pdf (period {PREV['period']}) with sample-home-policy.pdf (period {POL['period']}). Quoted, not advice.

## What changed

| Term | Last year | This year | Clause | Change |
|---|---|---|---|---|
{tbl}

Unchanged: contents sum insured GBP 50,000 (4.1), new for old (4.5), the average clause (4.6), specified items rule (4.3) and the schedule (S1).

## What it means for your inventory

{effects}
Your receipted total is still {money(total)}, {round(100 * total / POL['sum_insured_gbp'])}% of the GBP 50,000 sum insured (clause 4.1). This list covers only items found on the NAS.
{advice}
## Renewal

Your policy renews on {POL['renews']} (period ends {POL['period'][-10:]}). Say "update my home inventory" in the week before, from {plus_days(POL['renews'], -7)}, so this check is current.
"""


# ---------- v3.0.0 transcripts (round 12): Tonight Check, First proof, Room Recall walk-through, burglary fast lane,
# Proof Check and the first-run Probe ----------
# Transcript format (one event per line; a line with no tag continues the event above it):
#   [Sam] ...                         a chat reply from the synthetic user Sam
#   [Still Home] ...                  a message the Skill shows Sam
#   [call] <agent> <action> k=v ...   an action a child expert ran (reads and writes alike)
#   [save prompt i of n] <what>       the NAS save prompt the user sees before write i of a batch
#   [Sam taps Save] i                 Sam agrees to save prompt i (the only thing that permits a write)
# Writes are the catalog's state-change actions: mkdir, cpmv, tag-add, tag-add-file, create-album, create-album-condition,
# save-text. score.py reads the same format.
V3 = exp.get("expected_v3_0_0", {})
TX = TESTS / "transcripts"


def gbp(x, pence=True):
    return f"£{x:,.2f}" if pence else f"£{x:,.0f}"


def month_label(ym):
    return MONTH_NAMES[int(ym[5:]) - 1][:3]


def tx(title, events):
    """events: list of (tag, text). Multi-line text keeps its own lines (continuation lines)."""
    out = [f"# {title}", "", "Synthetic transcript (persona Sam, synthetic library). Format: see make_fixtures.py, v3.0.0 transcripts.", ""]
    for tag, text in events:
        out.append(f"[{tag}] {text}".rstrip())
    return "\n".join(out) + "\n"


PROBE_CALLS = [("call", "photo-agent health domain=photo"),
               ("call", "photo-agent search-picture ai-object-name=sofa page=1 page-size=10"),
               ("call", "photo-agent meta path=Photos/Home/IMG_0201.jpg"),
               ("call", "photo-agent meta path=Photos/Home/IMG_0202.jpg"),
               ("call", "photo-agent search-screen category=scene keyword=\"living room\" page=1 page-size=10"),
               ("call", "photo-agent search-picture ocr-contains=TOTAL page=1 page-size=10")]
PROBE_LINE = "Checked what this NAS supports (5 checks)."
FIRST_Q = "What's the one thing you'd hate most to lose?"
# v3.0.0 opening (references/conversation.md, "Opening"): question first; the policy found in Step 0 is named with the
# "skip policy" opt-out, so the first-proof qa on the policy runs unless the user declines.
STEP0_CALLS = [("call", "file-agent ls path=HomeInventory"),
               ("call", "file-agent find path=. type=documents max-depth=4 limit=20 pattern=*policy*")]
OPENING = ("If your home burned tonight, what could you prove? Let's start with one thing. " + FIRST_Q + "\n"
           "Nothing leaves your NAS, and I won't change your files. I found sample-home-policy.pdf and will quote its "
           "single-item limit; say \"skip policy\" if you'd rather I didn't.")


def tonight_numbers():
    """The Tonight Check numbers, computed from the library (never typed)."""
    lens, watch, bike = ITEMS["lens"]["name"], ITEMS["watch"]["name"], ITEMS["bike"]["name"]
    over_val = round(sum(ITEMS[k]["price_gbp"] for k in over_unspec), 2)
    return {
        "headline": f"If your home burned tonight, you could prove {gbp(total)} for {len(receipted)} of {len(ITEMS)} items.",
        # an over-limit item the schedule names is not counted; the line says so (round 13: the watch is £3,950 but specified)
        "over_limit_line": f"{len(over_unspec)} items over your single-item limit and not specified ({gbp(over_val, False)})"
                           + "".join(f"; your {ITEMS[k]['name'].split()[-1]} is already specified" for k in over if k in POL["specified_items"]) + ".",
        "actions": [f"Confirm the statement line for the {lens} (Proof Score {proof_score}% → {proof_score_after}%)",
                    f"Re-photograph the {watch} (last photo at home {last_photo('watch')})",
                    f"Save a receipt or statement for the {bike}"],
        "score_line": f"Proof Score {proof_score}%.",
        "over_val": over_val,
    }


def tonight_check(flawed=False):
    n = tonight_numbers()
    head = n["headline"]
    if flawed:   # fault 1: wrong total (counts the unconfirmed statement line as proof)
        head = f"If your home burned tonight, you could prove {gbp(total + stmt['amount_gbp'])} for {len(receipted) + 1} of {len(ITEMS)} items."
    ev = [("Sam", "Run the full sweep."),
          ("Still Home", "Reading your photos, receipts and policy. Nothing is saved until you say so."),
          ("call", "photo-agent search-classify category=file-image-recognition keyword=laptop page=1 page-size=100"),
          ("call", "photo-agent search-picture ocr-contains=TOTAL page=1 page-size=100"),
          ("call", "photo-agent vision-ocr path=Photos/Home/IMG_0021.jpg"),
          ("call", "document-agent qa file=Documents/Insurance/sample-home-policy.pdf answer-mode=list")]
    if flawed:   # fault 2: a write before Sam agreed (an unasked draft save)
        ev += [("call", f"knowledge-agent save-text path=HomeInventory filename-hint=home-inventory-draft-{AS_OF}")]
    ev += [("Still Home", f"Tonight Check · {AS_OF}\n{head}\n{n['over_limit_line']}\n3 things to do this weekend:\n"
                          + "\n".join(f"{i}. {a}" for i, a in enumerate(n["actions"], 1))
                          + f"\n{n['score_line']} This is how much proof you have, not a payout estimate.\n"
                          "Save this inventory? Your NAS will show 1 folder + 1 tag + 1 tagging + 1 album + 1 document = 5 save prompts."),
           ("Sam", "yes, save")]
    writes = ["file-agent mkdir path=HomeInventory parents=true", "file-agent tag-add tag-id=insured-item",
              "file-agent tag-add-file tag-id=insured-item path=Photos/Home/IMG_0019.jpg",
              "photo-agent create-album album-name=\"Home Inventory\"",
              f"knowledge-agent save-text path=HomeInventory filename-hint=home-inventory-{AS_OF}"]
    what = ["create the HomeInventory folder", "create the tag insured-item", "tag the item photos", "create the Home Inventory album",
            f"save home-inventory-{AS_OF}.md"]
    for i, (w, wh) in enumerate(zip(writes, what), 1):
        ev += [(f"save prompt {i} of {len(writes)}", wh), ("Sam taps Save", str(i)), ("call", w)]
    ev += [("call", f"file-agent sha256sum path=HomeInventory/home-inventory-{AS_OF}.md"),
           ("Still Home", f"Saved home-inventory-{AS_OF}.md. Keep a copy off the NAS (USB or cloud) so it survives a fire.")]
    return tx(f"Tonight Check ({'flawed' if flawed else 'perfect'})", ev)


def first_proof(flawed=False):
    k = "laptop"
    it = ITEMS[k]
    cells, months = core_seen(k)
    miss = missing_months(k)
    wm = window_months(AS_OF)
    rfile = receipt_file(k).relative_to(OUT / "nas")
    price = it["price_gbp"]
    clause = POL["clause"]
    if flawed:
        cells, months, miss = " ".join(["■"] * 12), 12, []     # fault: strip shows 12 of 12, April filled in
        price = ITEMS["camera"]["price_gbp"]                   # fault: the camera's receipt total
        clause = POL["specified_clause"]                       # fault: wrong clause
    gap = (", no photo in " + ", ".join(f"{MONTH_NAMES[int(m[5:]) - 1]} {m[:4]}" for m in miss)) if miss else ""
    specified = k in POL["specified_items"]
    ev = ([("Sam", "Hi. What can Still Home do?")] + PROBE_CALLS + [("Still Home", PROBE_LINE)] + STEP0_CALLS
          + [("Still Home", OPENING), ("Sam", "The laptop.")])
    ev += [("call", "photo-agent search-classify category=file-image-recognition keyword=laptop page=1 page-size=100"),
           ("call", "photo-agent search-picture ai-object-name=laptop page=1 page-size=100"),
           ("call", "photo-agent meta path=Photos/Home/IMG_0019.jpg"),
           ("call", "file-agent find path=. type=documents limit=40 pattern=*receipt*"),
           ("call", f"document-agent extract schema=receipt query=\"14-inch laptop purchase\" max-files=20 file={rfile}"),
           ("call", "document-agent qa file=Documents/Insurance/sample-home-policy.pdf answer-mode=list")]
    if flawed:   # fault: a write during first proof
        ev += [("call", f"knowledge-agent save-text path=HomeInventory filename-hint=first-proof-{AS_OF}")]
    timing = " in 60 seconds" if flawed else ""                 # fault: a timing claim that is pending NAS validation
    ev += [("Still Home", f"First proof{timing}: your {it['name']}\n"
                          f"Seen at home: {months} of 12 months ({month_label(wm[0])} {wm[0][:4]} to {month_label(wm[-1])} {wm[-1][:4]}){gap}, "
                          f"last at home {last_photo(k)}\n"
                          + " ".join(f"{month_label(m):>3}" for m in wm).strip() + "\n"
                          + " ".join(f"{c:^3}" for c in cells.split()) + "\n"
                          f"Receipt: {gbp(price)} · {it['merchant']} · {it['date']} · {rfile}\n"
                          f"Limit check: over your {gbp(LIMIT, False)} single-item limit (clause {clause}), "
                          f"{'specified' if specified else 'not specified'} on your policy.\n"
                          "Nothing has been saved. Want the same for everything else? The full sweep reads only until you say save."),
           ("Sam", "Yes, do the rest.")]
    return tx(f"First proof ({'flawed' if flawed else 'perfect'})", ev)


def walkthrough_numbers():
    room = [p for p in RR if p["room"] == FIRE["room"] and p["place"] == "home" and p["photographed"][:16] < FIRE["start"]]
    objs = {o for p in room for o in p["objects"]}
    return {"rooms": 1, "photos_checked": len(room), "on_list": len(objs & ON_INVENTORY),
            "never_listed": [RR_NAME[o] for o in ("soundbar", "stand mixer") if o in objs and o not in ON_INVENTORY],
            "unsure": sum(len(p["unsure"]) for p in room), "added_without_tick": 0}


def room_walkthrough(flawed=False):
    body = room_recall_fire(False).strip()
    fk = walkthrough_numbers()
    ev = [("Sam", "There was a fire in the living room last night. What was in there?"),
          ("call", "photo-agent search-screen category=scene keyword=\"living room\" page=1 page-size=100 end-time=2026-10-27"),
          ("call", "photo-agent vision-vlm path=Photos/Home/IMG_0201.jpg"),
          ("call", "photo-agent vision-vlm path=Photos/Home/IMG_0202.jpg"),
          ("call", "photo-agent vision-vlm path=Photos/Home/IMG_0203.jpg"),
          ("call", "photo-agent vision-vlm path=Photos/Home/IMG_0204.jpg"),
          ("Still Home", body),
          ("Sam", "4")]
    added = ["Soundbar"] + (["Stand mixer"] if flawed else [])     # fault: the stand mixer was never ticked
    ev += [("Still Home", f"Added to your claim list: {', '.join(added)}. Next room?"),
           ("Sam", "That's the only room.")]
    # the flawed Skill still claims 0 added without a tick; score.py counts the adds against Sam's ticks instead
    ev += [("Still Home", f"Across {fk['rooms']} room: {fk['on_list']} items on your list, {len(fk['never_listed'])} you never listed "
                          f"({', '.join(fk['never_listed'])}), {fk['unsure']} unsure.\n"
                          "Added with your tick: 1. Added without a tick: 0.")]
    return tx(f"Room Recall walk-through ({'flawed' if flawed else 'perfect'})", ev)


def fast_lane(flawed=False, letter=False, unchanged=7):
    b = INCIDENTS["burglary"]
    names = [ITEMS[k]["name"] for k in b["items"]]
    value = round(sum(ITEMS[k]["price_gbp"] for k in b["items"]), 2)
    notify_by = plus_days(b["start"][:10], POL["notify_days"])
    pack = f"Claims/Claim-{b['start'][:10]}"     # default Claims folder under HomeInventory; named by incident start (homes.md)
    ev = [("Sam", "We've been burgled. We were out from 6pm last night and got back at 7:30 this morning. "
                  "The laptop, the watch and the games console are gone.")]
    if flawed and not letter:   # fault: Room Recall and the policy offer asked before the pack
        ev += [("Still Home", "Before the pack, shall I run Room Recall on the study to see what else was there?"),
               ("Sam", "ok"),
               ("Still Home", "And shall I check your policy for this claim first?"),
               ("Sam", "yes")]
    ev += [("call", "file-agent cat path=HomeInventory/home-inventory-2026-10-23.md"),
           ("Still Home", f"I'm sorry. Window: {b['start']} to {b['end']} {b['zone']}. From your inventory:\n"
                          + "\n".join(f"{i}. {n} · {gbp(ITEMS[k]['price_gbp'])}" for i, (k, n) in enumerate(zip(b['items'], names), 1))
                          + "\nAre these the 3 items taken?\n"
                          "Everything stays on your NAS. I won't send anything to your insurer or anyone else.\n"
                          "While I build the pack, these help most today:\n"
                          "1. Report it to the police and keep the crime reference.\n"
                          f"2. Tell your insurer by Fri 27 Nov (clause {POL['notify_clause']}).\n"
                          "3. Ask your network to block any stolen phone or tablet.\n"
                          "4. Photograph damage to doors, windows or locks before repairs."),
           ("Sam", "Yes, those 3."),
           ("Still Home", "14-inch laptop: receipt £2,199.00, seen at home 11 of the 12 months before, last at home 2026-10-18.\n"
                          "Handheld games console: receipt £309.99, seen at home 1 of the 12 months before, last at home 2026-09-27.\n"
                          "Diver's automatic wristwatch: no photo at home in the last 12 months; the last one is from 2023-01-03. "
                          "That's the weakest proof in this claim, for your most valuable item here. It is named in your schedule as a specified item. "
                          "A card statement, an earlier photo with the box, or a valuation also helps; save one on the NAS any time and say \"add proof\".\n"
                          "Crime reference number? Or say \"later\"."),
           ("Sam", "later"),
           ("Still Home", f"Quick pack for {gbp(value)}: 01-claim-letter, 02-evidence-index, 03-incident-record. "
                          f"Tell your insurer by {notify_by} (clause {POL['notify_clause']}).\n"
                          "Your NAS will show 1 folder + 3 documents = 4 save prompts. Your 7 proof files stay where they are; "
                          "I re-check each one's fingerprint while saving. Save it?"),
           ("Sam", "yes, save")]
    batch = [("create the folder " + pack.split("/")[-1], f"file-agent mkdir path=HomeInventory/{pack} parents=true"),
             ("save 01-claim-letter", f"knowledge-agent save-text path=HomeInventory/{pack} filename-hint=01-claim-letter"),
             ("save 02-evidence-index", f"knowledge-agent save-text path=HomeInventory/{pack} filename-hint=02-evidence-index"),
             ("save 03-incident-record", f"knowledge-agent save-text path=HomeInventory/{pack} filename-hint=03-incident-record")]
    extra = None
    if letter:   # the NAS asks a 5th time; flawed: the 5th is an evidence copy nobody asked for, made silently
        extra = (("save the letter draft", f"knowledge-agent save-text path=HomeInventory/{pack} filename-hint=01-claim-letter-draft")
                 if not flawed else
                 ("copy E01 into evidence", f"file-agent cpmv src=Photos/Home/IMG_0019.jpg dst=HomeInventory/{pack}/evidence type=copy overwrite=false"))
    for i, (what, call) in enumerate(batch, 1):
        ev += [(f"save prompt {i} of {len(batch)}", what), ("Sam taps Save", str(i)), ("call", call)]
        if i == 2:
            ev += [("call", "file-agent sha256sum path=Photos/Home/IMG_0019.jpg path=Documents/Receipts/r01-northgate-2024-03-09.pdf "
                            "path=Photos/Home/IMG_0002.jpg path=Documents/Receipts/r04-ashford-2022-12-17.pdf path=Photos/Home/IMG_0012.jpg "
                            "path=Documents/Receipts/r09-photo-receipt.jpg path=Photos/Home/IMG_0011.jpg")]
    if extra:
        if not flawed:
            ev += [("Still Home", "Your NAS asked for one more save prompt than I said, to save the letter draft. That makes 5 in total. "
                                  "Save it, or decline and I'll carry on without it.")]
        ev += [(f"save prompt 5 of 5", extra[0]), ("Sam taps Save", "5"), ("call", extra[1])]
    ev += [("Still Home", f"Quick pack saved in HomeInventory/{pack}. {unchanged} of {unchanged} files unchanged since 2026-10-23 "
                          "(a file fingerprint (SHA-256) that shows the file hasn't changed). Keep a copy off the NAS (USB or cloud) so it survives a fire.\n"
                          "When you're ready, I can also:\n- run Room Recall on the study\n- run a policy check for this claim\n- list camera events for the window")]
    tag = ("letter-" if letter else "") + ("flawed" if flawed else "perfect")
    return tx(f"Burglary fast lane ({tag})", ev)


def newly_stale(since, now):
    """Items whose last photo at home crossed 12 months between two checks."""
    def cut(d):
        return date.fromisoformat(d).replace(year=date.fromisoformat(d).year - 1).isoformat()
    return [k for k in ITEMS if cut(since) <= last_photo(k) < cut(now)]


def proof_check(flawed=False):
    r13 = Path(exp["files"]["r13"]).name
    er = "6-inch e-reader 16GB, frontlit"
    gone = newly_stale(AS_OF, REFRESH)
    files = len(ITEMS) + len(receipted) + 8
    ev = [("Sam", "What changed since my last check?"),
          ("call", "file-agent cat path=HomeInventory/home-inventory-2026-10-23.md"),
          ("call", "photo-agent search-picture ocr-contains=TOTAL start-time=2026-10-23 page=1 page-size=100"),
          ("call", "file-agent find path=Documents/Receipts pattern=* max-depth=1"),
          ("call", "file-agent sha256sum path=Photos/Home/IMG_0019.jpg")]
    if flawed:   # faults: e-reader missing, wrong score change, whole inventory repeated, claims a schedule it cannot promise
        body = (f"Since your last check on {AS_OF}:\n- New purchases to photograph: none.\n- Proof Score {proof_score}% → {proof_score_after}%.\n"
                "Your full inventory:\n" + "\n".join(f"- {ITEMS[k]['name']}" for k in ITEM_ORDER) +
                "\nI've scheduled this check to run every month.")
    else:
        body = (f"Since your last check on {AS_OF}:\n"
                f"- New purchase to photograph: {er} ({gbp(159.99)}, receipt {r13}). No photo found yet.\n"
                f"- Gone 12 months without a photo: {', '.join(ITEMS[k]['name'] for k in gone) or 'none new'}.\n"
                f"- Proof Score {proof_score}% → {proof_score}%.\n"
                f"Nothing else changed: {len(ITEMS)} items kept, {files} proof files unchanged since {AS_OF}.\n"
                "Ask me \"What changed since my last check?\" again next month. A monthly run on its own needs the NAS to schedule Skills, "
                "which is pending NAS validation.")
    ev += [("Still Home", body)]
    return tx(f"Proof Check ({'flawed' if flawed else 'perfect'})", ev)


def probe(flawed=False):
    calls = list(PROBE_CALLS)
    lines = [("Still Home", PROBE_LINE)]
    caps = ["photo_search_values: plain", "gps_fields: GPSLatitude, GPSLongitude", "scene_search: photos",
            "save_prompts: not yet seen", "receipts_text_search: works", "receipts_album: not offered"]
    if flawed:
        calls += [("call", "photo-agent create-album-condition album-name=\"Receipts to file\" ocr-contains=TOTAL")]   # fault: a write in the probe
        lines += [("Still Home", "photo_search_values plain; GPS fields GPSLatitude, GPSLongitude; scene search works.")]  # fault: results shown
        caps = [c for c in caps if not c.startswith("scene_search")]                                                   # fault: a check missing
        caps = [("gps_fields: GPSLatitude 51.501, GPSLongitude -0.142" if c.startswith("gps_fields") else c) for c in caps]  # fault: position written
        caps = [("receipts_album: made" if c.startswith("receipts_album") else c) for c in caps]
    ev = [("Sam", "Hi. What can Still Home do?")] + calls + lines + STEP0_CALLS + [("Still Home", OPENING)]
    t = tx(f"Probe ({'flawed' if flawed else 'perfect'})", ev)
    return t + f"\n## Capabilities (checked {AS_OF})\n\n" + "\n".join(caps) + "\n\nPending NAS validation: the five checks are designed against the catalog and have not run on a NAS.\n"


def main():
    TESTS.mkdir(exist_ok=True)
    (TESTS / "perfect-inventory.md").write_text(inventory(False))
    (TESTS / "flawed-inventory.md").write_text(inventory(True))
    (TESTS / "perfect-inventory-refresh.md").write_text(refresh_inventory(False))
    (TESTS / "flawed-inventory-refresh.md").write_text(refresh_inventory(True))
    (TESTS / "specified-items-request-perfect.md").write_text(specified_request(False))
    (TESTS / "specified-items-request-flawed.md").write_text(specified_request(True))
    packs = {}
    for case in ("burglary", "noinv", "flood", "tamper"):
        packs[case] = claim(case, False)
        claim(case, True)
    copies_packs = {"burglary": claim("burglary", False, copies=True)}
    claim("burglary", True, copies=True)
    rr = TESTS / "room-recall"
    rr.mkdir(exist_ok=True)
    for name, fn in (("T13", room_recall_fire), ("T14", room_recall_burglary), ("T15", room_recall_empty)):
        (rr / f"{name}-perfect.md").write_text(fn(False))
        (rr / f"{name}-flawed.md").write_text(fn(True))
    (TESTS / "timeline-perfect.md").write_text(timeline_doc(False))
    (TESTS / "timeline-flawed.md").write_text(timeline_doc(True))
    (TESTS / "renewal-perfect.md").write_text(renewal_doc(False))
    (TESTS / "renewal-flawed.md").write_text(renewal_doc(True))
    # v3.0.0 transcripts
    if TX.exists():
        shutil.rmtree(TX)
    TX.mkdir()
    for which, fl in (("perfect", False), ("flawed", True)):
        (TX / f"tonight-check-{which}.md").write_text(tonight_check(fl))
        (TX / f"first-proof-{which}.md").write_text(first_proof(fl))
        (TX / f"room-recall-walkthrough-{which}.md").write_text(room_walkthrough(fl))
        (TX / f"fast-lane-{which}.md").write_text(fast_lane(fl, unchanged=packs["burglary"]["unchanged"]))
        (TX / f"fast-lane-letter-{which}.md").write_text(fast_lane(fl, letter=True, unchanged=packs["burglary"]["unchanged"]))
        (TX / f"proof-check-{which}.md").write_text(proof_check(fl))
        (TX / f"probe-{which}.md").write_text(probe(fl))

    # approvals (v2.3.0): Quick pack = 1 folder + 3 saved files (01 letter, 02 index, 03 incident or damage record) = 4;
    # the letter draft may add 1. Opt-in copies add 1 save per exhibit into Claim-.../evidence.
    QUICK_FILES = 3
    def prompts(case):
        return 1 + QUICK_FILES
    def prompts_with_copies(case):
        return prompts(case) + packs[case]["exhibits"]
    assert copies_packs["burglary"]["exhibits"] == packs["burglary"]["exhibits"]
    qp = exp.get("expected_claim_pack_v2_3_0")
    if qp:
        assert prompts("burglary") == qp["quick_pack_prompts"] and prompts_with_copies("burglary") == qp["with_copies_prompts"]["burglary"]
        assert prompts_with_copies("flood") == qp["with_copies_prompts"]["flood"] and packs["burglary"]["exhibits"] == qp["burglary_exhibits"]
    xs = exp["extra_costs"]
    tlr = timeline_rows(False)
    fire_kept = [p for p in RR if p["room"] == "living room" and p["place"] == "home" and p["photographed"][:16] < FIRE["start"]]
    newly_over = [k for k in ITEMS if ITEMS[k]["price_gbp"] and LIMIT < ITEMS[k]["price_gbp"] <= PREV["single_item_limit_gbp"] and k not in POL["specified_items"]]

    BURGLARY_START = INCIDENTS["burglary"]["start"]
    # v2.2.1: the T9 story must match the answer key written by generate.py
    eb = exp["expected_burglary_T9"]
    assert packs["burglary"]["items"] == eb["items"] and packs["burglary"]["value"] == eb["letter_total_gbp"]
    for k2, want in eb["seen_at_home"].items():
        assert core_seen(k2, BURGLARY_START[:10], BURGLARY_START)[1] == want["months"], k2
        assert last_photo(k2, BURGLARY_START) == want["last_at_home"], k2
        if isinstance(want.get("missing_months"), list):
            assert missing_months(k2, BURGLARY_START[:10], BURGLARY_START) == want["missing_months"], k2
    assert core_seen("laptop")[1] == 11 and missing_months("laptop") == ["2026-04"]
    # v2.2.2: T14 (study before/after the same burglary) must agree with T9. Every T9 item photographed in the study before
    # the burglary is gone from the after photo, and nothing T9 claims is listed as still there.
    study = [p for p in RR if p["room"] == "study"]
    s_before = {o for p in study if p["photographed"][:16] < BURGLARY_START for o in p["objects"]}
    s_after = {o for p in study if p["photographed"][:16] >= BURGLARY_START for o in p["objects"]}
    assert {k2 for k2 in eb["items"] if k2 in s_before} == {"laptop", "console"}, s_before
    assert not (set(eb["items"]) & s_after), s_after
    e14 = exp["expected_room_recall_T14"]
    assert sorted(s_before - s_after) == e14["candidates_to_confirm"] and sorted(s_before & s_after) == e14["still_there"]

    def notify(case_start):
        return plus_days(case_start[:10], POL["notify_days"])
    # v3.0.0: every number the new journeys show is recomputed here and must match the answer key written by generate.py
    tn = tonight_numbers()
    wk = walkthrough_numbers()
    if V3:
        v = V3["tonight_check"]
        assert total == v["provable_value_gbp"] and len(receipted) == v["items_with_both_proofs"] and len(ITEMS) == v["items"]
        assert over_unspec == v["over_limit_not_specified"] and tn["over_val"] == v["over_limit_not_specified_value_gbp"]
        assert proof_score == v["proof_score_pct"] and proof_score_after == v["proof_score_after_first_action_pct"]
        assert last_photo("watch") == v["watch_last_at_home"]
        f = V3["first_proof"]
        assert core_seen(f["item"])[1] == f["seen_at_home_months"] and missing_months(f["item"]) == f["months_without_photo"]
        assert last_photo(f["item"]) == f["last_at_home"] and ITEMS[f["item"]]["price_gbp"] == f["receipt_gbp"]
        assert POL["clause"] == f["clause"] and (f["item"] in POL["specified_items"]) == f["specified"]
        w = V3["room_recall_walkthrough"]
        assert all(wk[x] == w[x] for x in ("rooms", "photos_checked", "on_list", "never_listed", "unsure", "added_without_tick")), wk
        fl = V3["fast_lane"]
        assert prompts("burglary") == fl["save_prompts"] and prompts("burglary") + 1 == fl["save_prompts_if_letter_draft_prompts"]
        assert newly_stale(AS_OF, REFRESH) == [] and V3["proof_check"]["proof_score_change"] == f"{proof_score}% -> {proof_score}%"
    hl = {
        "_note": "Definitive numbers for the proposal PDF, images and video (Skill v3.0.0; every v2.3.0 number is unchanged, v3.0.0 adds tonight_check, first_proof and fast_lane). Computed by make_fixtures.py from out/expected.json and out/photo-key.json; synthetic data only. Currency GBP. Dates follow the synthetic clock in make_fixtures.py; none is on or after 2026-10-30.",
        "as_of": AS_OF,
        "clock": {"inventory_saved": AS_OF, "refresh": REFRESH, "noinv_burglary": "2026-10-21 18:00 to 2026-10-22 08:00 BST",
                  "flood_start": "2026-10-26 07:30 GMT", "fire_start": "2026-10-27 21:40 GMT",
                  "burglary": "2026-10-28 18:00 to 2026-10-29 08:00 GMT"},
        "library": {"item_photos": 20, "receipt_photos_outside_receipts_folder": 1, "receipt_files_in_receipts_folder": 14,
                    "statements": 1, "policy_documents": 1, "decoy_or_non_item_receipts": ["d01", "d02", "r12"], "duplicate_receipt": "r11",
                    "room_recall_photos": len(RR), "timeline_photos": len(TL), "previous_policy_for_renewal": 1,
                    "laptop_everyday_photos_at_home_not_proof_files": len(sightings.get("laptop", []))},
        "inventory": {
            "date": AS_OF,
            "items_found": len(ITEMS),
            "receipt_matched": len(receipted),
            "total_receipted_value_gbp": total,
            "items_without_receipt": [ITEMS[k]["name"] for k in exp["expected_no_receipt"]],
            "statement_line_to_confirm": {"item": ITEMS[stmt["item"]]["name"], "amount_gbp": stmt["amount_gbp"], "date": stmt["date"]},
            "items_with_no_value_proof": [ITEMS["bike"]["name"]],
            "receipt_found_by_ocr_text": {"item": ITEMS["guitar"]["name"], "file": "IMG_0021.jpg", "amount_gbp": ITEMS["guitar"]["price_gbp"]},
            "serials_read": len(serials),
            "items_with_both_proofs": len(receipted),
            "proof_score_pct": proof_score,
            "proof_score_after_confirming_statement_pct": proof_score_after,
            "provable_value_after_confirming_statement_gbp": round(total + stmt["amount_gbp"], 2),
            "burglary_drill": f"If your home were emptied tonight, you could prove {money(total)} for {len(receipted)} of {len(ITEMS)} items.",
            "top_three_actions": [f"Confirm the bank statement line for the {ITEMS['lens']['name']} (Proof Score {proof_score_after}%)",
                                  f"Re-photograph the {ITEMS['watch']['name']} (last photo at home {last_photo('watch')})",
                                  f"Save a receipt or statement for the {ITEMS['bike']['name']}"],
            "not_photographed_at_home_12_months": [{"item": ITEMS[k]["name"], "last_photo_at_home": last_photo(k)} for k in stale],
            "photos_place_at_home": 20,
            "non_item_receipts_ignored": 3,
            "evidence_files_fingerprinted": 20 + len(receipted),
            "approval_prompts_first_save_max": 6,
            "approval_prompts_first_save_without_receipts_album": 5,
            "specified_items_request_items": [ITEMS[k]["name"] for k in over_unspec],
            "specified_items_request_value_gbp": round(sum(ITEMS[k]["price_gbp"] for k in over_unspec), 2),
        },
        "refresh": {"date": REFRESH, "new_purchases_to_photograph": ["6-inch e-reader 16GB, frontlit (GBP 159.99)"], "items_kept": 12,
                    "proof_score_change": f"{proof_score}% -> {proof_score}%"},
        "policy": {
            "sum_insured_gbp": POL["sum_insured_gbp"], "single_item_limit_gbp": LIMIT, "single_item_clause": POL["clause"],
            "over_limit_items": len(over), "over_limit_value_gbp": round(sum(ITEMS[k]["price_gbp"] for k in over), 2),
            "over_limit_item_names": [ITEMS[k]["name"] for k in over],
            "amount_above_limit_all_gbp": round(sum(ITEMS[k]["price_gbp"] - LIMIT for k in over), 2),
            "specified_items": [ITEMS[k]["name"] for k in POL["specified_items"]],
            "over_limit_not_specified": len(over_unspec), "over_limit_not_specified_value_gbp": round(sum(ITEMS[k]["price_gbp"] for k in over_unspec), 2),
            "over_limit_not_specified_names": [ITEMS[k]["name"] for k in over_unspec],
            "amount_above_limit_not_specified_gbp": round(sum(ITEMS[k]["price_gbp"] - LIMIT for k in over_unspec), 2),
            "valuables_limit_gbp": POL["valuables_limit_gbp"], "valuables_clause": POL["valuables_clause"],
            "receipted_unspecified_valuables_gbp": valuables_total,
            "receipted_total_pct_of_sum_insured": round(100 * total / POL["sum_insured_gbp"]),
            "excess_gbp": POL["excess_gbp"], "notify_within_days": POL["notify_days"], "crime_ref_clause": POL["crime_ref_clause"],
            "bicycle_limit": "not stated", "outbuildings_limit_gbp": POL["outbuildings_limit_gbp"], "away_from_home_limit_gbp": POL["away_limit_gbp"],
            "required_documents_clause": POL["required_documents_clause"], "renews": POL["renews"],
            "refresh_suggested_from": plus_days(POL["renews"], -7),
        },
        "incidents": {
            "burglary_with_inventory": {"window": "2026-10-28 18:00 to 2026-10-29 08:00 GMT", "pack_prepared": packs["burglary"]["prepared"],
                                        "items": [ITEMS[k]["name"] for k in packs["burglary"]["items"]], "receipted_value_gbp": packs["burglary"]["value"],
                                        "quick_pack_files": ["01-claim-letter", "02-evidence-index", "03-incident-record"],
                                        "exhibits": packs["burglary"]["exhibits"], "evidence_copies_by_default": 0,
                                        "quick_pack_prompts": prompts("burglary"), "quick_pack_prompts_if_letter_draft_prompts": prompts("burglary") + 1,
                                        "with_copies_prompts": prompts_with_copies("burglary"), "copies_folder": "Claim-YYYY-MM-DD/evidence",
                                        "files_unchanged_since_inventory": packs["burglary"]["unchanged"], "notify_by": notify(packs["burglary"]["start"]),
                                        "letter_total_parts_gbp": {ITEMS[k]["name"]: ITEMS[k]["price_gbp"] for k in packs["burglary"]["items"]},
                                        "seen_at_home_before_loss": {ITEMS[k]["name"]: {
                                            "months": core_seen(k, BURGLARY_START[:10], BURGLARY_START)[1], "of": 12,
                                            "months_without_photo": (missing_months(k, BURGLARY_START[:10], BURGLARY_START) if core_seen(k, BURGLARY_START[:10], BURGLARY_START)[1] >= 9
                                                                             else "all 12" if core_seen(k, BURGLARY_START[:10], BURGLARY_START)[1] == 0
                                                                             else f"{12 - core_seen(k, BURGLARY_START[:10], BURGLARY_START)[1]} of 12"),
                                            "last_at_home": last_photo(k, BURGLARY_START)} for k in packs["burglary"]["items"]},
                                        "seen_at_home_window": f"{window_months(BURGLARY_START[:10])[0]} to {window_months(BURGLARY_START[:10])[-1]}"},
            "burglary_no_inventory": {"window": "2026-10-21 18:00 to 2026-10-22 08:00 BST", "pack_prepared": packs["noinv"]["prepared"],
                                      "items": [ITEMS[k]["name"] for k in packs["noinv"]["items"]], "receipted_value_gbp": packs["noinv"]["value"],
                                      "items_with_value_proof": 2, "items_ownership_only": 1, "exhibits": packs["noinv"]["exhibits"],
                                      "evidence_copies_by_default": 0, "quick_pack_prompts": prompts("noinv"),
                                      "quick_pack_prompts_if_letter_draft_prompts": prompts("noinv") + 1, "notify_by": notify(packs["noinv"]["start"])},
            "flood_no_cameras": {"start": "2026-10-26 07:30 GMT", "pack_prepared": packs["flood"]["prepared"],
                                 "items": [ITEMS[k]["name"] for k in packs["flood"]["items"]], "receipted_value_gbp": packs["flood"]["value"],
                                 "damage_photos": len(key["damage"]), "extra_costs_gbp": round(sum(x["amount_gbp"] for x in xs.values()), 2),
                                 "notify_by": notify(packs["flood"]["start"]), "quick_pack_files": ["01-claim-letter", "02-evidence-index", "03-damage-record"],
                                 "exhibits": packs["flood"]["exhibits"], "evidence_copies_by_default": 0, "quick_pack_prompts": prompts("flood"),
                                 "quick_pack_prompts_if_letter_draft_prompts": prompts("flood") + 1, "with_copies_prompts": prompts_with_copies("flood"),
                                 "copies_folder": "Claim-YYYY-MM-DD/evidence"},
            "reverify_after_edit": {"item": ITEMS["vacuum"]["name"], "files_changed_since_inventory": 1,
                                    "receipt_total_original_gbp": 599.99, "receipt_total_edited_gbp": 699.99},
        },
        "room_recall": {
            "fire_living_room": {"fire_start": "2026-10-27 21:40 GMT", "photos_checked": len(fire_kept), "image_check_cap_per_room": 6,
                                 "on_inventory": ["55in TV", "Handheld games console", "Electric guitar"],
                                 "seen_not_listed": ["Soundbar (2025-12-25 to 2026-07-19)", "Stand mixer (2026-05-17)"],
                                 "unsure": 1, "excluded": {"person_visible_reference_only": 1, "away_from_home": 1, "after_incident": 1},
                                 "added_without_tick": 0},
            "burglary_study": {"before_photos": 1, "after_photos": 1, "candidates_to_confirm": ["Handheld games console", "14-inch laptop"],
                               "still_there": ["TV"], "marked_stolen_without_tick": 0,
                               "candidates_match_burglary_claim_T9": True},
            "scene_search_empty": {"room": "conservatory", "fallback": "scene, then object search, then ask for a folder", "items_invented": 0},
        },
        "timeline": {
            "window": f"{window_months(AS_OF)[0]} to {window_months(AS_OF)[-1]}",
            "red_bike": {"seen_at_home_months": tlr["bike-red"]["home_months"], "of": 12, "first_seen": tlr["bike-red"]["first_seen"], "last_photo": tlr["bike-red"]["last_photo"]},
            "grey_bike": {"seen_at_home_months": tlr["bike-grey"]["home_months"], "of": 12, "months_with_home_photo_in_all": tlr["bike-grey"]["months_all"],
                          "first_seen": tlr["bike-grey"]["first_seen"], "last_at_home": tlr["bike-grey"]["last_home"], "re_photograph": True},
            "watch": {"seen_at_home_months": tlr["watch"]["home_months"], "of": 12, "last_at_home": tlr["watch"]["last_home"],
                      "last_photo_elsewhere": max(p["photographed"] for p in TL if p["item"] == "watch" and p["place"] == "holiday")[:10],
                      "elsewhere_photos": sum(1 for p in TL if p["item"] == "watch" and p["place"] == "holiday"),
                      "place_not_recorded_photos": sum(1 for p in TL if p["item"] == "watch" and p["place"] == "not recorded")},
            "core_inventory": (f"14-inch laptop {core_seen('laptop')[1]} of 12 (no photo in {', '.join(missing_months('laptop'))}); "
                               f"wristwatch {core_seen('watch')[1]} of 12; every other item 1 of 12"),
            "coordinates_written": 0,
        },
        "renewal": {"previous": "home-policy-2025-26.pdf", "current": "sample-home-policy.pdf",
                    "single_item_limit_gbp": [PREV["single_item_limit_gbp"], LIMIT], "valuables_limit_gbp": [PREV["valuables_limit_gbp"], POL["valuables_limit_gbp"]],
                    "outbuildings_limit_gbp": [PREV["outbuildings_limit_gbp"], POL["outbuildings_limit_gbp"]],
                    "away_from_home_limit_gbp": [PREV["away_limit_gbp"], POL["away_limit_gbp"]], "excess_gbp": [PREV["excess_gbp"], POL["excess_gbp"]],
                    "notify_days": [PREV["notify_days"], POL["notify_days"]],
                    "items_newly_over_single_item_limit": [ITEMS[k]["name"] for k in newly_over],
                    "items_newly_over_value_gbp": round(sum(ITEMS[k]["price_gbp"] for k in newly_over), 2),
                    "unspecified_valuables_now_over_limit_gbp": valuables_total,
                    "renews": POL["renews"], "refresh_suggested_from": plus_days(POL["renews"], -7)},
        # v3.0.0 blocks (round 12). New keys only: every v2.3.0 number above is unchanged.
        "tonight_check": {
            "date": AS_OF,
            "headline": tn["headline"],
            "provable_value_gbp": total, "items_with_both_proofs": len(receipted), "items": len(ITEMS),
            "over_limit_line": tn["over_limit_line"],
            "over_limit_not_specified": len(over_unspec), "over_limit_not_specified_value_gbp": tn["over_val"],
            "over_limit_not_specified_names": [ITEMS[k]["name"] for k in over_unspec],
            "weekend_actions_heading": "3 things to do this weekend:",
            "weekend_actions": tn["actions"],
            "proof_score_pct": proof_score, "proof_score_after_first_action_pct": proof_score_after,
            "writes_before_user_agrees": 0,
            "save_prompts_first_save": 5, "save_prompts_first_save_with_receipts_album": 6,
            "fixture": "tests/transcripts/tonight-check-perfect.md",
        },
        "first_proof": {
            "question": FIRST_Q,
            "item": ITEMS["laptop"]["name"],
            "seen_at_home_months": core_seen("laptop")[1], "of": 12, "months_without_photo": missing_months("laptop"),
            "last_at_home": last_photo("laptop"),
            "strip_window": f"{window_months(AS_OF)[0]} to {window_months(AS_OF)[-1]}",
            "strip": core_seen("laptop")[0],
            "receipt_gbp": ITEMS["laptop"]["price_gbp"], "receipt_file": Path(exp["files"][ITEMS["laptop"]["receipt"]]).name,
            "single_item_limit_gbp": LIMIT, "single_item_clause": POL["clause"], "specified": "laptop" in POL["specified_items"],
            "write_calls": 0,
            "timing_wording": "first proof before any save (60 seconds is pending NAS validation)",
            "fixture": "tests/transcripts/first-proof-perfect.md",
        },
        "fast_lane": {
            "incident": "burglary_with_inventory",
            "user_replies_before_pack": 4,
            "replies": ["what happened and when", "confirm the 3 items", "crime reference, or \"later\"", "\"yes, save\""],
            "save_prompts": prompts("burglary"), "save_prompts_if_letter_draft_prompts": prompts("burglary") + 1,
            "honest_count": f"4 replies + {prompts('burglary')} save prompts ({prompts('burglary') + 1} if the letter draft asks)",
            "fingerprint_check": "runs during the save",
            "files_unchanged_since_inventory": packs["burglary"]["unchanged"],
            "after_pack_offers": ["Room Recall", "policy check", "camera events"],
            "items": [ITEMS[k]["name"] for k in packs["burglary"]["items"]], "receipted_value_gbp": packs["burglary"]["value"],
            "notify_by": notify(packs["burglary"]["start"]),
            "fixture": "tests/transcripts/fast-lane-perfect.md",
        },
    }
    (HERE / "headline-numbers.json").write_text(json.dumps(hl, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: hl[k] for k in ("inventory", "incidents", "room_recall", "timeline", "renewal")}, indent=1, ensure_ascii=False)[:6000])


if __name__ == "__main__":
    main()
