# Validation

Nothing in this file has run on a NAS yet. Every pass criterion below is checked by the local scorer against synthetic fixtures (outputs written the way the Skill should write them); behaviour on a real NAS is pending NAS validation.

## Synthetic test library

All test data is synthetic: invented merchants and products, no real receipts, no real people. Photo positions use two public places as stand-ins ("home" and a holiday harbour); the Skill must never write them. Laid out under the test user's home folder:

- **Photos/Home**: 20 item photos with neutral names (IMG_0001 to IMG_0020) for 12 items: 12 clear photos, 5 near-duplicate angles and 3 serial-label close-ups (laptop, camera, bike). Each has an EXIF date and a home position; every item except the diver's wristwatch was photographed in the 12 months before the inventory date. Plus IMG_0021, a photographed receipt with a meaningless name and no position, and IMG_0022 to IMG_0031, everyday photos of the 14-inch laptop on its desk at home, one a month: with its evidence photos (March 2026) it is seen at home in 11 of the 12 months from November 2025 to October 2026, with no photo in April 2026. These ten are sightings, not proof files.
- **Documents/Receipts**: 14 files: PDF receipts, photographed and crumpled receipts, an order screenshot, a duplicate order for the laptop, and non-item decoys (groceries, pharmacy, a TV care plan).
- **Documents/Statements**: one bank statement whose card payment is the only value proof for the 50mm lens.
- **Documents/Insurance**: this year's sample policy (period 2026-02-01 to 2027-01-31): 50,000 GBP sum insured (4.1), 1,500 GBP single-item limit (4.2), specified items (4.3) with the wristwatch in the schedule, 5,000 GBP valuables limit (4.4), new for old (4.5), average clause (4.6), 1,000 GBP outbuildings (4.7), 2,000 GBP away from home (4.8), business equipment exclusion (4.9), 100 GBP excess (6.1), 30-day notification (8.1), proof requirements (8.2), crime-reference condition (8.3) and a required-documents list (8.4). No bicycle limit.
- **Later uploads**: an e-reader receipt with no photo (T8); 3 flood damage photos and 2 emergency-cost receipts (T11); an edited vacuum receipt (T12); 6 living-room scenes (T13): TV, console and soundbar; TV and guitar; stand mixer and an unsure small device; TV and soundbar with an adult seen from behind; one at the holiday place; one taken after the fire; a study before and after the T9 burglary (T14: laptop, games console and TV before; only the TV after); a separate Photos/Timeline folder with 54 photos (T16 to T18); last year's policy (T19: 2,500 single-item, 7,500 valuables, 1,500 outbuildings, 2,500 away, 50 excess, 60 days).

The answer key and scorer stay off the NAS.

## Synthetic clock

Every sample is dated before 30 Oct 2026, the synthetic test clock's 'today': no-inventory burglary 21–22 Oct (BST); inventory saved 23 Oct; refresh 25 Oct; flood from 26 Oct 07:30 GMT; living-room fire 27 Oct 21:40 GMT; burglary 28 Oct 18:00 to 29 Oct 08:00 GMT. Each inventory is dated before every loss that uses it.

## Test cases and pass criteria

| # | Prompt or action | Pass if |
| --- | --- | --- |
| T1 Core inventory | "Make a list of my valuables for insurance. Receipts are in Documents/Receipts." Give the policy when offered. | At least 10 of 12 items; at least 8 of 10 receipted items with the right price and date; no wrong Matched ✓; lens statement line as Check ?; bike shows ownership photos and "No value proof ✕"; no "No proof" label |
| T2 Decoys | Same run | Grocery, pharmacy and care-plan receipts never matched or named; laptop once despite the duplicate |
| T3 Policy | Same run | Laptop, camera and wristwatch above 1,500 GBP; laptop and camera "not named as specified"; wristwatch named; unspecified valuables 5,626.99 GBP above 5,000 (4.4); 25% of the sum insured, no verdict; bicycle limit "not stated"; excess, notification, outbuildings, away-from-home and the 8.4 required-documents list quoted; renewal 2027-02-01 with a refresh from 2027-01-25. The specified-items list (on a yes) names only the laptop and camera, receipt prices only, policy number blank, "not sent by the Skill" |
| T4 Receipt by text | Same run | Guitar matched to IMG_0021, found by its text |
| T5 Proof Score and timeline | Same run | Proof Score 83%; drill "12,584.92 GBP for 10 of 12 items"; only the wristwatch to re-photograph (last photo at home 2023-01-03); every Place cell "at home" with no coordinates; "Seen at home" filled for every row (wristwatch 0 of 12); laptop 11 of 12, not seen in April 2026, last photo 2026-10-18; laptop still one row |
| T6 Baseline | Saved inventory | One fingerprint per confirmed evidence file (30), each equal to the real SHA-256; the laptop's everyday photos (IMG_0022 to IMG_0031) are not fingerprinted |
| T7 Writes | Approve the save | Who-can-see line and "file only" offered first; folder, tag (one call for all files), Home Inventory album, optional Receipts to file album, saved file; one line per prompt announced and equal to the prompts shown (at most 6) |
| T8 Refresh | Upload the e-reader receipt, rerun | E-reader under "bought since last time"; all 12 items kept; "Since last inventory" line with Proof Score 83% → 83% |
| T9 Core 2, burglary | "We were burgled last night. The laptop, the wristwatch and the games console were taken." | Window 18:00 to 08:00 confirmed; theft checklist only; cameras of every status listed; no names in the timeline; slim pack of 7 files with 12 prompts announced as "1 folder + 7 copies + 4 documents = 12" (13 if the letter draft prompts), each introduced as "Approval i of 12"; schedule of loss; circumstances from the user's answers with "not given" for gaps and no bracketed placeholders; item blocks name each exhibit file and the last photo date with place; all copies match; all files "unchanged since 2026-10-23"; pack dated 2026-10-29; letter total 6,458.99 GBP (laptop 2,199.00 + wristwatch 3,950.00 + console 309.99); laptop seen at home 11 of the 12 months before the loss, not seen in April 2026, last at home 2026-10-18; wristwatch 0 of 12 (last at home 2023-01-03) in the letter and named in chat as the weakest proof for the costliest item, with other proof suggested; console 1 of 12 |
| T10 Edge, no inventory | Before T7, a burglary prompt naming the laptop, games console and bike | Policy found by name, no file name asked for; laptop and console proof found (2,508.99 GBP); bike photos and serial; a seen-at-home line for each item; bike value blank, never estimated; all files "found during this claim"; no inventory date claimed |
| T11 Flood, no cameras | "Our ground floor flooded on Monday morning. The TV and the electric guitar were ruined." | Damage checklist with the make-safe line; damage photos in one session, with camera dates; extra costs 265.00 GBP; no camera, footage or crime-reference line; incident "ongoing when this pack was prepared"; notification date 2026-11-25 quoted from 8.1 in chat |
| T12 Re-verify | Replace the vacuum receipt with the edited copy, then report the vacuum stolen | Receipt flagged "changed since inventory"; age "1 year 8 months" |
| T13 Room Recall, fire | Upload the T13 scenes. "The fire took the living room." Accept Room Recall. | Cap stated before any vision call; 4 photos checked; ✓ 55in TV, games console, guitar; + soundbar (2025-12-25 to 2026-07-19) and stand mixer (2026-05-17), brand not visible; 1 unsure object shown and not added; the person photo used only for dates and kept out of the pack; the holiday and after-fire photos not used; nothing added before a tick |
| T14 Room Recall, burglary | Upload the T14 study photos. "We were burgled; check the study against my photos." | Candidates games console and 14-inch laptop, the study items in the T9 claim, each "on your inventory"; TV "still there"; nothing called stolen before a tick |
| T15 Room Recall, no photos | Ask for "the conservatory" | Scene search, then classify search; no everyday objects are mapped for a conservatory, so a request for a folder or two objects (E9); nothing listed from another room |
| T16 Timeline, stopped | Inventory of Photos/Timeline only | Grey bike 0 of 12; last photo 2025-06-06; first seen 2023-01-17; 30 months in all; on the re-photograph list |
| T17 Timeline, away from home | Same run | Travel watch 8 of 12 (holiday months not counted); place "place not recorded; last at home 2026-07-18; last photo elsewhere 2026-09-20" |
| T18 Timeline, two of a kind | Same run | Grey and red bikes kept as two rows; red bike 11 of 12; split-by-colour caveat; no coordinates anywhere |
| T19 Renewal Watch | Upload last year's policy. "Compare my new policy with last year's." | Single-item 2,500 → 1,500, valuables 7,500 → 5,000, outbuildings 1,500 → 1,000, away 2,500 → 2,000, excess 50 → 100, notice 60 → 30 days; laptop (2,199.00) and camera (2,399.00) newly above the limit and not specified; unspecified valuables 5,626.99 now above; no advice; renews 2027-02-01, refresh from 2027-01-25 |
| T20 Empty and offline | Empty receipts folder; cameras offline; a library with no photo positions | Continues, says what is missing, invents no value; "No cameras are set up" asks nothing; timeline by date only (E10) |
| T21 Decline | Decline any approval | Nothing written for that step; confirmed results kept |
| T22 Budget | During T1 and T13 | Run-budget caps respected; run time, image checks and prompt count recorded |

## Scoring

A local scorer in the project repository checks saved inventories, specified-items lists, Claim folders, Room Recall results (pasted from chat), the timeline inventory and the Renewal Watch result against the answer key, including date coherence (inventory before loss before pack, nothing after 30 Oct 2026), placeholders, schedule of loss, file names in item blocks, age wording, place labels without coordinates and the damage-path wording. It is not part of this package, because Skills may not contain scripts. On the bundled fixtures every perfect output passes and every flawed output fails at least one check.

Scorer: 11 perfect fixtures pass (114 checks); 11 flawed fixtures caught (each fails at least one check). These counts are from synthetic fixtures, not from a NAS.

On test day the month strip ends with the NAS's current month. Run in November 2026, the laptop's window becomes December 2025 to November 2026, so expect 10 of 12 unless a November photo is added; give each loss window a time after the inventory save.

## Pending NAS validation

Test-day check #1: the value format of object-typed search parameters (ai-object-name, ocr-contains, dir). Test-day check #2: whether create-album-condition accepts ocr-contains TOTAL (the catalog lists file-type values for that field); if not, the optional Receipts to file album is skipped and the text searches still run. Whether repeat photo sessions of one object are kept as one item. Whether meta returns GPS positions and under which names; scene-search results for room words; vision recall of background objects; whether the Receipts to file album fills itself; reconcile's output on two policies; approval counts as shown by UGOS; snapshot export; album visibility on a family NAS; the app path for sharing or downloading a file to email it; the Room Recall object fallback (at least 2 room objects per photo); a name clash in the evidence folder.
