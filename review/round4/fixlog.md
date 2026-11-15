# Fix log: rejudge.md (Round 1 blind re-judge), 12 fixes

Applied 3 Nov 2026, about 23:20 GMT. Pre-fix copies of every touched asset: `review/round4/backup-pre-fix/`.

## Fix by fix

| # | Where | Change |
|---|---|---|
| 1 | PDF tile 1; gallery 1 headline; gallery-1 caption | "£4,598 of kit over the £1,500 single-item limit, not specified" (gallery 1 and its caption now use the same wording). Thumbnail never carried this stat. Gallery 4 already listed both items with "Together £4,598.00": unchanged. |
| 2 | `references/validation.md` | Synthetic clock: "Every sample is dated before 30 Oct 2026, the synthetic test clock's 'today':". Scoring paragraph: "nothing after 30 Oct 2026". `changelog.md` left as is. Same stale "Round 1 deadline" wording also removed from repo-only `make_fixtures.py` docstring and `score.py` comments; scorer check label is now "Dates before the test clock". |
| 3 | `references/validation.md` | Later uploads: "6 living-room scenes (T13): TV, console and soundbar; TV and guitar; stand mixer and an unsure small device; TV and soundbar with an adult seen from behind; one at the holiday place; one taken after the fire". Checked against `out/photo-key.json` (IMG_0201–0206). |
| 4 | Gallery 3; `validation.md` T17; repo timeline fixtures | Gallery 3 item is now "Travel watch"; subtitle "Timeline test library · Nov 2025 to Oct 2026, by photo date and place" (across 2 lines). T17 reads "Travel watch 8 of 12". To keep the repo consistent, the timeline library's item was also renamed in `make_fixtures.py` (TL_NAME) and `score.py` (alias "travel watch", T17 message); fixtures regenerated. Only `tests/timeline-perfect.md` and `tests/timeline-flawed.md` changed in content; `headline-numbers.json` unchanged. `test-plan.md` T17 and the upload-for-T16 line now say "travel watch". |
| 5 | Gallery 3 Room Recall panel | "Used only for dates: 1 photo with a person. Not used: one away from home, one after the fire." (the last sentence wraps over 2 lines). |
| 6 | PDF §9 | "unlisted soundbar and stand mixer found; 4 photos checked; none added before a tick." |
| 7 | PDF §5; about.md; demo-video-script | "Room Recall spots unlisted items in up to 6 everyday photos per room from the year before". about.md Room Recall bullet: "reads up to 6 everyday photos of that room from the year before". |
| 8 | PDF §6, §7 | Steps: photo "1–4, 8, 10, 10b, 12b"; document "4–5b, 10, 12b, 14"; file "0, 3, 7–11, 12b, 15"; knowledge "8, 15 (voice note optional)", with actions "save-text, audio-transcription". §7 ends with "All 33 actions: references/capability-map.md." |
| 9 | PDF §5; tagline; thumbnail; thumbnail caption; about.md; demo-video-script | PDF: "Single-item and valuables limits, quoted from your own policy, are checked before a loss and at each renewal (Renewal Watch)." Tagline: "Your policy's limits are checked before a loss." Thumbnail: "UGREEN AI NAS Skill · policy limits checked". Caption: "with your policy's limits checked". about.md bullet now "Your policy's limits, before a loss … quoted from your own policy with their clause". |
| 10 | PDF word count | **Q2 left unchanged, as instructed**, so the judge's §2 cut was not used. Cuts made instead: §10 "Purchase prices only." dropped (judge's suggestion) and "Depends on photo quality and indexing." → "Needs clear, indexed photos."; "If the NAS itself … your off-site copy" → "If the NAS … an off-site copy"; §8 "Not yet implemented: replacement-cost lookup, mailbox import; no NAS run yet." and "Scorer: perfect fixtures pass 112/112 checks; all 11 flawed caught."; §7 "passing real values between steps"; §3 "matches photographed valuables". The footer now also says "status symbols and bullets are not counted", which explains the 6-token gap the judge found. |
| 11 | Tagline; about.md | "Shows your valuables were still at home, not just bought." The about.md lead bullet is now "Shows it was still at home, not just bought." |
| 12 | PDF date | Left at 4 November 2026. This is correct as long as the PDF is uploaded on or after 4 Nov. If it goes up on 3 Nov, change `META` and `SIGNED` in `answers_v2.py` and rebuild. |

## Word counts (counted by `repo/proposal/wc_v2.py`, which matches the PDF footer and answers-v2.txt)
Q1 25/26 · Q2 37/38 · Q3 36/37 · Q4 52/52 · Q5 76/79 · Q6 57/86 · Q7 38/41 · Q8 51/54 · Q9 47/49 · Q10 27/28.
**Total: 446 whitespace-separated, 490 strict** (limits for this pass: ≤490 and ≤495). Counting the 6 glyph tokens as well (✓ ✕ ○ and three •) gives 452 and 496, still under 500. The PDF is 2 A4 pages; I rendered both and checked them.

## Checks
- Official checker (`uliya-skill-kit/scripts/check-skill.mjs`): **static-pass, 0 errors, 0 warnings, 0 info** on the source, the mirror and the unzipped ZIP.
- Mirror `home-inventory-claim-pack/` is identical to the source (`diff -r`). `home-inventory-claim-pack.zip`, `repo/dist/` and `out/` are byte-identical (sha256 f0f974a0…9f7e), and the unzipped content matches the source.
- Scorer `score.py all`: "Perfect fixtures: 11/11 all pass (112 checks). Flawed fixtures caught: 11/11." (`score-results.txt` rewritten.)
- Images: thumbnail, gallery 1 and gallery 3 changed; galleries 2 and 4 regenerated byte-identical. Script check: no overflow, orphan or small-text problems, and all contrast ≥4.5:1. I looked at every image. `repo/images/` synced.
- `home-inventory-claim-pack-repo.zip` rebuilt with the same 188 entries in the same order (the `.gitignore`d `synthetic-library/out/` is still excluded). Every file matches `repo/`.

## Left as is (judgement calls)
- PDF promise line, PDF §5 opening ("Proof it was still at home"), gallery 3 title and thumbnail headline ("Prove it was still at home.") still use "prove/proof". Fix 11 only covered the tagline. Changing these would mean new images and a new PDF headline.
- SKILL.md line 11 says Room Recall works "from a year of ordinary home photos". This describes the search window; the 6-photo cap sits in references/room-recall.md. Not part of the requested ZIP fixes.
- Gallery 1 "Hybrid bike" and gallery 3 "Red bike" are told apart only by the gallery 3 subtitle "Timeline test library".
