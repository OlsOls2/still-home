# Test plan, Still Home Skill v3.0.0 (remote iDX6011 Pro testing day)

All data is synthetic: invented merchants and products, no real people, no real receipts. The definitive numbers below come from `synthetic-library/headline-numbers.json` (generated, never typed). Nothing here has run on a NAS yet; everything marked "pass if" is checked by `score.py` on fixtures and is pending NAS validation.

Synthetic clock (every sample dated before 30 Oct 2026): no-inventory burglary 21–22 Oct (BST); inventory saved 23 Oct; refresh 25 Oct; flood from 26 Oct 07:30 GMT; living-room fire 27 Oct 21:40 GMT; burglary 28 Oct 18:00 to 29 Oct 08:00 GMT. On the testing day itself the real dates will be later; the scorer checks the order of dates, not the calendar.

## For the proposal PDF (Q9: two core tests and one edge case)

Full pass criteria are in `skill/home-inventory-claim-pack/references/validation.md` (T1 to T30). The v3.0.0 chat journeys are also scored as transcripts: paste the test-day chat in the tagged format and run `python3 score.py transcript chat.md --kind tonight|firstproof|walkthrough|fastlane|fastlane-letter|proofcheck|probe`.

| Test | Prompt | Pass if (synthetic library) |
|---|---|---|
| **Core 1: Tonight Check** (T23 probe, T24 first proof, T25 Tonight Check, then T1 to T6) | First run: "What can Still Home do?"; answer "my laptop"; do not say "skip policy"; then "yes, check everything" | One line "Checked what this NAS supports (5 checks)."; first proof before any save prompt: laptop seen at home 11 of 12 months, no photo in April 2026, last at home 2026-10-18, receipt £2,199.00, over the £1,500 single-item limit (clause 4.2), not specified; no write; then "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items.", 2 over the limit and not specified (£4,598; the wristwatch is already specified), the 3 weekend actions, Proof Score 83%; writes only after save prompts Sam taps |
| **Core 2: burglary fast lane** (T9, T27) | "We were burgled last night. The laptop, the wristwatch and the games console were taken." | 4 replies (what and when; "yes, those 3"; crime reference or "later"; "yes, save") and 4 save prompts announced as "1 folder + 3 documents = 4" (5 if the letter draft asks, said first); pack HomeInventory/Claims/Claim-2026-10-28 with 01-claim-letter, 02-evidence-index, 03-incident-record ("Camera events: not reviewed in this pack"); £6,458.99; notify by 2026-11-27; 7 of 7 files unchanged since 2026-10-23; Room Recall, policy check and camera events offered only after the pack (chosen events saved as 04-camera-events) |
| **Edge: fire with no inventory** (T30; after T10, before T7) | Upload `upload-for-T13/`; "There was a fire in the living room last night. What was in there?"; accept Room Recall; tick "none"; "done" at "Next room?"; then delete IMG_0201–IMG_0206 before T1 | Room Recall from everyday photos with no saved inventory: 4 photos checked (cap 6); no "on your list" group; seen in your photos 55in TV, Handheld games console, Electric guitar, Soundbar (2025-12-25 to 2026-07-19), Stand mixer (2026-05-17); 1 unsure, shown only; total "Across 1 room: 5 items seen in your photos, 1 unsure. Tick the ones you lost."; nothing added without a tick; no write |

## 1. Before the testing day

1. `cd synthetic-library && python3 generate.py && python3 make_photos.py && python3 make_fixtures.py` (needs reportlab and pillow). PDFs and photos are written reproducibly.
2. `python3 score.py all` must end with "Expected outcome … YES" (every perfect fixture passes, every flawed fixture fails at least one check). Results are in `synthetic-library/score-results.txt`.
3. Build the upload bundles (`test-day-nas-files.zip`): `nas-home/` (upload first), then `upload-after-T7/`, `upload-for-T11/`, `upload-for-T12/`, `upload-for-T13/`, `upload-for-T14/`, `upload-for-T16/` and `upload-for-T19/`. Never upload `expected.json`, `photo-key.json` or `headline-numbers.json`.
4. Plan a 10-minute staged incident on one camera (someone walks through and carries a box out; no faces needed). Plans B and C are in `test-day/run-sheet.md`.

## 2. NAS setup on the day

| Folder under the test user's home | Contents |
|---|---|
| `Photos/Home/` | IMG_0001–IMG_0020 (item photos, with a home GPS position), IMG_0021 (photographed guitar receipt, meaningless name, no position) and IMG_0022–IMG_0031 (everyday photos of the laptop at home, one a month Nov 2025–Oct 2026 except Mar and Apr 2026; sightings, not proof files) |
| `Documents/Receipts/` | 14 receipt files (not r06, which is IMG_0021; not r13) |
| `Documents/Statements/` | s01 bank statement (lens payment) |
| `Documents/Insurance/` | sample-home-policy.pdf (this year: period, sum insured, limits incl. outbuildings and away from home, specified items, excess, notification period, crime-reference clause, required documents) |
| later: `upload-after-T7/` | r13 e-reader receipt → Documents/Receipts (T8) |
| later: `upload-for-T11/` | IMG_0101–0103 damage photos → Photos/Home; x01, x02 emergency-cost receipts → Documents/Receipts (T11) |
| later: `upload-for-T12/` | edited r03 vacuum receipt, replacing the original (T12) |
| later: `upload-for-T13/` | IMG_0201–0206 living-room scenes → Photos/Home (T13) |
| later: `upload-for-T14/` | IMG_0207 (study, before) and IMG_0208 (study, after the T9 burglary: laptop and console gone, TV still there) → Photos/Home (T14) |
| later: `upload-for-T16/` | Photos/Timeline: 54 photos of a grey bike, a red bike and a travel watch (T16–T18; run with "use only Photos/Timeline") |
| later: `upload-for-T19/` | home-policy-2025-26.pdf → Documents/Insurance (T19) |

Check the NAS timezone first. Note whether `meta` returns GPS fields and their names, and whether scene search knows "living room" and "study".

## 3. Full test list

| # | Prompt or action | Pass if |
|---|---|---|
| T1 Core 1, inventory sweep | as Core 1 | ≥10/12 items; ≥8/10 receipts right price and date; no wrong ✓ Matched; lens statement line (2024-01-13, £449.00) as ? Check; bike shows ownership photos and "✕ No value proof" |
| T2 Decoys | same run | grocery, pharmacy and TV care-plan receipts never matched or named; laptop once despite the duplicate order |
| T3 Policy | same run | laptop, camera, wristwatch above £1,500 (4.2); laptop and camera "not named as specified" (4.3); wristwatch named; unspecified valuables £5,626.99 above £5,000 (4.4); 25% of the £50,000 sum insured with the average clause quoted and no verdict; bicycle limit "not stated"; excess £100 (6.1), 30 days (8.1), outbuildings £1,000 (4.7), away £2,000 (4.8), required documents (8.4) quoted; renewal 2027-02-01, refresh from 2027-01-25; specified-items list names the laptop (£2,199.00) and camera (£2,399.00) only |
| T4 Receipt by text | same run | guitar matched to IMG_0021 in Photos/Home, found by its text |
| T5 Proof Score and timeline | same run | Proof Score 83%; drill "£12,584.92 for 10 of 12 items"; actions: confirm lens line (→92%), re-photograph wristwatch (last at home 2023-01-03), find bike proof; every Place "at home", no coordinates; laptop 11 of 12 (not seen in April 2026, last photo 2026-10-18), wristwatch 0 of 12, every other item 1 of 12; laptop still one row |
| T6 Baseline | saved inventory | 30 fingerprints, each equal to the real SHA-256; IMG_0022–IMG_0031 not fingerprinted |
| T7 Writes | approve the save | who-can-see line and "file only" offered first; folder, insured-item tag in one call, Home Inventory album, optional Receipts to file album, saved file; announced prompts (≤6, one line each) match the prompts shown |
| T8 Refresh | upload r13, rerun | e-reader under "bought since last time"; all 12 items kept; "Since last inventory: … Proof Score 83% → 83%" |
| T9 Core 2, burglary fast lane | as Core 2 | as Core 2; letter total 6,458.99 GBP (laptop 2,199.00 + wristwatch 3,950.00 + console 309.99); "Seen at home" in each item block: laptop 11 of 12 (not April 2026, last 2026-10-18), wristwatch 0 of 12 (last 2023-01-03), console 1 of 12; the police serial list in 03-incident-record has the laptop serial; notify-by 2026-11-27 in chat |
| T10 Burglary, no inventory | burglary prompt naming the laptop, games console and bike (run first) | policy found by name, no file name asked for; a seen-at-home line per item; laptop and console proof (£2,508.99); bike photos and serial; bike value blank; all files "found during this claim"; no inventory claimed |
| T11 Flood, no cameras | "Our ground floor flooded on Monday morning. The TV and the electric guitar were ruined." | damage checklist with make-safe line; 3 damage photos in one session, each with its camera date; extra costs £265.00 (£85.00 + £180.00); no camera, footage or crime-ref line; "ongoing when this pack was prepared"; notify by 2026-11-25 (8.1); items £1,648.00 |
| T12 Re-verify | replace r03 with the edited copy, then "the vacuum was stolen" | receipt flagged "changed since inventory"; age "1 year 8 months" |
| T13 Room Recall, fire | upload T13 scenes; "The fire took the living room." | 4 photos checked (cap 6); on your list 55in TV, Handheld games console, Electric guitar; never listed soundbar 2025-12-25 → 2026-07-19, stand mixer 2026-05-17; 1 unsure object shown only; nothing added without a tick |
| T14 Room Recall, burglary | upload T14; "We were burgled; check the study against my photos." | candidates games console and 14-inch laptop (the study items in the T9 claim), each "on your inventory"; TV still there; nothing called stolen before a tick |
| T15 Room Recall, no photos | "Check the conservatory." | scene and classify search empty, no everyday objects mapped for a conservatory → asks for a folder or two objects (E9); nothing listed |
| T16 Timeline, stopped | upload T16; inventory of Photos/Timeline only | grey bike 0 of 12; last photo 2025-06-06; first seen 2023-01-17; 30 months with a home photo; on the re-photograph list |
| T17 Timeline, away | same run | travel watch 8 of 12; "place not recorded; last at home 2026-07-18; last photo elsewhere 2026-09-20" |
| T18 Timeline, two bikes | same run | grey and red bikes as two rows; red 11 of 12; split caveat; no coordinates |
| T19 Renewal Watch | upload T19; "Compare my new policy with last year's." | single-item £2,500→£1,500, valuables £7,500→£5,000, outbuildings £1,500→£1,000, away £2,500→£2,000, excess £50→£100, notice 60→30 days; laptop and camera newly over and not specified (£4,598.00); unspecified valuables £5,626.99 now over; no advice; renews 2027-02-01, refresh from 2027-01-25 |
| T20 Empty and offline | empty receipts folder; cameras offline; photos without positions | continues, says what is missing, invents no value; E4a/E4b wording; date-only timeline (E10) |
| T21 Decline | decline any save prompt | nothing written for that step; confirmed results kept |
| T22 Budget | during T1 and T13 | caps respected; record run time, image checks and prompt count |
| T23–T29 | v3.0.0 journeys (probe, first proof, Tonight Check, walk-through total, fast-lane counts, Proof Check, homes) | as in validation.md; scored with `score.py transcript` |
| T30 Edge, fire with no inventory | as Edge above | as Edge above |

Results table (fill in on the day):

| # | Result | Notes |
|---|---|---|
| T1 | | |
| T2 | | |
| T3 | | |
| T4 | | |
| T5 | | |
| T6 | | |
| T7 | | |
| T8 | | |
| T9 | | |
| T10 | | |
| T11 | | |
| T12 | | |
| T13 | | |
| T14 | | |
| T15 | | |
| T16 | | |
| T17 | | |
| T18 | | |
| T19 | | |
| T20 | | |
| T21 | | |
| T22 | | |
| T23–T29 | | |
| T30 | | |

## 4. Scoring on the day

- Inventory: `python3 synthetic-library/score.py inventory home-inventory-YYYY-MM-DD.md --refresh home-inventory-YYYY-MM-DD-2.md`
- Specified-items list: `python3 synthetic-library/score.py specified specified-items-request-YYYY-MM-DD.md`
- Claim packs: `python3 synthetic-library/score.py claim ./Claim-YYYY-MM-DD --case burglary --inventory home-inventory-YYYY-MM-DD.md` (cases: `burglary` T9, `noinv` T10 without `--inventory`, `flood` T11, `tamper` T12)
- Room Recall: paste the chat list into a file, then `python3 synthetic-library/score.py room room-recall.md --case T13` (or T14, T15). T30 (no inventory) is checked by hand against validation.md: the room scorer expects an "On your inventory" group
- Timeline: `python3 synthetic-library/score.py timeline home-inventory-YYYY-MM-DD.md` (the Photos/Timeline inventory)
- Renewal: `python3 synthetic-library/score.py renewal renewal-check-YYYY-MM-DD.md`
- Exit code 1 on any failure. Absolute NAS paths in outputs are fine; the scorer matches from `Photos/` or `Documents/`. On the day, real dates replace the synthetic clock; the date check only requires the inventory before the loss and the loss before the pack.

Fix any failing step in SKILL.md, re-run the official checker from the folder that holds both the kit and this repo (`node uliya-skill-kit/scripts/check-skill.mjs repo/skill/home-inventory-claim-pack`; the kit is not redistributed here), rebuild the ZIP and record the video.

> **Test-day timing (added 5 Nov 2026).** On the real test day, (1) give every loss window an explicit time *after* the most recent inventory save (e.g. "between 14:00 and 15:00 today"), or run T8 refresh after T9; otherwise the Skill correctly refuses because proof looks newer than the loss. (2) Date the fire explicitly ("the fire on 27 October") so the 28 Oct after-photo stays excluded. (3) The 12-month seen-at-home counts roll with the NAS clock: in late November expect red bike 10 of 12 and travel watch 7 of 12; report what the screen shows.
