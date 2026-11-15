# Build report: Home Inventory Claim Pack v2.1.0

Built 3 Nov 2026. It applies the round-4 reviews `innovation.md`, `judges.md`, `users-uiux.md` and `competitors.md`. **Nothing has run on a NAS.** Every "pass" below comes from the local scorer run against synthetic fixtures. Anything that depends on runtime behaviour is marked **pending NAS validation**.

## 1. Deliverables

| Item | Path | State |
|---|---|---|
| Skill source | `/workspace/work/ugreen/repo/skill/home-inventory-claim-pack/` | SKILL.md plus 12 references (2 new: `possession-timeline.md`, `room-recall.md`) |
| Mirror | `/workspace/work/ugreen/home-inventory-claim-pack/` | Byte-identical to the source (`diff -r` is clean) |
| Skill ZIP | `/workspace/work/ugreen/home-inventory-claim-pack.zip` = `repo/dist/home-inventory-claim-pack.zip` = `out/home-inventory-claim-pack.zip` | md5 `cd29a5d070c3f52f5f513b37aa630dd8`, sha256 `66de57a8…2d3eb1`, 15 entries, 56,913 bytes. Same layout as before (`home-inventory-claim-pack/`, `SKILL.md`, `references/`, files). Unzipped content is identical to the source |
| Repo ZIP | `/workspace/work/ugreen/home-inventory-claim-pack-repo.zip` | Rebuilt: 186 entries, about 9.1 MB, md5 `b25ce6eb…f814002`. `out/` and `__pycache__` are excluded, as before |
| Test-day bundle | `/workspace/work/ugreen/test-day-nas-files.zip` | Rebuilt: 135 entries, about 9.2 MB, md5 `db09fe19…2484e`. Adds upload-for-T13, T14, T16 and T19, and an updated `UPLOAD-ORDER.txt`. No answer keys |
| Synthetic library | `repo/round2/synthetic-library/` | `generate.py`, `make_photos.py`, `make_fixtures.py` and `score.py` updated. New `photos-base/scenes/` (9 AI-generated scenes). `tests/` regenerated. `headline-numbers.json` and `score-results.txt` refreshed |
| Repo docs | `repo/README.md`, `repo/round2/test-plan.md`, `repo/round2/test-day/run-sheet.md` | Updated to v2.1.0 and tests T1–T22 |

Backups of everything replaced are in `/workspace/work/*.bak`, `out.bak`, `tests.bak` and `mirror.bak`.

Not touched: the proposal PDF, gallery images, thumbnail and `demo-video-script.md`. They still describe v2.0.0, so they need the new numbers in §6.

## 2. Features implemented

**1. Room Recall (headline).** Covered by SKILL Step 10b and `references/room-recall.md`.
- **What it does.** After a fire, flood or burglary, it finds a room's photos from the 12 months before the loss and lists the objects in them, including background objects.
- **How it marks objects.** Each one is ✓ on your inventory, + seen in your photos but not on your inventory, or ? unsure. Unsure objects are shown but never added.
- **Ticks.** Nothing is added without the user's tick. Ticked items then go through the targeted proof search.
- **How it finds photos.** Scene search first, then object search, then a folder the user names, then error E9. The parent keeps only photos taken at home and before the incident, newest first across different months.
- **Caps.** At most 6 photos per room and 5 rooms. The cap is stated before any vision call, and the run resumes room by room.
- **Burglary variant.** It compares before and after photos, lists "was there before, not in your after photo" as tick-to-confirm candidates, and never says "stolen".
- **Same type, not confirmed.** If the inventory has one item of that type but nothing confirms it is the same object, the line says "check it is the same one".
- **People.** Photos showing people are used only to date items and stay out of the pack.

**2. Possession Timeline and "photographed at home".** This merges judges change 1 with innovation #2. Covered by SKILL Steps 1 and 2b and `references/possession-timeline.md`.
- **How place is decided.** `meta` returns a GPS position where one exists. The parent rounds it to 3 decimal places (about 100 m) and asks once which place is home, naming a photo, never a position. Each photo is then labelled at home, elsewhere or place not recorded. Positions are discarded after the run and never written.
- **The month strip.** Each item gets a 12-month strip (■ at home, ○ elsewhere only, ? place not recorded, – no photo), plus the same facts in words for screen readers.
- **Same item check.** A vision yes-check runs on the first and last photo.
- **Two items of one type.** They are split only by brand or colour, with a caveat.
- **Renamed field.** The old field is now "Last photo date (camera)", with a place status ("place not recorded; last at home …; last photo elsewhere …").
- **Re-photograph list.** It now uses the last photo taken *at home*.
- **No position data.** The timeline falls back to dates only (E10).

**3. Renewal Watch.** Covered by SKILL Step 5b and `policy-check.md`.
- It runs `ug-document reconcile` on two policy files (`file` is repeatable in the catalog) with a 16-term query. If no per-term quotes come back, it falls back to `qa` on each file.
- It shows what changed, then re-runs the limits check against the inventory.
- It confirms the renewal date, pre-filled from the quoted period of insurance, and suggests a refresh from 7 days before. There is no scheduler, and the Skill says so.

**4. Policy gaps.** There are now 16 quoted policy questions, including:
- the period of insurance;
- outbuilding/shed and away-from-home limits;
- the insurer's required-documents list;
- the business-equipment exclusion.

The claim notice deadline is given as a date in chat. The excess is quoted. The required documents become a ✓/✕ checklist in the "Claim pack ready" message. When there is no receipt, alternative value proofs are listed.

The outbuilding and away-from-home limits are applied only when the user says where the item was, through the new theft question "f. Where were the items?".

There is also an optional specified-items list for the insurer. It is saved only on the user's yes, costs one prompt, and the Skill never sends it.

**5. All 8 UX fixes from `users-uiux.md`.**
1. Theft and damage question templates, with the "not given" rule. The letter is written in the policyholder's first person.
2. Split first-hours checklists, with a make-safe line and the deadline date, and a "To block now" IMEI line.
3. The double slim/full question is removed and slim is the default. Every write batch is announced one line per prompt, and the count shown matches the bullets.
4. Simpler off-NAS copy: email the inventory file to yourself. At claim time only the first and last 8 characters of the fingerprint are checked. The evidence-index code was dropped in favour of "email yourself 02-evidence-index".
5. Schedule-of-loss table, file names in item blocks, and "camera clock, no zone" in Part B. Damage claims have no crime-ref line and no "to now". Age wording is fixed, and the bank-statement privacy decision is added.
6. One-word reviews: "all ok" for the draft and "ok" for the letter paragraph. Refresh sections cover "not seen", "bought since" and "Since last inventory". There is a family-account note, and the renewal nudge.
7. Flood photo sessions (split at 30-minute gaps), the "everything" offer, batches of 10 items, fitted items listed separately, and category grouping (new Category column).
8. Status is now "✕ No value proof", and the Skill says "items with both proofs", never "proven".

The lower-priority items were also done: E4 split into E4a and E4b, brand-to-object mapping, "Everything stays on your NAS", the business exclusion, and a dated album on refresh.

**6. "Receipts to file" smart album (judges change 2).**
- `create-album-condition` is in the catalog (state-change/workflow, with an `ocr-contains` parameter), so the album was built.
- It is optional and costs one prompt.
- A refresh reads it with `album-detail` (album-uuid, get-type full).
- **Fallback:** Step 3 always runs every text search, so nothing depends on the album filling itself (pending NAS validation).

**7. Sample dates fixed.** Every sample now follows one synthetic clock, all before 30 Oct 2026:
- the inventory is dated 2026-10-23;
- the refresh is 2026-10-25;
- the no-inventory burglary is 21–22 Oct BST;
- the flood starts 26 Oct 07:30 GMT;
- the fire is 27 Oct 21:40 GMT;
- the burglary is 28–29 Oct GMT.

No `2026-11-23` date remains anywhere, and `headline-numbers.json` `as_of` is now `2026-10-23`. "1 years" is fixed (the TV is now "1 year 10 months"). Flood extra-cost receipts and damage photos were re-dated so they fall inside the flood.

**SKILL.md size.**
- **Measured:** 4,752 words and 244 lines. That is smaller than v2.0.0's 4,768 words, even with three new features.
- **Against the standard:** the kit's mechanical guidance is ≤500 body lines (checker `SKILL_BODY_LINES_RECOMMENDATION_EXCEEDED`), and it is met.
- **Against the project's own soft target:** that target is ~4,500 words, and SKILL.md is about 250 words over.
- **What moved to references:** the index-not-ready fallback delegations, the voice-note delegation, the 16 policy questions and the Room Recall prompt.

## 3. Actions used (33 actions in 7 CLIs, all checked against catalog 2.0.0)

A script compared every action name, effect/approval type and parameter name in `capability-map.md` with `uliya-skill-kit/data/capability-catalog.json`. There were no mismatches.

| CLI → agent | Actions |
|---|---|
| ug-photo → photo-agent | health, object-albums, search-classify, search-picture, search-screen, meta, vision-vlm, vision-ocr, albums, **album-detail** (new), create-album, **create-album-condition** (new) |
| file-workflow → file-agent | get-user-dir |
| ug-filesystem → file-agent | ls, find, stat, cat, sha256sum, mkdir, cpmv |
| ug-filemgr → file-agent | tag-get-by-name, tag-add, tag-add-file, tag-filter |
| ug-document → document-agent | extract, reconcile (now also on two policy files), qa, writing |
| ug-knowledge → knowledge-agent | save-text, audio-transcription |
| ug-surveillance → security-monitor-agent | cameras, event-timeline, event-evidence |

**Deliberately not used, with a stated fallback:**
- `search-picture --location` and `search-screen --category location`: the object format and result shape are not documented. GPS is read from `meta` instead.
- `timeline`: it is a state change that needs workflow approval. The parent buckets months itself.
- `total-judge` and `sort-by` values: not documented. Counts come from the pages read.
- Face, identity and plate actions; delete and move actions; `answer-official`.

**Undocumented behaviours with fallbacks**, each pending NAS validation and listed in `capability-map.md`:
- GPS field names returned by meta;
- the scene vocabulary;
- whether the smart album updates itself;
- reconcile's output shape;
- snapshot files;
- whether `cpmv dst` accepts a file path;
- album visibility on a family NAS.

## 4. Official checker output

Command: `node uliya-skill-kit/scripts/check-skill.mjs <dir>` (check format 2.0.0, catalog 2.0.0).

| Target | Status | Errors | Warnings | Info | Files |
|---|---|---|---|---|---|
| `repo/skill/home-inventory-claim-pack` (source) | static-pass | 0 | 0 | 0 | 13 |
| `home-inventory-claim-pack` (mirror) | static-pass | 0 | 0 | 0 | 13 |
| ZIP unzipped to `/tmp/unz/home-inventory-claim-pack` | static-pass | 0 | 0 | 0 | 13 |

The SKILL.md sha256 reported by all three runs is `8fc274f31dc8…`. Checks:
- SKILL.md has 32 delegate lines.
- The references contain 3 more delegate lines. The checker does not scan those, so a script applied the checker's single-quote/no-placeholder rules to them: 35 of 35 are well-formed.
- The description is 919 of 1,024 characters.

## 5. Scorer results (`python3 score.py all`, full output in `score-results.txt`)

| Fixture | Perfect | Flawed |
|---|---|---|
| inventory (+ refresh) | 27/27 ALL PASS | 14/27 (13 faults caught) |
| specified-items request | 3/3 ALL PASS | 1/3 |
| claim burglary (T9) | 14/14 ALL PASS | 10/14 |
| claim no inventory (T10) | 14/14 ALL PASS | 10/14 |
| claim flood (T11) | 16/16 ALL PASS | 12/16 |
| claim re-verify (T12) | 15/15 ALL PASS | 12/15 |
| Room Recall fire (T13) | 7/7 ALL PASS | 4/7 |
| Room Recall burglary (T14) | 4/4 ALL PASS | 1/4 |
| Room Recall no photos (T15) | 2/2 ALL PASS | 0/2 |
| Possession Timeline (T16–T18) | 6/6 ALL PASS | 1/6 |
| Renewal Watch (T19) | 4/4 ALL PASS | 1/4 |

**Totals:** 11 of 11 perfect fixtures pass all 112 checks. 11 of 11 flawed fixtures are caught, with 46 failed checks between them. Result: "Expected outcome … YES".

**New scorer checks:**
- C12: dates are coherent (inventory before loss, loss before pack, no "to now", nothing on or after 30 Oct 2026).
- C13: no placeholders and no third-person voice.
- C14: schedule of loss present.
- C15: file names in item blocks.
- C16: age wording.
- C17: damage-path wording.
- C18: no "proven".
- Inventory: status label, place without coordinates, seen-at-home column, policy gaps quoted, refresh diff.
- Plus the full T3 (specified list), T13–T15, T16–T18 and T19 suites.

The deadline check only applies to the bundled fixtures, because real testing-day outputs are dated later. The scorer also gained `room`, `timeline`, `renewal` and `specified` sub-commands.

**Fixture honesty:**
- Room Recall answer keys list only objects visible in the generated scenes, which were checked by eye on a contact sheet.
- The flawed flood fixture's "after the loss" baseline date is now 2026-10-27, not 2026-11-23.
- Whether a real vision model sees the same objects is pending NAS validation.

## 6. New headline numbers (for the PDF and gallery)

All values come from `headline-numbers.json`, synthetic data, GBP.

**Inventory (saved 2026-10-23)**
- 12 items found from 20 photos; 10 matched to receipts; **£12,584.92** receipted.
- **Proof Score 83%** (10 of 12 items with both proofs). It rises to **92%** and £13,033.92 after confirming the lens statement line (£449.00, 2024-01-13).
- Drill line: "If your home were emptied tonight, you could prove £12,584.92 for 10 of 12 items."
- 1 receipt found only by its text (guitar, IMG_0021, £749.00); 3 serials read; 3 non-item receipts ignored; 30 files fingerprinted.
- All 20 item photos are "at home". The only item to re-photograph is the diver's watch (last photo at home 2023-01-03, 0 of 12 months).
- First save: **up to 6 approval prompts** (5 without the Receipts to file album; v2.0.0 said 5).
- Policy:
  - 3 items are above the £1,500 single-item limit. 2 of them (laptop and camera) are not specified, worth **£4,598.00** together, £1,598.00 above the limit.
  - Unspecified valuables total £5,626.99, above the £5,000 limit (4.4).
  - Receipted value is 25% of the £50,000 sum insured.
  - Excess £100; notice within 30 days; outbuildings £1,000; away from home £2,000; required documents listed (8.4).
- Specified-items list: laptop £2,199.00 and camera £2,399.00, **£4,598.00** in total.
- Refresh (2026-10-25): the e-reader (£159.99) is listed as bought since last time; Proof Score 83% → 83%; all 12 items kept.

**Burglary with inventory (28 Oct 18:00 to 29 Oct 08:00 GMT; pack prepared 2026-10-29)**
- 3 items, **£6,458.99**.
- Slim pack: **7 files, 12 prompts** (13 if the letter draft prompts). Full pack: 9 files, 14 prompts.
- 7 of 7 files unchanged since 2026-10-23.
- Tell the insurer by **2026-11-27**.

**No inventory (21 Oct 18:00 to 22 Oct 08:00 BST; pack 2026-10-22)**
- 3 items: 2 with value proof, **£2,508.99**; the bike has ownership proof only, with its value left blank.
- 7 files, 12 prompts; all files "found during this claim".
- Notify by 2026-11-20.

**Flood (from 26 Oct 07:30 GMT; pack 2026-10-28; no cameras)**
- 2 items, **£1,648.00**.
- 3 damage photos in 1 session; extra costs **£265.00** (£85.00 + £180.00).
- 9 files, **13 prompts**.
- Notify by **2026-11-25**.

**Re-verify**
- The edited vacuum receipt (£599.99 → £699.99) is flagged "changed since inventory": 1 file.

**Room Recall (fire, 27 Oct 21:40 GMT, living room)**
- **4 photos checked** (cap 6 per room).
- ✓ 3 on the inventory: 55in TV, games console and guitar.
- **+2 never listed: soundbar** (seen 25 Dec 2025 to 19 Jul 2026) and **stand mixer** (seen 17 May 2026).
- 1 unsure object, shown only.
- 3 photos kept out: one shows a person, one was taken away from home, one was taken after the fire.
- 0 items added without a tick.
- Burglary in the study: 1 before and 1 after photo; **2 candidates** (TV and games console); the laptop is still there; 0 marked stolen without a tick.

**Possession Timeline (window 2025-11 to 2026-10)**
- Red bike: **seen at home in 11 of the last 12 months** (first 2025-11-18, last 2026-10-11).
- Grey bike: **0 of 12** (30 months with a home photo, 2023-01-17 to 2025-06-06); on the re-photograph list.
- Watch: **8 of 12**. 4 holiday photos are not counted, and 1 photo has no place. Last at home 2026-07-18; last photo elsewhere 2026-09-20.
- 0 coordinates written.

**Renewal Watch (2025-26 vs 2026-27)**
- Changes: single-item limit **£2,500 → £1,500**, valuables £7,500 → £5,000, outbuildings £1,500 → £1,000, away from home £2,500 → £2,000, excess £50 → £100, notice 60 → 30 days.
- **The laptop and camera are now over the limit and not specified (£4,598.00).**
- Unspecified valuables (£5,626.99) are now above the valuables limit.
- Renews **2027-02-01**; refresh suggested from **2027-01-25**.

## 7. Judgement calls, gaps and pending items

- **T13 wording.** innovation.md's T13 says "no saved inventory" but also expects ✓ inventory matches. T13 is built *with* the 23 Oct inventory. The no-inventory behaviour (everything shows as +) is documented in room-recall.md and not separately scored.
- **T14 room.** T14 uses a study, not the living room, so the comparison is clean. The study TV is matched "by type only: check it is the same one".
- **Old test numbers.** The previous T13–T15 are now T20–T22. validation.md, test-plan.md and the run-sheet are updated.
- **Stand-in GPS.** Fixture GPS uses two public places (a city square and a harbour) as "home" and "holiday". One generated scene shows an adult from behind with no face; this is disclosed in disclosures.md.
- **Gallery and PDF are stale.** They still use v2.0.0 wording and numbers. To update them:
  - "Last photographed" becomes "Last photo date (camera)";
  - "✕ No proof" becomes "✕ No value proof";
  - "items proven" becomes "items with both proofs";
  - 5 prompts becomes up to 6;
  - "Crime ref ____" becomes "[you add]";
  - gallery-2's folder `Claim-2026-10-29` should be `Claim-2026-10-28` (the Skill names folders by incident start date).
- **Word count.** SKILL.md is 4,752 words, against the ~4,500 project target. The kit's 500-line standard is met (244 lines).
- **Pending NAS validation:**
  - GPS in meta, and its field names;
  - scene search for room words;
  - vision recall of background objects;
  - whether the smart album fills itself;
  - reconcile output on two policies;
  - prompt counts as UGOS shows them;
  - snapshot export;
  - `cpmv dst` as a file path;
  - album visibility;
  - the app path for emailing a file;
  - timing and image-check cost.
