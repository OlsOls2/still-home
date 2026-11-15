# Build report: Home Inventory Claim Pack v2.2.1

Built 5 Nov 2026 from `review/round5/rejudge-v2.2.md`. **Nothing has run on a NAS.** Every "pass" here comes from the official static checker, the catalog-check script and the local scorer running on synthetic fixtures.

**Option chosen: A (laptop data).** I gave the stolen laptop a real seen-at-home history. None of the protected headline numbers changed: 12 items, 10 receipts, £12,584.92, 83%, 7 files, 12 prompts, £6,458.99 and 7/7 unchanged are all the same. The 30 fingerprints are also unchanged. I diffed `headline-numbers.json` against the v2.2 file: the only differences are added keys, the `_note` version and the `core_inventory` description string. So the "One household · synthetic test data" banner stays, because all three page-1 cards now come from the T1–T9 library.

## 1. Outputs and hashes

| Item | Path | sha256 |
|---|---|---|
| Skill ZIP (3 byte-identical copies) | `./home-inventory-claim-pack.zip`, `out/…`, `repo/dist/…` | `0ee4afe1098a6f09e0663a64c5df269a27cae31b3c17456caff9f466ac4f9757` |

- **Skill ZIP:** md5 `88248e29…`, 66,625 bytes, 15 entries. Fixed timestamps (2026-11-05 17:00). Rebuild with `review/round5/build_zip_v221.py`; a rebuild has been verified byte-identical.

| Item | Path | sha256 |
|---|---|---|
| Proposal PDF (3 identical copies) | `./`, `out/`, `repo/proposal/` | `44a70a8dfdd6e51be82214f79fc11d7eb8201e70a9abff198da2c9da77458dca` |
| Repo ZIP | `./home-inventory-claim-pack-repo.zip` | `dc4e364e4eec44b3ae1d963eac2b78c66b1e60b06c4f438565e3ce4298be7b2e` |
| Test-day bundle | `./test-day-nas-files.zip` | `2bfe1b9295a7a47b40620ed30fcedd11f5a5583844678fb07b9c4526cb795ab1` |

- **Repo ZIP:** 188 entries in the v2.2 order, md5 `b53ec145…`, 9,265,446 bytes. Unzipped, it equals `repo/` (excluding `synthetic-library/out/` and `__pycache__`).
- **Test-day bundle:** 145 entries (was 135; adds IMG_0022–IMG_0031 under `nas-home/Photos/Home`), md5 `090fc1b8…`. It holds no answer keys. Every folder equals the library `out/`. The new `UPLOAD-ORDER.txt` is kept at `review/round5/UPLOAD-ORDER-v2.2.1.txt`.
- **Rebuilding both ZIPs:** `review/round5/build_repo_zips_v221.py`. It keeps the entry order and attributes, and keeps the old timestamp for unchanged files; changed or new files get 2026-11-05 18:00. Two runs give identical bytes.

### Backup (`review/round5/backup-v2.2/`)

**Backup gap.** My first backup command failed partway: `rsync` is not installed. So the v2.2 PDF sources and ZIPs were not copied before I started editing. I recovered them as follows:
- **Skill source** (`skill-source/`): copied before any edits.
- **Synthetic library** (`synthetic-library/`): a regeneration I checked was byte-identical to the original.
- **PDF sources** (`pdf/answers_v2.py`, `pdf/mkpdf_v2.py`, `pdf/answers-v2.txt`, `pdf/devpost-about.md`, `pdf/home-inventory-claim-pack-proposal.pdf`, sha 476d611e…): taken from the untouched v2.2 repo ZIP.
- **v2.2 ZIPs:** the repo and test-day ZIPs are untouched originals. The Skill ZIP (sha 2a50f6f7…), the PDF (8b3057…) and `about-short.md` come from `snapshot-v2.2/`.
- **Also backed up:** test-plan, run-sheet and README.

The root PDF and the snapshot PDF had different hashes (8b30… and 476d…). Both are kept. `out/about.md` and `out/about.json` were not backed up; the only change in each was 112 → 114.

## 2. Synthetic data (item 1)

- **`make_photos.py`:** writes `out/nas/Photos/Home/IMG_0022–IMG_0031`, ten everyday photos of the laptop on its desk at home, with a home GPS position.
  - Dates: 2025-11-16, 2025-12-21, 2026-01-11, 2026-02-22, 2026-05-10, 06-14, 07-26, 08-23, 09-20, 10-18.
  - Together with the existing evidence photos (2026-03-14), the laptop is seen at home in **11 of 12 months, Nov 2025–Oct 2026**.
  - **The missing month is April 2026** everywhere: data, fixtures, PDF strip, SKILL example and test docs.
  - The photos use their own RNG and run after everything else, so all existing photos stay byte-identical (verified by hash).
  - They are listed under a new `home_sightings` key in `photo-key.json`, not under `photos`. So they are not proof files: they are never fingerprinted or copied into a pack, which keeps the 30 fingerprints and the 7 files/12 prompts.
- **`generate.py`:** `expected.json` gains `expected_burglary_T9` (items, letter total 6,458.99 = 2,199.00 + 3,950.00 + 309.99, and the seen-at-home answer key). Asserts check these against the receipt prices, which I verified: r01 laptop 2,199.00, r04 watch 3,950.00, r09 console 309.99. Only `expected.json` changed.
- **`make_fixtures.py`:**
  - The timeline and "Last photo date" now count the sightings, and only photos before the incident in claims.
  - Every claim item block gets a line: `Seen at home: 11 of the 12 months before the loss · not seen in April 2026 · last at home 2026-10-18`. For the wristwatch, `0 of the 12 … last at home 2023-01-03`. For the console, `1 of 12`.
  - The inventory line names the missing months when 1 to 3 are missing.
  - The flawed burglary now also counts April as seen (12 of 12).
  - Asserts tie the T9 numbers to `expected.json`.
  - `headline-numbers.json` gains `seen_at_home_before_loss`, `letter_total_parts_gbp`, `seen_at_home_window` and `library.laptop_everyday_photos_at_home_not_proof_files: 10`.
- **`score.py`:** two new checks.
  - **T5 laptop seen at home:** 11 of 12, with April named.
  - **C19 seen at home before the loss (T9):** laptop 11 with April, watch 0, console 1, each with its last date.
- **Result:** **perfect 11/11 pass (114 checks; was 112). Flawed 11/11 caught** (47 failed checks; was 46). C19 catches the flawed burglary. The full output is in `score-results.txt`.

## 3. PDF (item 2)

- **Centre card:** "STILL AT HOME · 11 of 12 · months the stolen laptop was photographed at home". The strip N–O has April empty, and the note reads "Nov 2025 – Oct 2026 · no April photo".
- **Data-flows declaration:** now opens "The Skill itself calls no outside service. It delegates to the NAS's registered experts…"
- **Q7:** "UGOS asks before each write; I tell you the count first."
- **Version:** v2.2.1 in the header meta and in Q8.
- **Q8 scorer figure:** now 114/114. The PDF previously said 112/112, so it was updated to the real count.
- **Word count:** answers are **440 whitespace / 479 strict** (was 441/480). "once per saved file" became "before each write", one word shorter. The footer prints the counts automatically. `mkpdf_v2.py` now asserts ≤441 and ≤480.
- **Visual check:** both pages viewed at 90 dpi and the story row at 200 dpi. No overflow, clipping or bad wrap. The layout is the same as v2.2.
- **Not done:** Q9 Core 2 still reads "7 files, all unchanged; 12 save prompts announced first; letter £6,458.99". Adding "laptop seen at home 11 of 12" costs 4 words and would break the 441/480 budget, and this item wasn't in the assignment.

## 4. Skill ZIP (item 3), v2.2.1

- **SKILL.md:**
  - Step 1 parent: photo groups of the same object on different dates become one item, and the extra sessions are sightings.
  - Step 11: for claimed items from the inventory, re-run Step 2b so the count ends at the loss.
  - Version line is 2.2.1.
  - Size: 33,797 bytes (+1.7%). Description is still 919 characters. 32 delegate lines, unchanged. No new delegations.
- **conversation.md:**
  - Example is now "14-inch laptop: seen at home in 11 of the last 12 months; not seen in April. Last at home 18 Oct 2026."
  - New weak-proof line in the incident progress: a claimed item with 0 of 12 is named as the weakest proof ("for your most valuable item here" when it is the costliest). It notes when the item is named on the policy as a specified item, and suggests a card statement, an earlier photo with the box or a valuation. The wristwatch example is included.
- **claim-pack-layout.md:** "Seen at home" line in the item block, plus its rule. 0 of 12 is written as it is; advice stays in chat.
- **possession-timeline.md:**
  - New section "Everyday photos are sightings, not proof files".
  - The saved line names missing months when 1 to 3 are missing.
  - Incident mode covers the Seen-at-home line and the 0-of-12 rule.
- **inventory-record.md and edge-cases.md:**
  - Same-object rule; "May be two items" when the photos could show two objects.
  - Edge case for a claimed item with no photo at home in 12 months.
- **capability-map.md:** the smart-album row records the catalog oddity. In create-album-condition, `ocr-contains` carries the enum image/video/folder/oexe, verified in the catalog; that enum is copied across every object parameter of that action from `file-type`. If TOTAL is rejected, the optional album is skipped with a one-line notice, there is one fewer prompt, and the text searches still run. This is now a test-day check.
- **validation.md:**
  - Library text covers IMG_0022–0031.
  - T5 adds laptop 11 of 12 (April) and still one row. T6 adds "everyday photos not fingerprinted".
  - T9 adds `letter total 6,458.99 GBP (laptop 2,199.00 + wristwatch 3,950.00 + console 309.99)`, the laptop/watch/console seen-at-home lines and the chat weak-proof line.
  - New line: "Scorer: 11 perfect fixtures pass (114 checks); 11 flawed fixtures caught (each fails at least one check)."
  - Note on test-day clock drift: 10 of 12 in November.
  - Pending list adds test-day check #2 (TOTAL) and same-object grouping.
- **disclosures.md:** the data-flow line said "uploads nothing", which repeated the PDF inconsistency. It now reads "The Skill itself calls no outside service…".
- **changelog.md:** new 2.2.1 entry. The 2.2.0 entry's "not seen in March" became "not seen in [month]", so no wrong month is left anywhere in the package.

## 5. Docs (item 4 and repo)

- **`out/about-short.md` Testing line:** "Synthetic library and scorer: 11 perfect fixtures pass (114 checks); 11 flawed ones are caught. NAS behaviour is pending test day." The brief said 112; it is 114 because of the two added checks.
- **`out/about.md`, `out/about.json`, `repo/proposal/devpost-about.md`:** 112 → 114.
- **Repo docs:**
  - README: v2.2.1 and the laptop photos.
  - test-plan: v2.2.1; Core 2, T5, T6 and T9 criteria; Photos/Home row.
  - run-sheet: v2.2.1; check #2 in the smoke test.
  - demo-video-script header: v2.2.1.
  - UPLOAD-ORDER: v2.2.1, the laptop photos, check #2 and the November 10-of-12 note.

## 6. Checks

| Check | Result |
|---|---|
| `check-skill.mjs` on source, mirror and unzipped ZIP | static-pass, **0 / 0 / 0**, 13 files, SKILL.md sha `5f04bbaeec98bba5…` |
| `verify_catalog.py` on all three | 33 actions, 38 action words in delegations, **problems: none** |
| `score.py all` | **11/11 perfect pass (114 checks); 11/11 flawed caught**; expected outcome YES |
| Mirror and ZIP identity | `diff -r` clean between source and `home-inventory-claim-pack/`, and between source and the unzipped ZIP; all three ZIPs share one sha |

## 7. Open items for the lead

1. **T14 contradiction (existing, not changed).** T14 (Room Recall, study, same burglary window) lists the laptop as "still there". T9 says the laptop was stolen. The fixtures treat them as separate test scenarios on one library, and the PDF cites only T9 and T13. A judge reading the fixtures closely could notice. Fixing it means changing a different laptop or the T14 scene and its scorer check.
2. **Gallery and video still show the red bike.** `mkimg_v3.py` gallery-3, `out/captions.txt`, `out/about.md` line 56 and the demo video script all use the red-bike timeline. That library is still correct for T16–T18, but it is no longer the PDF story. None of these are in the Skill ZIP.
3. **`out/p0.png`, `p1.png`, `pv-*.png`** are still v2.1 previews; I did not touch them.
4. **Test-day drift:** in November, the laptop shows 10 of 12 (no November photo). This is noted in validation, UPLOAD-ORDER and the run-sheet.
5. **No scheduled tasks were created.**
