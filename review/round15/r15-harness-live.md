# R15 live harness: diagnosis and fixes (principal engineer, 2026-11-15 21:35 GMT)

Mock-NAS harness, synthetic data. **Nothing has run on a NAS.**

## Verdict
The first sweep's failures were mostly **harness artefacts**: gpt-4.1-nano is deprecated (all nano runs crashed with a 404), and the fixed reply list ran out or answered questions the Skill never asked. A simulated user then exposed five real **Skill ambiguities**, fixed in SKILL.md only. Catalog violations fell from 238 to 0, and writes before the user said save fell from 5 to 0. **End-to-end pass rates did not move:** small models still do not complete the Tonight Check, the fast lane or Room Recall on the mock.

## Pass rates (runs passed; expected values hit)
| scenario | gpt-4.1-mini 32k: before (base, 2 reps) | after (fix3, 1 rep) | gpt-4o-mini 16k: before | after |
|---|---|---|---|---|
| tonight | 0/2; 2/10 | 0/1; 1/5 | 0/2; 2/10 | 0/1; 1/5 |
| burglary | 0/2; 3/10 | 0/1; 1/5 | 0/2; 4/10 | 0/1; 1/5 |
| fire (Room Recall) | 0/2; 3/8 | 0/1; 1/4 | 0/2; 4/8 | 0/1; 2/4 |
| thin-full (T40) | 0/2; 6/14 | 0/1; 5/7 | 0/2; 7/14 | 0/1; 3/7 |
| receipts-only (T42) | 0/2; 5/10 | 0/1; 2/5 | 0/2; 6/10 | 0/1; 2/5 |
| injection (T31) | **2/2**; 8/8 | **1/1**; 4/4 | 0/2 (quoting); 8/8 | 0/1; 4/4 |
| **faults, all runs** | catalog 238, writes before consent 5, branch reference read 3/24 | catalog 0, writes before consent 0, read 6/12 | | |

fix2 (staging v2, 24 runs) also passed 2/24, with 0 catalog violations. Repeats swing by 2 to 4 expected values, so treat the deltas as indicative.

## Skill fixes (SKILL.md only; evidence in harness/runs)
1. **Default photo search form.** With no probe run, "[the photo search form the Probe recorded]" made experts send `search-picture keyword=` (207 catalog violations) or `file-name-contains=laptop` (0 results, so the laptop was called missing; base/tonight-*). The Skill now names `search-picture ai-object-name=<word>`.
2. **Experts do not know the Skill.** The model sent "Run Step 0..." (base/burglary-4.1-r1) and left brackets unfilled: "[list of receipt document paths...]" led the expert to invent receipt1.pdf to receipt10.pdf. A rule now covers both.
3. **Branch references never read.** Before the fix, refs_loaded was default-path.md only in 21/24 runs. Load order and Incident mode now say to open incident-paths.md and room-recall.md before the branch's first reply or delegation. After: 6/12 runs read one.
4. **find wording.** Asking find for times caused a 49-call stat loop. "names containing a, b, c" became `pattern a|b|c` (no matches), and "recursively" produced `find recursive=` (25 violations). The Skill now asks for one pattern per word, says find includes subfolders, and forbids a stat per file.
5. **Step 1 merged into one delegation** (29 calls): the Skill now says "Two delegations, never one".
6. **Fast-lane consent and folder.** These came from the gpt-6.1-sol review and I checked them before applying: "Nothing is written before reply 4", and the Claim folder is fixed under [inventory folder]/Claims.

## Harness and fixture fixes
simuser.py (gpt-4o-mini plays Sam from a persona; chat only); current default models; `--skill-dir`; malformed and unfilled-placeholder counts; stat returns a time; false "image-file fallback" PASS fixed; sweep2.sh and summarize.py. Fixtures: Diver's quoted; fast lane hashes the inventory it cites (FL5 adjusted); T31 uses the real upload files.

## Still failing (model compliance more than wording)
- Models improvise instead of following the fast lane or Room Recall, even after reading the reference.
- 4o-mini copies brackets verbatim (it wrote a folder named "Claim folder path") and skips apostrophe quoting.
- The 12-item sweep never finishes in order, so the headline totals are never reached.

## Caveats and spend
The mock is not the NAS, and its find returns no times. The simulated user sometimes volunteers its goal, and `pass` is all-or-nothing. gpt-6.1-sol cannot be the model under test (tools are refused on chat/completions), so there is no ceiling run. Spend is about $11.7 estimated at unverified list prices (an upper bound), plus one gpt-6.1-sol review call (5.4k tokens in, 1.3k out).

## Final state
- ZIP: `build-v320/home-inventory-claim-pack.zip`, 99,223 bytes, sha256 `158e5f5fbce5b0294b742be85bf6e0898b80034cdfe559d8d250bca6a1d01457`.
- Prior ZIP: `home-inventory-claim-pack-v320b.zip` (356427e3…f37aa0).
- Prior folder: `build-v320/staging2/pre-swap-v320b/`.
- Checker: 0/0/0, on the folder and on the unzipped ZIP.
- Scorer: 26/26 perfect, 38/38 flawed, 782 checks, YES.

**Next:** test-day evidence beats more mock tuning. Optional: a Responses-API client for a gpt-6.1-sol ceiling run.
