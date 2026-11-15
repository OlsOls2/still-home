# r14 implementation: proposal PDF v3.1.0 (backlog B1–B5)

Worker: r14-impl-pdf · 2026-11-09 · nothing has run on a NAS · Devpost not touched · live PDFs not overwritten.

## Output
- **New PDF:** `/workspace/work/ugreen/review/round14/build/home-inventory-claim-pack-proposal.pdf`. A4, 2 pages, **sha256 `e5db022329181ea8afc24de34623f035b0e6647f23eea53224d246b9629c7913`**.
  - The build is now deterministic (`rl_config.invariant = 1`): two builds from the same sources give the same hash.
- **Plain-text answers:** `build/answers-v2.txt` (sha256 `9e48c4ce…a19439`).
- **Renders I checked by eye:** `build/p-1.png`, `build/p-2.png` (110 dpi). No overflow, no mid-word wraps, nothing on a 3rd page. All text ≥ 7 pt: meta line 7.3, page footer 7, strip initials and legend 7.2, data tag 7.4, footer box 7.8.
- **Sources edited:** `repo/proposal/answers_v2.py` (sha `77175…d7c8`) and `repo/proposal/mkpdf_v2.py` (sha `eba9d…a6dd`). `wc_v2.py` is unchanged.
  - The generator now writes to `$OUTDIR`, which defaults to `review/round14/build`.
  - It no longer copies to `out/` or `/workspace/work/ugreen/`.
  - It refuses to build when the combined strict count is over 490. I confirmed this: the build was REFUSED at 491.
- **Backup** of the old `repo/proposal`: `review/round14/backup-proposal/`.
- **Untouched live copies:** `out/…pdf`, `repo/proposal/…pdf` and `/workspace/work/ugreen/…pdf`, all still sha `122f6ca2…34b0f9`.
- **To promote:** run `cd repo/proposal && OUTDIR=. python3 mkpdf_v2.py`, then copy to `out/`.

## Word count (B5)
- **489 strict combined (cap 490):** 422 for the ten answers + 67 for page-1 text (subtitle, story label, synthetic-data tag, cards, ribbon). The whitespace count is 468.
- This is stricter than the rule, which is ≤500 words for the ten answers only. The page-1 hero, the strip legend, the You/Skill labels and the table headers are all counted.
- The generator prints `WORD COUNT strict combined 489 (cap 490) …`.
- Before this change it was 489 (435 + 54).

## Page 1 (B1, B3, B4)
| | Before (v3.0.0) | After (v3.1.0) |
|---|---|---|
| Subtitle | "If your home burned tonight, what could you prove?" | "Find your protection gap tonight. Close it this weekend." |
| Label | "Sam's synthetic household" | "SAM'S HOUSEHOLD", plus an amber tag "SYNTHETIC TEST DATA, PENDING NAS RUN" |
| Card 1 | £12,584.92 provable · 10 of 12 items, 12 squares, "Proof Score 83%" (one fact shown three times) | TONIGHT CHECK **£4,598** "in 2 unspecified items over the single-item limit", a bar of valuables against the limit marker, and "Valuables £5,626.99, limit £5,000" |
| Card 2 | ROOM RECALL 2 items never listed | THIS WEEKEND **83% → 92%** "Proof Score after one job", with a bar showing 83% plus the 9 points |
| Card 3 | "4 replies + 4 save prompts, burglary · Letter £6,458.99" | IF IT HAPPENS **Claim pack** "letter, schedule of loss, numbered exhibits" · "Nothing sent" |
| Ribbon | Reads before saving · Originals never moved · Quotes, never advises | ✓ Nothing leaves your NAS with the on-device model · ✓ Reads before saving |
| Strip | No legend; initials 6.6 pt | Legend "■ in your home photos / – none"; 7.2 pt |

Wording on £4,598: I deliberately did **not** write "£4,598 over the limit". £4,598 is the *value* of the 2 items (laptop £2,199 + camera £2,399), not the amount by which they exceed the limit. The card says "£4,598 in 2 unspecified items over the single-item limit". That matches the Skill string "2 items over your single-item limit and not specified (£4,598)".

"10 of 12" now appears once on page 1, in Q4's flow. The £12,584.92 headline is gone from the PDF; it stays in About.

## Per question, before → after (strict words)
- **Q1** (32 → 28)
  - Before: "A Tonight Check shows what your NAS photos and receipts could prove; after a fire, Room Recall lists each room; then it builds the claim pack. Owners and renters, UK and US."
  - After: "It finds proof of what you own in your NAS photos, receipts and statements, flags items over your policy's limits, and builds the claim pack after a loss."
- **Q2** (38): unchanged (Olly's own words).
- **Q3** (36 → 27)
  - Before: "…The claim pack re-checks the proof. Monthly checks report changes."
  - After: "Tonight Check matches valuables to receipts, quotes your limits and lists weekend jobs. Room Recall lists a lost room from everyday photos. Ask any month what changed." No scheduling claim.
- **Q4** (52 → 54)
  - Before: Skill/You flow with "Laptop." → proof → "Yes." → £12,584.92 / 83%.
  - After: "What's the one thing you'd hate most to lose?" / "Laptop." / "Most laptop photos share one place. Is that your home?" / "Yes." / "Seen at home 11 of 12 months. Receipt £2,199.00, over your £1,500 limit, not specified. Check the rest?", with the strip and its legend, then "First proof before any save."
  - It no longer implies a proof after one reply.
  - The home question is a shortened form of conversation.md's Step H template.
- **Q5** (33 → 44)
  - Before: "Inventory apps need typing, and chat AIs can't see your files…"
  - After: "Walkthrough apps need rooms filmed; photo-scan apps need uploads; UGOS search finds pictures. Still Home works day one from years of photos on your NAS: months each item appears in your home photos, which you confirm, plus camera events and your policy's clauses."
  - No competitor is named; I used category wording.
  - SHA-256 and the limit check are not claimed as novel.
  - The policy clauses appear only as part of a combination.
- **Q6** (62 → 55)
  - The table is corrected and updated: photo adds `health`; file is **ug-filesystem** with sha256sum, cpmv and mkdir (capability-map.md lists these under ug-filesystem; get-user-dir was dropped); document has extract, qa and writing.
  - Caption: "33 actions, 7 CLIs; main ones:".
- **Q7** (44 → 34)
  - After: "SKILL.md orchestrates five registered experts. Probe: 4 read-only checks, 1 more at first save. Caps per run: 40 delegations, 150 vision calls. Save prompts announced first; totals re-read; failures reported, never guessed."
  - Dropped: "5 checks on first run" and the model sentence. The model point now sits in the ribbon and the data-flow box.
- **Q8** (36 → 43)
  - Implemented: "SKILL.md v3.1.0, 14 references; checker 0 errors, 0 warnings."
  - Not yet: "renter move-in record, replacement costs; no NAS run."
  - Pending: "Probe, home question, place labels, indexing status, Room Recall vision, totals re-read, evidence copies, claim tag, save check, re-runs, app sending." These are impl-skill.md §11's nine items, plus the Probe and Room Recall vision.
- **Q9** (66 → 58)
  - Intro: "iDX6011 Pro, synthetic library; pass rules:"
  - Core 1, Tonight Check: "≥11 of 12 items get the right proof status, both limit flags, no unapproved write."
  - Core 2, burglary: "4 replies, 11 save prompts (4 if "links only"); 3 items in the letter, 7 files unchanged."
  - Edge, fire, no inventory: "Room Recall finds ≥4 of 5 items, adds none unticked." This matches the T30 expectation of 5 items seen and 1 unsure.
  - None of these is a to-the-penny rule.
- **Q10** (36 → 41)
  - After: "You confirm each photo match. If the NAS burns too, only an off-site copy of the pack survives; the Skill can't back up. Sending the pack, and on-device model speed and context, are unvalidated."
  - Dropped: the SHA-256 caveat, to fund words. It remains in About.
- **Footer box**
  - Adds Google AI image generation to the third-party list: "used through Hark under that service's terms… files carry a 'Made with Google AI' credit; no real person or home".
  - Adds "Photo positions stay inside the photo expert's task" to the data flows.
  - The AI disclosure names the image generator. Hark is still disclosed as the drafting assistant.
  - Adds "nothing has run on a NAS".
  - Declaration date changed from 7 to 9 November 2026. Olly should confirm the date he signs.

## Number check against impl-skill.md
- Every figure in the PDF appears in impl-skill.md or validation.md: £4,598, £5,626.99, £5,000, 83%→92%, £2,199.00, £1,500, 11 of 12, 4 checks + 1 at first save, 40 delegations, 150 vision calls, 4 replies, 11 save prompts, 4 with "links only", 7 files, 3 items, 33 actions, 7 CLIs, v3.1.0, 14 references (counted in references/), and T30's 5 items.
- The only new numbers are the tolerance thresholds: ≥11 of 12 and ≥4 of 5.
- The scorer figures (19/19/384) are not in the PDF, as impl-skill.md §12 asks.

## Proposed Devpost copy (not posted)
- `build/about.md` (sha `7cdf35ac…a6715`).
  - It is the frozen About rewritten to v3.1.0.
  - **"Why I care" is byte-identical**; I checked it with diff.
  - Changes:
    - New positioning lead and Tonight Check lines.
    - The home question before the first proof, with human dates.
    - The burglary pack: 11 save prompts (1 folder + 7 copies + 3 documents; 4 with "links only"); letter with schedule of loss and exhibits E01–E07; up to 8 files copied.
    - "7 of 7 files unchanged since 23 Oct" and "Tell your insurer by Fri 27 Nov (clause 8.1)".
    - The "how to send" path, marked pending.
    - Proof Check is ask-any-month only; the scheduling sentence is removed.
    - The conditional privacy line; the probe line; the run budget.
    - A new "How it differs" section, in fair category wording, with SHA-256 and the limit check described as standard practice.
    - The scorer counts are no longer quoted as validating v3.1.0.
    - The pending list now matches Q8, plus the "NAS burns too" point and the Google image note.
- `build/tagline.txt`: "Find your protection gap tonight, close it this weekend: Still Home proves what you own from the photos and receipts already on your NAS, and builds the claim pack if the worst happens."
- `build/captions.txt`
  - New thumbnail line, and a new gallery-3 caption: "Burglary: 4 replies to a send-ready Quick pack for £6,458.99: a letter with a schedule of loss and numbered exhibits, the evidence files copied beside it, all 7 unchanged since the inventory. Nothing is sent for you."
  - The other captions are unchanged, and gallery-4 keeps the ISO dates shown in its image.

## Open points for other workers
1. **gallery-3 image** still says "4 replies and 4 save prompts". It must be redrawn before the new caption goes live. gallery-1 should also get the £4,598 gap line if it is meant to echo the new hero.
2. **validation.md** still has exact-string pass criteria. Q9's tolerance rules (≥11 of 12, ≥4 of 5) are PDF-level pass rules. Add matching tolerance lines to validation.md and the test plan so the two agree.
3. Room Recall has left the page-1 hero. It stays in the title, Q3, Q5 (implicitly), Q9 and About. That follows the B1 brief; flagging it in case the creative panel wants it back on page 1.
4. Q5 does not name Bevel, ProofList or Preloss. I judged the category wording fairer and safer than naming them in 490 words.
5. "Nothing leaves your NAS with the on-device model" is conditional, which is consistent with A6 and the data-flow box.
6. While I worked, another worker changed files under `repo/round2/synthetic-library/out/`. I did not touch them.
