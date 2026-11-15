# Build report: council round 6, Still Home: Home Inventory Claim Pack v2.2.2

Built 5 Nov 2026 in `/workspace/work/ugreen`. Nothing here has run on a NAS. Every "pass" comes from the official static checker, `verify_catalog.py` and the local scorer, all run on synthetic data.

**Version.** The Skill ZIP content changed (`validation.md`, `changelog.md`, `inventory-record.md`, `SKILL.md`), so the version is now **2.2.2** everywhere it is shown: SKILL.md version line, changelog, PDF header meta and Q8, README, test-plan, run-sheet, demo script, captions header, `headline-numbers.json` `_note` and UPLOAD-ORDER.

**Protected numbers.** None changed: 12 items, 10 receipts, £12,584.92, 83%, 30 fingerprints, 7 files, 12 prompts, £6,458.99, 7/7 unchanged, and laptop 11 of 12 with April missing. I diffed `headline-numbers.json` against the backup. The only changes are under `room_recall/burglary_study` and the `_note` version.

## Backup
Everything was backed up to `review/round6/backup/` before any edit:
- `repo/`, `out/`, `img/`
- the Skill mirror (`skill-mirror/`)
- the root ZIPs and PDF
- `mkimg*.py`, `mkpdf.py`, `answers.py`
- `UPLOAD-ORDER-v2.2.1.txt`
- `SHA256SUMS-before.txt`

Before I started, the mirror was identical to `repo/skill/`.

## Final hashes (sha256)

| Item | Path(s) | sha256 |
|---|---|---|
| Skill ZIP, 3 byte-identical copies | `./home-inventory-claim-pack.zip`, `out/…`, `repo/dist/…` | `488260f2233bd6119e7744ab52eb86e3da758166c9b56e9366d036fe5570979d` |
| Proposal PDF, 3 identical copies | `./`, `out/`, `repo/proposal/` | `f4268289ba18e7c1079bd6decc64f1e2368f02bb40d19d41393e51daaf80258f` |
| Repo ZIP | `./home-inventory-claim-pack-repo.zip` | `dbb55cb7d7930f6fd97ed0f23f6c7ed7daa0a69706202132033c49baea058fd8` |
| Test-day bundle | `./test-day-nas-files.zip` | `bc2d5981616cb375f83b9b537719e41258d706f7d1cce53602634895411e4ac4` |
| thumbnail | `img/thumbnail.png` = `repo/images/` | `2800a43d…259d7e` |
| gallery-1 | `img/gallery-1-inventory.png` | `ce2d6a0f…7cead` |
| gallery-2 | `img/gallery-2-claim-pack.png` | `b884713f…e24ba` |
| gallery-3 | `img/gallery-3-still-at-home-room-recall.png` | `d4ca807b…57cc0` |
| gallery-4 | `img/gallery-4-renewal-watch.png` | `0dd15211…ae98c` (unchanged, byte-identical) |
| Captions | `out/captions.txt` | `adab877c…f7143` |

**Skill ZIP**
- 66,906 bytes, 15 entries, md5 `e50ae58a…`.
- Fixed timestamp 2026-11-05 19:00.
- Rebuild with `review/round6/build_zip_v222.py <skill dir> <out zip>`. Building from the source and from the mirror gives the same bytes. Unzipped, it equals `repo/skill/`.

**Repo ZIP**
- 188 entries, md5 `20c5bcb1…`, 9,273,549 bytes.
- 28 entries changed, all expected: README, dist, images, proposal, synthetic library, T14 fixtures, test docs, and 4 Skill files.
- Unzipped, it equals `repo/` (excluding `out/` and `__pycache__`).

**Test-day bundle**
- 145 entries, md5 `4d116cb7…`.
- Only `UPLOAD-ORDER.txt` and `upload-for-T14/Photos/Home/IMG_0208.jpg` changed.
- No answer keys inside.

**Rebuilding the repo and test-day ZIPs:** `review/round6/build_repo_zips_v222.py`. It keeps the entry order and attributes of the v2.2.1 archives and keeps old timestamps for unchanged files. Two runs gave identical bytes.

## 1. Display title "Still Home: Home Inventory Claim Pack"

The Skill name `home-inventory-claim-pack` and the ZIP filenames are unchanged.

**PDF**
- Edited in `repo/proposal/answers_v2.py`: `TITLE`, version in the meta line and Q8.
- Edited in `repo/proposal/mkpdf_v2.py`: the footer and the PDF metadata title now use `TITLE` ("Still Home: Home Inventory Claim Pack · Round 1 Proposal"), and the `answers-v2.txt` header too.
- The header title is 138 mm wide at 21 pt, inside the 178 mm column.
- **Word count: 440 whitespace / 479 strict.** This is unchanged, because the title is not a counted answer. I checked it by re-running the counter. The asserts are still ≤441 and ≤480.
- Both pages viewed at 90 dpi and the header band at 200 dpi: no overflow, clipping or wrap problems. The layout is the same as v2.2.1.

**Other files**
- `repo/README.md`: H1 is now "Still Home: Home Inventory Claim Pack", with "(Skill name `home-inventory-claim-pack`)" added. Also v2.2.2, and a note on the T14 scenes.
- `repo/round2/demo-video-script.md`: lower third in shot 2, its narration ("Still Home, the Home Inventory Claim Pack: …"), and the close card in shot 12. Header v2.2.2.
- `out/about.md`, `out/about.json` (same JSON format, only that string changed) and `repo/proposal/devpost-about.md`: "**Still Home: Home Inventory Claim Pack** is a Skill…". `about.md` still equals `devpost-about.md`.
- `out/about-short.md`: left unchanged, as instructed.

## 2. Gallery and thumbnail (`mkimg_v3.py`, root copy = `repo/images/`)

**Gallery 3**
- Title: "Still at home before the loss, and what you never listed".
- **Left panel: "Seen at home before the burglary · The 3 stolen items · Nov 2025 to Oct 2026"**. It uses the household T9 data from `headline-numbers.json`, and asserts guard it:
  - **14-inch laptop:** "Seen at home: 11 of 12", strip with April empty, "Not seen in April 2026 · last at home 2026-10-18".
  - **Games console:** 1 of 12 (Sep), last at home 2026-09-27.
  - **Wristwatch:** 0 of 12, in amber: "Weakest proof · last at home 2023-01-03".
- The legend is word-first ("at home ■", "no photo –"). "Positions are never saved." is kept.
- **Right panel: Room Recall.**
  - "4 photos checked, from the year before the fire".
  - "On your list ✓": 55in TV, Games console, Electric guitar.
  - "2 items you never listed +": Soundbar (seen Dec 2025 to Jul 2026) and Stand mixer (seen May 2026), each with a "tick" box.
  - "Unsure ?  small device, shown, never added".
  - Exclusions on one line.
  - "Nothing is added without your tick".
- The "Illustrative mock-up · synthetic data · not a NAS screenshot" badge is kept.

**Thumbnail**
- "Still Home" at 146 px, then "Proof your valuables were still at home, for insurance claims." at 66 px.
- Below that: "Home Inventory Claim Pack" and "UGREEN AI NAS Skill · policy limits checked".
- Claim-pack card is word-first, with the label on the left and the symbol on the right. "Last seen: at home · 18 Oct" now matches the laptop's last date.
- Checked at 300×200: the title and promise are legible.

**Galleries 1 and 2 (cheap word-first fix)**
- Gallery 1: "Matched ✓", "Over limit !", "Check ?", "No value proof ✕". Policy lines now start "Limit:", as in conversation.md. Last line: "+ 6 more items, each Matched ✓ with a receipt".
- Gallery 2: "Verified ✓" and "Copied and checked ✓".

**Gallery 4:** not affected; it rebuilt byte-identical.

**Checks:** the generator's checks report no overflow, orphan words or text under 26 px. Every text/background contrast pair is ≥4.5:1. I viewed all five images and fixed what I found: the thumbnail title touched the card, an orphan "2023-01-03", and a two-word wrap in "the fire.".

**Captions (`out/captions.txt`)**: every caption is ≤140 characters and ends with "Synthetic data.". The header now reads Still Home / v2.2.2:

```
thumbnail.png (125)
Still Home: proof your valuables were still at home, for insurance claims, with your policy's limits checked. Synthetic data.
gallery-1-inventory.png (102)
Found before any loss: £4,598 of kit over the £1,500 single-item limit, not specified. Synthetic data.
gallery-2-claim-pack.png (118)
"We were burgled last night": 3 items, £6,458.99, 7 evidence files, all unchanged since the inventory. Synthetic data.
gallery-3-still-at-home-room-recall.png (115)
The stolen laptop was seen at home 11 of 12 months, and Room Recall finds 2 items you never listed. Synthetic data.
gallery-4-renewal-watch.png (122)
Renewal Watch: the single-item limit fell from £2,500 to £1,500, so the laptop and camera are now over it. Synthetic data.
```

## 3. T14 contradiction fixed

**Chosen fix.** The T14 "after" photo now agrees with T9. Before the burglary the study shows the TV, console and laptop (IMG_0207, 2026-09-13). After it (IMG_0208, 2026-10-29), the laptop and console are gone and **the TV is still there**. The candidates (console, laptop) are exactly the study items in the T9 claim. The watch was never in the study.

I considered removing only the laptop, but then the TV would also be "gone" while T9 doesn't claim it, which is a new contradiction.

**Image**
- `photos-base/scenes/rr0208.jpg`: the TV area was composited back from rr0207 (the two shots are pixel-aligned there).
- The laptop was then removed with an AI image edit. Working files are in `review/round6/img-work/`.
- I checked the result by eye: bare desk, open drawer, papers on the floor, TV on the wall, no people and no text.

**Library changes**
- `make_photos.py`: IMG_0208 objects changed from `["laptop"]` to `["tv"]`.
- `generate.py`: new answer key `expected_room_recall_T14` (candidates console and laptop, still there TV, all candidates in the T9 claim), with an assert.
- `make_fixtures.py`:
  - T14 is derived from the photo key, with `STILL_NAME` so the TV is named "TV".
  - The new flawed fixture repeats the stale v2.2.1 reading: laptop "still there", the TV flagged, and a "Stolen:" line.
  - Asserts check T14 against T9 and against `expected.json`.
  - `headline-numbers.json` `burglary_study` now reads: candidates "Handheld games console", "14-inch laptop"; still there "TV"; plus `candidates_match_burglary_claim_T9: true`.
- `score.py` T14 now has 4 checks: candidates, TV still there, nothing marked stolen, and **agrees with the T9 claim** (each candidate is a T9 item marked "on your inventory", and no T9 item is listed as still there).

**Regeneration:** all three generators re-ran. Only the intended files changed: every receipt PDF and every other photo is byte-identical to the backup.

**Scorer:** **11/11 perfect pass (114 checks, unchanged); 11/11 flawed caught.** T14-flawed now fails 4 of 4 (was 3). Results are saved in `score-results.txt`.

**Skill references**
- `validation.md`: library line and T14 pass criteria.
- `changelog.md`: new 2.2.2 entry.
- `SKILL.md`: version line.
- `inventory-record.md`: two leftover symbol-first status words changed to "**Matched ✓**" and "**No value proof ✕**", for word-first consistency; noted in the changelog.

**Test docs:** `test-plan.md` (T14 upload row and criteria), `run-sheet.md` (v2.2.2) and the new `review/round6/UPLOAD-ORDER-v2.2.2.txt`, which goes into the bundle.

**Checks**
- `check-skill.mjs` on the source, the mirror and the unzipped ZIP: **static-pass, 0 errors / 0 warnings / 0 info**, 13 files, SKILL.md sha `6206d28c8a91529e…`.
- `verify_catalog.py` on all three: 33 actions, 38 action words in delegations, **problems: none**.
- SKILL.md is 33,939 bytes, with 32 delegate lines (unchanged).

## Judgment calls and open items
1. **"check it is the same one" is no longer scored.** T14 was the only fixture where an inventory match by type alone was flagged "check it is the same one". With the TV still there, that rule has no scorer check now. The rule is still in `room-recall.md` and `edge-cases.md`. A T13 check could be added later if wanted.
2. **The study TV vs the 55in TV.** "Still there" names the study TV only as "TV". It is not matched to the inventory's 55in TV.
3. **Still stale, not in this brief:**
   - `out/about.md` and `devpost-about.md` Testing line still cite the red bike (timeline test library) for "Seen at home", and the Challenges line says "a symbol and a word (✓ Matched…)" (symbol-first).
   - Demo video shot 7 still narrates the red bike. That is test-day footage, so it is acceptable, but now differs from gallery 3.
   - `out/p0.png`, `p1.png` and `pv-*.png` are still v2.1 previews.
   - The root `UPLOAD-ORDER-v2.2.1.txt` was left as it was; the v2.2.2 copy is in `review/round6/`.
4. **Symbol-first wording left in the Skill:** `claim-pack-layout.md` line 103, "Copy matches original is ✓ or ✕ FAILED". The fixtures and scorer use that format, so I did not touch it.
5. **No scheduled tasks were created.**
