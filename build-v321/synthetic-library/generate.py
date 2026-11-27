"""Generate the synthetic receipt library, statement, sample policy and answer key for testing.

No real personal data, no real brands (merchants and products are invented or generic; names found to belong to real
companies or trademarks, such as the former r07/r12 and r13 merchants and the r13 product, were replaced in v2.2.0).
Run (needs reportlab, pillow):  python3 generate.py   then   python3 make_photos.py

Output mirrors the NAS layout under ./out/:
  out/nas/Documents/Receipts/      receipts that live in the receipts folder on test day (not r06, not r13)
  out/nas/Documents/Statements/    s01 bank statement (value proof for the lens)
  out/nas/Documents/Insurance/     sample-home-policy.pdf (with schedule of specified items)
  out/nas/Photos/Home/IMG_0021.jpg r06 guitar receipt, photographed, meaningless file name (OCR search test)
  out/upload-after-T7/             r13 e-reader receipt (refresh test)
  out/upload-for-T11/              flood extra-cost receipts x01, x02 (damage photos come from make_photos.py)
  out/upload-for-T12/              edited copy of r03 (total changed) to replace the original (re-verify test)
  out/upload-for-T19/              last year's policy (Renewal Watch test); this year's is Documents/Insurance/sample-home-policy.pdf
  out/expected.json                answer key (never copy to the NAS)
PDFs are written with invariant=1 so SHA-256 values are reproducible.
"""
import json, os, random
import clock as C   # round 14: --as-of test-day clock (identity without it)
from reportlab.lib.pagesizes import A5, A4
from reportlab.pdfgen import canvas
from PIL import Image, ImageDraw, ImageFont, ImageFilter

random.seed(7)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
NAS = os.path.join(OUT, 'nas')
REC = os.path.join(NAS, 'Documents', 'Receipts')
STM = os.path.join(NAS, 'Documents', 'Statements')
POL = os.path.join(NAS, 'Documents', 'Insurance')
PHO = os.path.join(NAS, 'Photos', 'Home')
UP7 = os.path.join(OUT, 'upload-after-T7')
UP11 = os.path.join(OUT, 'upload-for-T11', 'Documents', 'Receipts')
UP12 = os.path.join(OUT, 'upload-for-T12', 'Documents', 'Receipts')
UP19 = os.path.join(OUT, 'upload-for-T19', 'Documents', 'Insurance')
for d in (REC, STM, POL, PHO, UP7, UP11, UP12, UP19):
    os.makedirs(d, exist_ok=True)
FONT = next((p for p in [
    '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',
    os.path.join(HERE, '..', '..', 'fonts', 'IBMPlexMono-Regular.ttf'),
    'C:/Windows/Fonts/consola.ttf',
] if os.path.exists(p)), None)

# id, merchant, date, line, price, order, format, item_key
RECEIPTS = [
 ("r01","Northgate Electronics",C.hist("2024-03-09"),"Aurelle Pro 14-inch laptop 16GB Space Grey",2199.00,"W8812-4471","pdf","laptop"),
 ("r02","Lensbury Camera Centre",C.hist("2023-11-24"),"Kestrel K4 full-frame mirrorless body",2399.00,"LB-559012","pdf","camera"),
 ("r03","Homestead Direct",C.hist("2025-02-14"),"Vortix S15 cordless stick vacuum",599.99,"HD-0091-772","photo","vacuum"),
 ("r04","Ashford & Reed Jewellers",C.hist("2022-12-17"),"Tidewater Diver 300 automatic watch 42mm",3950.00,"AR-22-80331","pdf","watch"),
 ("r05","Brightwell Department Store",C.hist("2024-08-30"),"Aurelle Slate Air 11-inch tablet 128GB Blue",599.00,"BW-7731905","photo_crumpled","tablet"),
 ("r06","Riffside Music",C.hist("2023-05-06"),"Halden S-Series electric guitar Polar White",749.00,"RM-118842","photo","guitar"),
 ("r07","TV and Audio Outlet",C.hist("2024-11-29"),"Lumora 55in QLED TV QL55X8",899.00,"TA-44019873","pdf","tv"),
 ("r08","Marlowe Finch",C.hist("2025-06-02"),"Quietline Ultra noise-cancelling headphones",449.95,"MF-610227","photo_crumpled","headphones"),
 ("r09","PlayHub Store",C.hist("2023-12-10"),"Pivot OLED handheld games console White",309.99,"PH-3001442","photo","console"),
 ("r10","Strider Sports",C.hist("2025-03-21"),"Pacer 265 GPS running watch Black",429.99,"SS-9917725","screenshot","runwatch"),
 ("r11","Northgate",C.hist("2024-03-09"),"Order confirmation: Aurelle Pro 14-inch laptop 16GB Space Grey",2199.00,"W8812-4471","pdf","laptop_duplicate"),
 ("r12","TV and Audio Outlet",C.hist("2024-11-29"),"Care & Repair 3yr plan for QL55X8",129.00,"TA-44019873","pdf","tv_warranty_not_item"),
 ("r13","Online Bookshop Direct",C.hist("2026-09-20"),"6-inch e-reader 16GB, frontlit",159.99,"OB-5517302","pdf","ereader_not_photographed"),
 ("d01","Greenacre Superstore",C.hist("2026-10-02"),"Weekly groceries (14 items)",86.42,"GA-883120","pdf","decoy"),
 ("d02","Wellbeing Chemist",C.hist("2026-09-11"),"Toiletries and pharmacy",23.80,"WC-55190","photo","decoy"),
]
# Flood emergency costs (T11 only): services, which must be ignored in Inventory mode but kept as extra costs in a damage claim
EXTRA_COSTS = [
 ("x01","Dryfast Hire",C.ev("x01"),"Dehumidifier and air mover hire, 7 days",85.00,"DF-20931","pdf","extra_drying"),
 ("x02","Riverside Guest House",C.ev("x02"),"Two nights accommodation, family room",180.00,"RGH-4471","pdf","extra_accommodation"),
]


def receipt_path(rid, m, d, kind):
    if rid == "r06":
        return os.path.join(PHO, "IMG_0021.jpg")          # photographed receipt, meaningless name, outside the receipts folder
    if rid == "r13":
        return os.path.join(UP7, f"{rid}-{m.split()[0].lower()}-{d}.pdf")
    if rid.startswith("x"):
        return os.path.join(UP11, f"{rid}-{m.split()[0].lower()}-{d}.pdf")
    if kind == "pdf":
        return os.path.join(REC, f"{rid}-{m.split()[0].lower()}-{d}.pdf")
    if kind == "screenshot":
        return os.path.join(REC, f"{rid}-screenshot-order-{d}.png")
    return os.path.join(REC, f"{rid}-{'crumpled' if kind == 'photo_crumpled' else 'photo'}-receipt.jpg")


def pdf_receipt(r, path):
    rid, m, d, line, price, order, fmt, key = r
    c = canvas.Canvas(path, pagesize=A5, invariant=1)
    w, h = A5; y = h - 50
    c.setFont("Helvetica-Bold", 16); c.drawString(40, y, m); y -= 24
    c.setFont("Helvetica", 10)
    for t in [f"Date: {d}", f"Order / receipt no: {order}", "VAT reg: GB000000000 (synthetic)", ""]:
        c.drawString(40, y, t); y -= 16
    c.setFont("Helvetica-Bold", 10); c.drawString(40, y, "Item"); c.drawRightString(w - 40, y, "Price"); y -= 16
    c.setFont("Helvetica", 10); c.drawString(40, y, line[:60]); c.drawRightString(w - 40, y, f"GBP {price:,.2f}"); y -= 24
    c.setFont("Helvetica-Bold", 11); c.drawString(40, y, "Total"); c.drawRightString(w - 40, y, f"GBP {price:,.2f}"); y -= 30
    c.setFont("Helvetica-Oblique", 8); c.drawString(40, y, "SYNTHETIC TEST RECEIPT - UGREEN Hackathon validation data")
    c.save()


def img_receipt(r, path, crumpled=False, screenshot=False, exif_date=None, price_override=None):
    rid, m, d, line, price, order, fmt, key = r
    if price_override is not None:
        price = price_override
    W, H = (900, 1600) if screenshot else (700, 1100)
    im = Image.new('RGB', (W, H), (250, 250, 247)); dr = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, 26 if not screenshot else 32); fb = ImageFont.truetype(FONT, 34)
    y = 60
    dr.text((40, y), m if not screenshot else "Order confirmed", font=fb, fill=(20, 20, 20)); y += 70
    for t in ([f"{m}"] if screenshot else []) + [f"Date {d}", f"No. {order}", "-" * 36, line[:34], line[34:68], f"GBP {price:,.2f}", "-" * 36, f"TOTAL  GBP {price:,.2f}", "", "SYNTHETIC TEST RECEIPT"]:
        dr.text((40, y), t, font=f, fill=(30, 30, 30)); y += 48
    if screenshot:
        dr.rectangle([0, 0, W, 40], fill=(0, 0, 0)); dr.text((20, 6), "09:41", font=f, fill=(255, 255, 255))
        im.save(path); return
    if crumpled:
        for _ in range(14):
            [random.randint(0, W) for _ in range(2)] + [random.randint(0, H), random.randint(0, H)]
            dr.line([random.randint(0, W), random.randint(0, H), random.randint(0, W), random.randint(0, H)], fill=(200, 200, 195), width=3)
        im = im.rotate(random.choice([-9, 7, 11]), expand=True, fillcolor=(90, 80, 70)).filter(ImageFilter.GaussianBlur(1.2))
    else:
        im = im.rotate(random.choice([-3, 2, 4]), expand=True, fillcolor=(120, 110, 100))
    bg = Image.new('RGB', (im.width + 120, im.height + 120), (95, 85, 75)); bg.paste(im, (60, 60))
    if exif_date:
        exif = Image.Exif(); exif[0x0132] = exif_date; exif[0x010F] = "SyntheticPhone"
        ifd = exif.get_ifd(0x8769); ifd[0x9003] = exif_date; ifd[0x9004] = exif_date
        bg.save(path, "JPEG", quality=80, exif=exif)
    else:
        bg.save(path, quality=80)


def _rel(p):
    return os.path.relpath(p, OUT).replace("\\", "/")


files = {}
for r in RECEIPTS:
    rid, m, d, line, price, order, fmt, key = r
    p = receipt_path(rid, m, d, fmt)
    if fmt == "pdf":
        pdf_receipt(r, p)
    elif fmt == "photo":
        img_receipt(r, p, exif_date=(f"{d.replace('-', ':')} 12:14:00" if rid == "r06" else None))
    elif fmt == "photo_crumpled":
        img_receipt(r, p, crumpled=True)
    elif fmt == "screenshot":
        img_receipt(r, p, screenshot=True)
    files[rid] = _rel(p)
for r in EXTRA_COSTS:
    p = receipt_path(r[0], r[1], r[2], r[6]); pdf_receipt(r, p); files[r[0]] = _rel(p)

# Re-verify test: an edited copy of r03 with the total changed. random state is re-seeded so the
# rotation matches the original; only the price differs.
random.seed(1234)
r03 = next(r for r in RECEIPTS if r[0] == "r03")
img_receipt(r03, os.path.join(UP12, "r03-photo-receipt.jpg"), price_override=699.99)
files["r03_edited"] = _rel(os.path.join(UP12, "r03-photo-receipt.jpg"))

# Bank statement (value proof candidate for the lens, plus decoy lines)
STATEMENT_LINES = [
    (C.hist("2024-01-02"), "GREENACRE SUPERSTORE", 54.20),
    (C.hist("2024-01-05"), "STANDING ORDER HOUSING", 950.00),
    (C.hist("2024-01-13"), "LENSBURY CAMERA CTR", 449.00),
    (C.hist("2024-01-20"), "RIVERSIDE CAFE", 12.40),
    (C.hist("2024-01-28"), "STRIDER SPORTS", 35.00),
]
sp = os.path.join(STM, f"s01-statement-{C.hist('2024-01')}.pdf")
c = canvas.Canvas(sp, pagesize=A4, invariant=1); w, h = A4; y = h - 60
c.setFont("Helvetica-Bold", 15); c.drawString(50, y, "Example Bank - Current account statement (SYNTHETIC)"); y -= 22
c.setFont("Helvetica", 10)
for t in [f"Statement period: {C.hist('2024-01-01')} to {C.hist('2024-01-31')}", "Account: 00-00-00 00000000 (synthetic)", ""]:
    c.drawString(50, y, t); y -= 16
c.setFont("Helvetica-Bold", 10); c.drawString(50, y, "Date"); c.drawString(140, y, "Payee / description"); c.drawRightString(w - 50, y, "Paid out GBP"); y -= 16
c.setFont("Helvetica", 10)
for d, payee, amt in STATEMENT_LINES:
    c.drawString(50, y, d); c.drawString(140, y, f"CARD PAYMENT {payee}" if "ORDER" not in payee else payee); c.drawRightString(w - 50, y, f"{amt:,.2f}"); y -= 16
y -= 14; c.setFont("Helvetica-Oblique", 8); c.drawString(50, y, "SYNTHETIC TEST STATEMENT - UGREEN Hackathon validation data")
c.save()
files["s01"] = _rel(sp)

# Sample policies with schedules. POLICY is this year's (2026-27, on the NAS from the start);
# POLICY_PREV is last year's (2025-26, uploaded for the Renewal Watch test T19).
def policy_lines(year, sum_ins, single, valuables, outbuild, away, excess, notify_days):
    return [
     ("Helvetica-Bold", 15, "Example Home Insurance - Contents Policy Wording (SYNTHETIC)"),
     ("Helvetica", 10, f"Period of insurance: {year}"),
     ("Helvetica-Bold", 11, "Section 4 - Contents cover"),
     ("Helvetica", 10, f"4.1 We cover your contents up to a total sum insured of GBP {sum_ins:,}."),
     ("Helvetica", 10, f"4.2 The most we will pay for any single article, pair or set is GBP {single:,} unless it is a specified item."),
     ("Helvetica", 10, f"4.3 Specified items are articles worth more than GBP {single:,} that are named in your schedule."),
     ("Helvetica", 10, f"4.4 The most we will pay in total for valuables that are not specified items is GBP {valuables:,}."),
     ("Helvetica", 10, "     Valuables means jewellery, watches, cameras and camera equipment, computers and tablets."),
     ("Helvetica", 10, "4.5 We replace or pay for lost or damaged contents on a new for old basis, except clothing and linen."),
     ("Helvetica", 10, "4.6 If your sum insured is less than the cost of replacing all your contents as new, we may reduce"),
     ("Helvetica", 10, "     any claim payment in proportion to the shortfall (average)."),
     ("Helvetica", 10, f"4.7 The most we will pay for contents in outbuildings, sheds and garages is GBP {outbuild:,} in total."),
     ("Helvetica", 10, f"4.8 Contents temporarily away from the home are covered up to GBP {away:,} for any one claim."),
     ("Helvetica", 10, "4.9 We do not cover equipment used mainly for business or professional purposes."),
     ("Helvetica-Bold", 11, "Section 6 - Excess"),
     ("Helvetica", 10, f"6.1 You must pay the first GBP {excess:,} of every contents claim."),
     ("Helvetica-Bold", 11, "Section 8 - Making a claim"),
     ("Helvetica", 10, f"8.1 You must tell us about any claim as soon as possible and in any event within {notify_days} days of the incident."),
     ("Helvetica", 10, "8.2 You must provide proof of ownership and value, such as receipts, photographs or valuations."),
     ("Helvetica", 10, "8.3 Theft must be reported to the police and a crime reference number provided."),
     ("Helvetica", 10, "8.4 To support a claim, send us: a list of the items lost or damaged; proof of ownership and value"),
     ("Helvetica", 10, "     for each item; photographs of any damage; receipts for any emergency repairs; and, for theft,"),
     ("Helvetica", 10, "     the crime reference number."),
     ("Helvetica", 10, ""),
     ("Helvetica-Bold", 11, "Schedule - Specified items"),
     ("Helvetica", 10, "S1 Diver automatic wristwatch 42mm - sum insured GBP 4,000"),
    ]


def write_policy(lines, path):
    c = canvas.Canvas(path, pagesize=A4, invariant=1); w, h = A4; y = h - 60
    for fnt, sz, t in lines:
        c.setFont(fnt, sz); c.drawString(50, y, t); y -= 22
    c.save()


POLICY = policy_lines(f"{C.hist('2026-02-01')} to {C.hist('2027-01-31')}", 50000, 1500, 5000, 1000, 2000, 100, 30)
POLICY_PREV = policy_lines(f"{C.hist('2025-02-01')} to {C.hist('2026-01-31')}", 50000, 2500, 7500, 1500, 2500, 50, 60)
write_policy(POLICY, os.path.join(POL, "sample-home-policy.pdf"))
write_policy(POLICY_PREV, os.path.join(UP19, "home-policy-2025-26.pdf"))
files["policy"] = _rel(os.path.join(POL, "sample-home-policy.pdf"))
files["policy_prev"] = _rel(os.path.join(UP19, "home-policy-2025-26.pdf"))

ITEMS = {"laptop": "14-inch laptop", "camera": "Full-frame mirrorless camera", "lens": "50mm f/1.8 prime lens", "bike": "Hybrid bike",
         "vacuum": "Cordless stick vacuum", "watch": "Diver's automatic wristwatch", "tablet": "11-inch tablet", "guitar": "Electric guitar",
         "tv": "55in TV", "headphones": "Noise-cancelling headphones", "console": "Handheld games console", "runwatch": "GPS running watch"}
expected = {
    "items": {},
    "files": files,
    "policy": {"sum_insured_gbp": 50000, "sum_insured_clause": "4.1", "single_item_limit_gbp": 1500, "clause": "4.2",
               "specified_clause": "4.3", "specified_items": ["watch"], "valuables_limit_gbp": 5000, "valuables_clause": "4.4",
               "valuables_categories": ["laptop", "camera", "lens", "watch", "tablet", "runwatch"], "basis_clause": "4.5",
               "average_clause": "4.6", "excess_gbp": 100, "excess_clause": "6.1", "notify_days": 30, "notify_clause": "8.1",
               "crime_ref_clause": "8.3", "bicycle_limit": "not stated", "outbuildings_limit_gbp": 1000, "outbuildings_clause": "4.7",
               "away_limit_gbp": 2000, "away_clause": "4.8", "business_clause": "4.9", "required_documents_clause": "8.4",
               "period": f"{C.hist('2026-02-01')} to {C.hist('2027-01-31')}", "renews": C.hist("2027-02-01")},
    "policy_prev": {"single_item_limit_gbp": 2500, "valuables_limit_gbp": 7500, "outbuildings_limit_gbp": 1500, "away_limit_gbp": 2500,
                    "excess_gbp": 50, "notify_days": 60, "sum_insured_gbp": 50000, "period": f"{C.hist('2025-02-01')} to {C.hist('2026-01-31')}"},
    "expected_policy_flags": ["laptop", "camera", "watch"],
    "expected_over_limit_not_specified": ["laptop", "camera"],
    "expected_no_receipt": ["lens", "bike"],
    "expected_statement_candidate": {"item": "lens", "file": "s01", "date": C.hist("2024-01-13"), "payee": "LENSBURY CAMERA CTR", "amount_gbp": 449.00},
    "expected_new_purchase_to_photograph": ["ereader_not_photographed"],
    "expected_ocr_found_receipt": {"item": "guitar", "receipt": "r06", "file": "IMG_0021.jpg"},
    "must_not_match": ["d01", "d02", "r12", "x01", "x02"],
    "duplicate_pairs": [["r01", "r11"]],
    "extra_costs": {r[0]: {"merchant": r[1], "date": r[2], "what": r[3], "amount_gbp": r[4]} for r in EXTRA_COSTS},
    "tamper": {"item": "vacuum", "receipt": "r03", "original_total": 599.99, "edited_total": 699.99},
    # v2.2.1: the T9 burglary story. Seen-at-home months come from make_photos.py (evidence photos plus the laptop's
    # everyday photos IMG_0022-IMG_0031); make_fixtures.py asserts these against photo-key.json.
    "expected_burglary_T9": {
        "items": ["laptop", "watch", "console"],
        "letter_total_gbp": 6458.99,
        "letter_total_parts_gbp": {"laptop": 2199.00, "watch": 3950.00, "console": 309.99},
        "seen_at_home_window": f"{C.hist('2025-11')} to {C.hist('2026-10')}",
        "seen_at_home": {"laptop": {"months": 11, "of": 12, "missing_months": [C.hist("2026-04")], "last_at_home": C.hist("2026-10-18")},
                         "watch": {"months": 0, "of": 12, "missing_months": "all", "last_at_home": C.hist("2023-01-03")},
                         "console": {"months": 1, "of": 12, "last_at_home": C.hist("2026-09-27")}},
    },
    # v2.2.2: T14 Room Recall in the study, before (IMG_0207) and after (IMG_0208) the same burglary. It must agree with T9:
    # the laptop and console were in the study and are gone; the TV is still there. make_fixtures.py asserts this.
    "expected_room_recall_T14": {
        "candidates_to_confirm": ["console", "laptop"],
        "still_there": ["tv"],
        "candidates_in_burglary_claim_T9": True,
        "marked_stolen_without_tick": 0,
    },
    # v2.3.0 default Quick pack. Written here since v3.0.0 (round 12); before that it was added to expected.json by hand
    # and re-running generate.py dropped it. make_fixtures.py asserts the prompt and exhibit counts against it.
    "expected_claim_pack_v2_3_0": {
        "_note": "Skill v2.3.0 default 'Quick pack': no evidence copies; exhibits point at original NAS paths. Written by generate.py; make_fixtures.py asserts against it.",
        "quick_pack_files": {"theft": ["01-claim-letter", "02-evidence-index", "03-incident-record"],
                             "damage": ["01-claim-letter", "02-evidence-index", "03-damage-record"]},
        "evidence_copies_by_default": 0,
        "evidence_index_columns": ["Exhibit", "Item", "What it shows", "Original path", "SHA-256", "Unchanged since inventory",
                                   "Seen at home (12 months before the loss)"],
        "burglary_exhibits": 7,
        "quick_pack_prompts": 4,
        "quick_pack_prompts_if_letter_draft_prompts": 5,
        "with_copies_prompts": {"burglary": 11, "flood": 13},
        "copies_folder": "Claim-YYYY-MM-DD/evidence",
    },
    # Skill v3.1.0 (round 14, A12): send-ready Quick pack. At most 8 exhibits are copied by default (one cpmv save prompt each);
    # more than 8 get one claim tag (up to 2 prompts); "links only" copies nothing. make_fixtures.py asserts against it.
    "expected_claim_pack_v3_1_0": {"copy_limit": 8, "burglary_exhibits": 7, "burglary_prompts": 11, "burglary_prompts_if_letter_draft": 12,
                                   "links_only_prompts": 4, "noinv_prompts": 11, "flood_exhibits": 9, "flood_prompts_up_to": 6},
    # v3.0.0 (round 12 spec): the numbers the new journeys must show, typed once here like T9 above. make_fixtures.py
    # recomputes each one from the library and photo-key.json and asserts it matches before writing any fixture.
    "expected_v3_0_0": {
        "tonight_check": {"provable_value_gbp": 12584.92, "items_with_both_proofs": 10, "items": 12,
                          "over_limit_not_specified": ["laptop", "camera"], "over_limit_not_specified_value_gbp": 4598.00,
                          "weekend_actions": ["confirm statement line: lens", "re-photograph: watch", "save receipt or statement: bike"],
                          "proof_score_pct": 83, "proof_score_after_first_action_pct": 92, "watch_last_at_home": C.hist("2023-01-03")},
        "first_proof": {"question": "What's the one thing you'd hate most to lose?", "item": "laptop", "seen_at_home_months": 11, "of": 12,
                        "months_without_photo": [C.hist("2026-04")], "last_at_home": C.hist("2026-10-18"), "receipt": "r01", "receipt_gbp": 2199.00,
                        "single_item_limit_gbp": 1500, "clause": "4.2", "specified": False, "write_calls": 0},
        "room_recall_walkthrough": {"rooms": 1, "on_list": 3, "never_listed": ["Soundbar", "Stand mixer"], "unsure": 1,
                                    "photos_checked": 4, "added_without_tick": 0},
        "fast_lane": {"user_replies_before_pack": 4, "save_prompts": 11, "save_prompts_if_letter_draft_prompts": 12, "save_prompts_links_only": 4,
                      "after_pack_offers": ["Room Recall", "policy check", "camera events"]},
        "proof_check": {"since": C.ev("inventory"), "date": C.ev("refresh"), "new_purchases_to_photograph": ["ereader_not_photographed"],
                        "proof_score_change": "83% -> 83%"},
        "probe": {"checks": ["photo-search value format", "meta GPS field names", "scene search returns",
                             "document-write approval granularity", "create-album ocr-contains"],
                  "max_calls": 8, "write_calls": 0, "user_lines": ["Checked what this NAS supports: 4 checks now, 1 more at your first save."]},
    },
}
for k, v in ITEMS.items():
    rec = next((r for r in RECEIPTS if r[7] == k), None)
    expected["items"][k] = {"name": v, "receipt": rec[0] if rec else None, "price_gbp": rec[4] if rec else None,
                            "date": rec[2] if rec else None, "merchant": rec[1] if rec else None}
_b = expected["expected_burglary_T9"]
assert all(expected["items"][k]["price_gbp"] == _b["letter_total_parts_gbp"][k] for k in _b["items"])
assert round(sum(_b["letter_total_parts_gbp"].values()), 2) == _b["letter_total_gbp"]
assert set(expected["expected_room_recall_T14"]["candidates_to_confirm"]) <= set(_b["items"])
_v3 = expected["expected_v3_0_0"]
assert round(sum(v["price_gbp"] for v in expected["items"].values() if v["price_gbp"]), 2) == _v3["tonight_check"]["provable_value_gbp"]
assert sum(1 for v in expected["items"].values() if v["receipt"]) == _v3["tonight_check"]["items_with_both_proofs"]
assert round(sum(expected["items"][k]["price_gbp"] for k in _v3["tonight_check"]["over_limit_not_specified"]), 2) == _v3["tonight_check"]["over_limit_not_specified_value_gbp"]
assert expected["items"][_v3["first_proof"]["item"]]["price_gbp"] == _v3["first_proof"]["receipt_gbp"]
assert expected["items"][_v3["first_proof"]["item"]]["receipt"] == _v3["first_proof"]["receipt"]
assert expected["policy"]["clause"] == _v3["first_proof"]["clause"] and expected["policy"]["single_item_limit_gbp"] == _v3["first_proof"]["single_item_limit_gbp"]
json.dump(expected, open(os.path.join(OUT, "expected.json"), "w"), indent=2)
# round 14 (A13): every receipt and extra-cost receipt with its printed facts, so the scorer transcripts can show realistic
# extract results (decoys included). Answer-key class: never copy to the NAS.
json.dump({"receipts": [{"id": r[0], "merchant": r[1], "date": r[2], "line": r[3], "total_gbp": r[4], "order": r[5], "format": r[6],
                         "key": r[7], "file": files.get(r[0])} for r in RECEIPTS + EXTRA_COSTS]},
          open(os.path.join(OUT, "receipt-key.json"), "w"), indent=2)
print("Generated receipts, statement, policy and expected.json in", OUT)
