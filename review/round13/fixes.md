# Round 13 · Final consistency fixes, Still Home v3.0.0 (7 Nov 2026)

These fixes respond to review/round13/judges.md ("Inconsistencies" 1–8). A backup of everything taken before the edits is in `review/round13/backup/pre-round13.tgz`.

## Result
- **Checker:** static-pass, 0 errors / 0 warnings / 0 info. It ran on the source and on the unzipped Skill ZIP (16 files). `verify_catalog.py`: 33 actions, 38 delegate lines, problems: none.
- **SKILL.md:** 2,999 words (`wc -w`). The description is 951 of 1,024 characters.
- **Scorer:** full pipeline from scratch (generate, make_photos, make_fixtures, `score.py all`).
  - 19 of 19 perfect fixtures pass (192 checks). 19 of 19 flawed fixtures are caught. 384 checks, exit 0.
  - `out/` is byte-identical to before. In `tests/`, only `tonight-check-perfect.md` and `tonight-check-flawed.md` changed: the new watch clause.
  - The same result came from a fresh unzip of the repo ZIP. Its out/ and tests/ are identical.
- **PDF:** strict combined count **490 / 490** (answers 436 + page-1 54; whitespace 467). Re-rendered and both pages checked by eye: still 2 pages, no overflow. Copied to `./`, `out/` and `repo/proposal/`. The previews (out/p0, p1, pv-1, pv-2.png) were refreshed.

## Changes
1. **Q9: two core tests and one edge case.**
   - PDF intro: "iDX6011 Pro: two core tests, one edge case; pass if these match."
   - Core 1, Tonight Check: laptop proof, no writes; £12,584.92, 10 of 12, Proof Score 83%.
   - Core 2, burglary fast lane: 4 replies + 4 save prompts (5 if the letter draft asks); letter £6,458.99; 7 files unchanged.
   - Edge, fire with no inventory: Room Recall from everyday photos: 5 items seen, 1 unsure; none added unticked.
   - To fit the cap I dropped "Testing day," and "then".
   - The 5 items are TV, console, guitar, soundbar and stand mixer, from photo-key IMG_0201–0204. The total line follows room-recall.md's "No inventory" template.
   - **validation.md:**
     - Added a mapping line: Core 1 = T23–T25 (then T1–T6), Core 2 = T9 + T27, Edge = T30.
     - Relabelled tests: T1 "Core 1, inventory sweep"; T9 "Core 2, burglary fast lane"; T10 "Burglary, no inventory" (no longer "Edge"); T24 and T25 "Core 1, …"; T27 "Core 2, fast-lane counts".
     - New row **T30 Edge, fire with no inventory**. It runs after T10 and before T7: upload the T13 scenes, run Room Recall and tick none, then delete IMG_0201–0206 before T1. Expected total: "Across 1 room: 5 items seen in your photos, 1 unsure. Tick the ones you lost."
     - T26's no-inventory variant now points to T30.
   - **test-plan.md:** Q9 heading and table rebuilt (Core 1, Core 2, Edge). T1, T9 and T10 relabelled. T13 no longer says "as Edge above" and its criteria are written out. T23–T29 and T30 rows added, plus results rows. The plan now reads "T1 to T30".
   - **run-sheet.md:** new 09:50 T30 row, with a deletion step and a check at 10:15. T13 at 16:15 now says "again". Header reads T1–T30.
   - **README:** "T1 to T30", plus the Q9 mapping.
   - **UPLOAD-ORDER:** new `review/round13/UPLOAD-ORDER-v3.0.0.txt` with the T30 steps and "(5 if the letter draft asks)".
   - **T30 is checked by hand.** The room scorer expects an "On your inventory" group, and test-plan.md says so. The scorer counts are unchanged.
2. **Watch already specified.**
   - Skill template and fixture in tonight-check.md and conversation.md: "2 items over your single-item limit and not specified (£4,598); your wristwatch is already specified." Rule added to tonight-check.md's table and inventory-record.md. validation.md T25 updated.
   - `make_fixtures.py` generates the clause from POL["specified_items"]. The scorer's TC2 regex still matches.
   - Updated in About (headline result and the Testing line), gallery 1 (a new sub-line under the ochre row), README, test-plan and the demo-video script.
   - The PDF never contained this line, so it was not changed.
3. **"No setup" → "no inventory needed".**
   - SKILL.md: the description and Goal item 2 (word count kept at 2,999).
   - room-recall.md, which notes that photo AI indexing must be on.
   - About (all 3 Markdown files and the JSON), README and gallery 2 (card title "No inventory needed"). No "no setup" is left anywhere.
4. **Gallery 4 renewal timing.** The subtitle now reads "New policy from 2026-02-01 · single-item limit, clause 4.2", followed by "Laptop and camera now over, not specified", and the bottom card reads "Next renewal 2027-02-01". The £5,626.99 sentence was dropped, because the PDF doesn't mention it. The watch note replaces it.
   - **Judgment call:** I did not use the suggested "New policy from 2027-02-01". The data says the current policy runs 2026-02-01 to 2027-01-31 and the £2,500 limit was 2025–26 (generate.py). 2027-02-01 is the next renewal.
5. **About files** (about-short.md, about-short-upload.md, about.md = devpost-about.md, and about.json rebuilt as `json.dumps(about.md)`):
   - Added "(5 if the letter draft asks)".
   - The checker line now reads "0 errors, 0 warnings", word for word as in the PDF.
   - about.md: the people-photo line now matches the Skill's "use or skip" question.
   - about.md: a Limits sentence names the two core tests and the edge case. It is not put under Testing, because T30 isn't scored.
6. **Gallery 2:** "Photos with people: you choose once to use or skip them; used ones only date things" now sits in the side card. The chat had no room for it.
- **Captions** (out/ and repo/images/) for galleries 2, 3 and 4 were updated. Every number in them is in its image.
- Galleries 1, 2 and 4 were re-rendered with mkimg_v5.py and checked by eye: no overflow or clipping. They were copied to repo/images.

## Builds
- Mirror: `./home-inventory-claim-pack` = `repo/skill/home-inventory-claim-pack` (`diff -r` clean).
- Skill ZIP: built with `review/round12/build_zip_v300.py`. The 3 copies are identical, and the unzipped contents equal the source.
- Repo ZIP: 151 files, equal byte for byte to repo/ (without out/ and __pycache__). Test-day ZIP: 145 entries, with no answer key or scorer. Both were built with `review/round13/build_repo_zips_v300.py`, the round 12 script with the round 13 UPLOAD-ORDER.

## sha256
```
4df834ef4ade6322e39c1b33d4ea06f51d454bd7f4d7de33c597d763a4e77005  home-inventory-claim-pack.zip (= out/, repo/dist/)
c29010a985986d98eb1e2dc408d21ec4c17a37b191e0c14587b41cc4df5cac14  home-inventory-claim-pack-repo.zip
a50570f631e8b7e4317ca3faf2648cb08c57c80cc2cf0df99b6d33edb0ecc991  test-day-nas-files.zip
f59b1be446ed4480b158bfd9b5accd2f0d549aec3315a76fd3dcc93e34b6dfa2  home-inventory-claim-pack-proposal.pdf (= out/, repo/proposal/)
80441405d619d8810c1a735011025153b3e23d6bf5997fb26885c9820e1c6e1d  out/about.md (= repo/proposal/devpost-about.md)
516c177c8d3b0909475ef363a05eaf9aec64fdd6d1f37a7c7a568a5eb1e3a6f9  out/about-short.md
7a20a9dc58af5be4a4129bf45afcb350068c5732594045da3a58ef4b3845b216  out/about-short-upload.md
47c3d56484eaa97833caaa0202838cdc324a31390723135efc4698cf6e84d24e  out/about.json
d1587a4af82c83afd5227447bc8f378bd2a23cb42dd96bedf4d62d084d6bb585  out/captions.txt
6022859efd1684cee1faa5504ad88ee83356a6fa30627094055120bd7bb37625  repo/images/captions.txt
1c02d1d600af024c357c4435b314b8bdc7c4449652eaedbb96642b7c534f5014  img/gallery-1-tonight-check.png (= repo/images/)
a0266d59c82d339eed26808a104e11e93f48d7f4b579fb55e355372c844b5cfe  img/gallery-2-room-recall.png (= repo/images/)
6eec8c9a795bfff62890f0674acd732700c159d453c7eb9d161c4d4cac4497a3  img/gallery-4-seen-at-home-renewal.png (= repo/images/)
22940a56f5a295fc6a4b2aaa2c8279473312ab5b139ccf3d8306a0910f43a776  SKILL.md
323ba281f3024b28fb1793e578998a215f70a25edf96a1bd7c1cbbdb65cba382  references/validation.md
29c1fe5271e4bf05743ab2fb16370a667db09dedf71a4577ff4b401119769ee1  repo/round2/synthetic-library/headline-numbers.json
81ffb70c919e050267ebb838b0266670654c29832c72feef1f0124ebdf962e8e  score-results.txt (unchanged)
```

## Open
- The PDF story card still reads "+ 4 save prompts, burglary" with no qualifier. Q9 carries "(5 if…)", and the cap is at 490/490.
- The OLLY "Why I care" placeholder is still unwritten.
- demo-video-script.md has had a line-by-line check only for the watch line.
- The README checker line keeps "0 errors, 0 warnings, 0 info". It is not About copy.
