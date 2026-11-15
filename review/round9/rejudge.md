# Round 9 blind re-judge: Still Home (home-inventory-claim-pack v2.3.0)

Checked: PDF, Skill ZIP (checker 0/0/0), thumbnail, 4 gallery images, about-short (192 words), repo ZIP.

## Scores (/10)
| Judge | User Value | Innovation | Technical | NAS Fit & Validation | Total |
|---|---|---|---|---|---|
| J1 UGREEN PM | 8.5 | 8 | 8 | 7 | **31.5** |
| J2 Devpost "Most Creative" | 8 | 8.5 | 7.5 | 7 | **31** |
| J3 Skeptical UGOS engineer | 7.5 | 7.5 | 8 | 6 | **29** |

- J1: Clear problem that returns every renewal; Room Recall is the "wow".
- J2: The 12-month strip and Room Recall feel fresh.
- J3: Solid catalog work, but nothing has run on a NAS yet, so NAS Fit is capped.

## Inconsistencies (exact text)
1. **Laptop "last at home" date.** Gallery-1 row says `14-inch laptop 2026-03-14` (inventory saved 2026-10-23). The thumbnail says `Last seen at home · 18 Oct`, and gallery-3 says `last at home 2026-10-18`. A judge sees the same laptop with two "last at home" dates seven months apart.
2. **Gallery-3 mixes two disasters.** Its header is `Seen at home before the burglary` (3 stolen items, including the games console). Next to it, Room Recall says `from the year before the fire` and lists `Games console` under `On your list ✓`. That is the console that was stolen.
3. **Size of the capability claim.** The PDF Q6 table names 6 CLIs and about 21 actions, and leaves out `file-workflow`. About (long) and `capability-map.md` say `33 actions across seven UGOS CLIs`. The two don't contradict each other, but they look like they disagree.
4. All other headline numbers match everywhere.

## Repo ZIP (156 entries) vs README
Nothing important is missing:
- All 11 paths the README lists are present.
- `dist/home-inventory-claim-pack.zip`, the proposal PDF and all 5 images are byte-identical to the submitted files.
- A fresh unzip, then `generate.py → make_photos.py → make_fixtures.py → score.py all`, gives `Perfect 12/12 all pass (137 checks). Flawed caught: 12/12`.

Gaps:
- (a) `score.py all` run on its own fails (`out/expected.json` missing). The README order covers this, but the README doesn't say so.
- (b) Old helper scripts the README doesn't list: `proposal/answers.py`, `answers_v2.py`, `answers-v2.txt`, `mkpdf.py`, `wc_v2.py`, `images/mkimg.py`, `mkimg_v2.py`.
- (c) There is no LICENSE file.

## Top 5 fixes (ranked by expected gain)
1. **Gallery-1 laptop date (+0.5 Tech/UV across judges).** Change `2026-03-14` to `2026-10-18`. Or rename the column header `Item · last at home` to `Item · first proof photo`.
2. **Gallery-3 scenario split (+0.3–0.5).** Change the Room Recall subtitle to `Separate test: a fire in the living room · 4 photos from the year before`. Also move `Games console` out of `On your list`: replace it with `Sofa` or `Speaker`.
3. **NAS validation promise (+0.5 Fit, J3).** In PDF Q9, replace `Core 1, inventory:` with `On an iDX6011 Pro on testing day, each test passes only if it matches these numbers. Core 1, inventory:`. To stay ≤500 words, trim Q10 to `Needs clear, indexed photos; you confirm each match. Emailed receipts must be saved first. A stolen NAS leaves only off-site copies.`
4. **Capability scale (+0.3 Tech/Fit).** Add a caption above the Q6 table: `33 catalog actions across 7 CLIs (incl. file-workflow); main ones shown.`. In about-short, change `Every action is checked` to `All 33 actions across 7 UGOS CLIs are checked`.
5. **Repo tidy (+0.2 Tech, J3).**
   - Delete the stale helper scripts, or add the row `proposal/*.py, images/mkimg*.py | Scripts that built the PDF and images` to the README.
   - Add `Run the three generators before score.py; it reads out/ files they create.` under Rebuild.
   - Add a LICENSE file (MIT) and a README line `Licence: MIT`.
