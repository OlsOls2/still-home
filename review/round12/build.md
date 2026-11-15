# Round 12 · Integration and build, Still Home v3.0.0 (7 Nov 2026)

## Result
- Checker on the source and on the unzipped Skill ZIP: **static-pass, 0 errors / 0 warnings / 0 info**. SKILL.md is **2,999 words**.
- `review/round12/verify_catalog.py` (a copy of the round 8 script): 33 capability-map actions, 38 delegate lines in 16 files, **problems: none**. The info list holds plain English words only (run, start, category, timeline).
- Scorer, full pipeline from scratch (`rm -rf out tests`, then generate.py, make_photos.py, make_fixtures.py and `score.py all`): **38 fixtures. 19 of 19 perfect fixtures pass (192 checks) and 19 of 19 flawed fixtures are caught. 384 checks in all. Exit code 0.** `out/` is byte-identical to before. The scorer also ran clean from a fresh unzip of the repo ZIP.
- validation.md scorer line: "19 perfect fixtures pass, 19 flawed caught, 384 checks (192 on perfect fixtures)", with T23 to T28 mapped to the 14 transcripts.

## Conflicts resolved (task 1)
1. **Default folder.** An unlabelled home keeps `[home folder]/HomeInventory`, and its claims go in `HomeInventory/Claims`. A labelled home uses `Still Home/[label]/Claims`.
   - Updated: homes.md, SKILL.md, claim-pack-layout.md, changelog.md, conversation.md and validation T9.
   - The pack folder is named by the incident start, as claim-pack-layout already said and as gallery-3 shows: `HomeInventory/Claims/Claim-2026-10-28`. The fixtures used to name it by the prepared date (10-29). The pack is still dated 2026-10-29.
2. **First-proof policy.** The opt-out is used everywhere.
   - The opening names the policy file and says "say 'skip policy' if you'd rather I didn't".
   - T24 is rewritten to match.
   - The first-proof and probe fixtures now include the opening and Step 0's ls and find calls.
   - FP1 checks the question inside the opening. FP5 also requires the opt-out.
3. **Fast lane.** The fixture now matches conversation.md: the first-hours checklist, the per-item proof lines and the "7 proof files stay where they are" sentence.
   - conversation.md: "named on your policy as a specified item" became "named in your schedule as a specified item", so the word "policy" doesn't appear before the pack (FL4).
4. **T9 claim fixtures.**
   - 01-claim-letter's Camera line now reads "cameras not reviewed in this pack".
   - 03-incident-record reads "Camera events: not reviewed in this pack", then the serial list.
   - The events moved to a new `04-camera-events`, saved after the pack.
   - score.py: 04 is allowed in a theft pack, C7 now reads from 04, and there is a new check, **C23** (+8 checks). A mutation that puts the events back into 03 is caught.
   - claim-pack-layout.md's cover template and Camera rule were fixed to match, because the letter is never rewritten.
5. **Probe.** SKILL.md's delegation is renumbered to probe.md's order. It keeps a `health` call as "0", because the Step 1 indexing fallback needs it; probe.md now mentions it. The fixture now has 6 calls (the limit is 8).

## Copy, PDF, images, docs
- **About.** Filled in "19 of 19 … 19 of 19 … (384 checks)" in about-short.md, about.md and repo/proposal/devpost-about.md (identical), and rebuilt about.json. New file: `out/about-short-upload.md`, which has no "Why I care" section. The OLLY placeholder is kept in the other files.
- **PDF Q8** is accurate (checker 0/0, and no word count is stated). Every PDF number was checked against the headline numbers. **Not rebuilt.**
- **captions.txt.** The file names were already the final ones and the header line was updated. Each caption's numbers were checked by eye against its image, and all match. gallery-3 also shows `Claims / Claim-2026-10-28`.
- **Repo.**
  - README rewritten for v3.0.0. The old README is in backup/README-pre.md.
  - repo/images: the 5 new PNGs plus captions.txt. The 4 old gallery PNGs and mkimg_v3.py were removed (backup in backup/repo-images-pre/).
  - test-plan.md now has the 3 core tests from PDF Q9, plus "save prompt".
  - run-sheet.md: v3.0.0, a T23/T24 row at 09:20, and T25 through T28 tags.
- **Stale strings left on purpose:** "approval" in references, where it is the catalog's technical term (user copy says "save prompt"), and v2.3.0 inside changelog.md.

## Builds
- The mirror `./home-inventory-claim-pack` was replaced with `cp -a`. `diff -r` is clean.
- Skill ZIP: `review/round12/build_zip_v300.py`, with a fixed timestamp of 2026-11-07 12:00. Unzipping it and diffing against the source shows no differences, and the checker gives 0/0/0.
- The repo ZIP and test-day ZIP were built with `review/round12/build_repo_zips_v300.py`, based on the v2.3.0 archives in `review/round12/backup/`.
  - Repo ZIP: 151 files, the same set as `repo/` without out/ and __pycache__, byte-equal.
  - Test-day ZIP: 145 entries. It has no expected.json, photo-key.json, headline-numbers.json or scorer. Its UPLOAD-ORDER comes from `review/round12/UPLOAD-ORDER-v3.0.0.txt`.

## sha256
```
d7e398003cc0c3a7cbb42230100325313dee06694b3a3e98b5a11d1e4979b0bc  home-inventory-claim-pack.zip (= out/, repo/dist/)
217229cc4f610ba62c5a1c1528ec0a6c78d5d2368c437b7882b9ed5b2aa7945e  home-inventory-claim-pack-repo.zip
9e28458def6aa218fb1d3da056765a505e05404e3204ff2c728f922119b6ca2a  test-day-nas-files.zip
1332d18565d5d10a64f07f454294e4cb0e814d3e450af780f5eeba5cb6d6e574  home-inventory-claim-pack-proposal.pdf (= out/, repo/proposal/; unchanged)
c31d3ff6b40fe166035ae6806274f34d196bf333fc4b5150b02718eb99330ff5  out/about.md (= repo/proposal/devpost-about.md)
ae30b95882656a1dfd59b4fd4be04921930eeab409be7ae649e7f1881891eda0  out/about-short.md
4691ba607cf438c9ca95728ef1190ef242a11191fba07e15ba8d66083ae0f6c4  out/about-short-upload.md
dc678dea3059fe48cf78414faa425c840b876fa5e7600881b4c3788cd94d39bc  out/about.json
b0dabde70375db5502abc5702a6517c98f4552797653b1f8a5aa33cdcc4a2ef2  out/captions.txt
2ee9ca863f51729f5511416ede03207361e10deb7c42aef7782dd454ee360f39  SKILL.md
81ffb70c919e050267ebb838b0266670654c29832c72feef1f0124ebdf962e8e  score-results.txt
```

## Open
- `repo/round2/demo-video-script.md` has not been re-checked line by line against the final conversation.md. copy.md flagged this.
- The OLLY "Why I care" placeholder is still to be written by Olly.
