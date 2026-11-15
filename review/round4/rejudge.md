# Blind re-judge: Home Inventory Claim Pack v2.1.0 (Round 1)

Reviewed 3 Nov 2026, 23:15 GMT. Prior judge reports were not read.
Inputs: `home-inventory-claim-pack-proposal.pdf` (2 pages, viewed as images), `home-inventory-claim-pack.zip` (SKILL.md and 12 references), `img/*.png` (thumbnail plus 4 gallery images), `out/tagline.txt`, `out/captions.txt`, and the rules at https://ugreenhackathon.devpost.com/rules.
Cross-checks: `uliya-skill-kit/scripts/check-skill.mjs` on the unzipped Skill returned **static-pass, 0 errors, 0 warnings**. All **33 actions** exist in catalog 2.0.0 under the stated CLI and agent, and their effect and approval values match the capability map. Every enum value used is valid (search-classify `file-image-recognition`; search-screen `scene`, `ocr` and `screen`; find `documents` and `image`; extract `receipt`; qa `extraction` with `list` or `table`; writing `draft` with `formal`; event-evidence `snapshot` with `export_request`; albums `condition`; album-detail `full`; cpmv `copy`). `extract max-files 100` and `reconcile` batches of 200 sit within the catalog ranges (1..500 and 1..200). The description is 919 characters, under the 1,024 limit. The scorer (`repo/round2/synthetic-library/score.py all`) reproduces "11/11 perfect fixtures pass, 112 checks; 11/11 flawed fixtures caught". The headline numbers were checked against `headline-numbers.json`.

## Scores (each criterion /10)

| Judge | User Value | Innovation & Differentiation | Technical Quality | AI NAS Fit & Validation | Total /40 |
|---|---|---|---|---|---|
| UGREEN PM | 9 | 8 | 8 | 9 | **34** |
| UGOS platform engineer | 8 | 7 | 9 | 9 | **33** |
| External hackathon judge | 9 | 8 | 8 | 8 | **33** |
| **Mean** | 8.7 | 7.7 | 8.3 | 8.7 | **33.3** |

**UGREEN PM.** The problem is concrete ("can you prove you owned it, and what did it cost?") and the result is an artefact you can hand over. The four hero stats sell the result in seconds. Renewal Watch and the limits check give the Skill a reason to run before any loss, which no single-event rival has. Downsides: a lot of concepts for one Skill (Proof Score, Possession Timeline, Room Recall, Renewal Watch, slim and full packs). Twelve approval prompts for one claim risks approval fatigue. The UK framing narrows the appeal to a global panel.

**UGOS engineer.** This is the cleanest catalog use I would expect to see in Round 1. Every parameter is real. Undocumented behaviour (GPS field names in meta, the cpmv dst format, the event-evidence return, the reconcile output shape) is named, and each has a fallback. Writes are copy-only and approval-gated. No face, plate or identity actions are used. Docked a point on Innovation and one on risk: the Possession Timeline depends on meta returning GPS, which is undocumented (the date-only fallback, E10, is the honest hedge). One cpmv call per file is the correct reading of the catalog but is slow. SKILL.md runs to about 4,750 words plus about 18,000 in the references, which is a runtime context and latency risk.

**External judge.** The niche is crowded (28 of about 344 entries). Matching receipts to photos, SHA-256 hashes and approval-gated copies are now table stakes. What lifts this entry: the "still at home" timeline, Room Recall for unlisted items, and quote-only limits with renewal diffs. No rival covers these. Validation is unusually concrete (T1–T22 with exact expected numbers). Docked for density: the PDF reads like a spec sheet, and the "proof it was still at home" claim is stronger than what photos establish.

## Finalist chance

**About 70%** (range 60–80%) for the top 30. The entry is near the top of the niche on depth and catalog correctness. Two risks: the niche is crowded, and the panel may cap similar ideas or reward simpler, more legible entries.

## Remaining defects, with exact fixes

1. **Factual error: the PDF's hero stat.** It says "£4,598 over the single-item limit, not specified". £4,598 is the combined *value* of the laptop and camera. The amount *above* the limit is £1,598 (`headline-numbers.json`: `amount_above_limit_not_specified_gbp: 1598`).
   **Fix:** "£4,598 of kit over the £1,500 single-item limit, not specified". Gallery 1 and gallery 4 already word it correctly.

2. **Factual error: the deadline in the ZIP.** `references/validation.md` (Synthetic clock) says "before the Round 1 deadline (30 Oct 2026)". The real deadline is 15 Nov 2026, 23:45 PT, and the PDF is dated 4 Nov, which looks like it is after that "deadline".
   **Fix:** "Every sample is dated before 30 Oct 2026, the synthetic test clock's 'today':". In the Scoring paragraph of the same file, change "nothing after the deadline" to "nothing after 30 Oct 2026". In `changelog.md`, "before 30 Oct 2026" can stay.

3. **Inconsistency: the T13 library text against the fixture.** `validation.md` (Later uploads) says "6 living-room scenes (three with listed items, one with a soundbar and stand mixer never listed, one with an adult…, one at the holiday place, one taken after the fire)". That lists 7 kinds of photo, and the soundbar and mixer are not in the same photo.
   **Fix:** "6 living-room scenes (T13): TV, console and soundbar; TV and guitar; stand mixer and an unsure small device; TV and soundbar with an adult seen from behind; one at the holiday place; one taken after the fire".

4. **Inconsistency across the gallery: two different watches.** Gallery 3 says "Watch 8 of 12 months, last at home 2026-07-18". Gallery 1 and gallery 2 (and T5) say the diver's wristwatch was last at home 2023-01-03, 0 of 12. These are separate test libraries (T16–T18 against T5), but judges will read them as the same item. The red bike in gallery 3 and the hybrid bike in gallery 1 raise the same question, more mildly.
   **Fix:** in gallery 3, rename the item "Travel watch". Change the subtitle to "Timeline test library · Nov 2025 to Oct 2026, by photo date and place". If you rename it, also rename T17 in `validation.md` ("Travel watch 8 of 12").

5. **Inconsistency: the photo count in gallery 3's Room Recall panel.** It reads "4 home photos" and then "Kept out: a photo with a person, one away from home, one after the fire", which looks like 7 photos. In fact the person photo (IMG_0204) is one of the 4 checked.
   **Fix:** "Used only for dates: 1 photo with a person. Not used: one away from home, one after the fire."

6. **Imprecise: the PDF's §9 edge test.** It says "unlisted soundbar and stand mixer found in 4 photos". The soundbar is in 2 photos and the mixer in 1.
   **Fix:** "unlisted soundbar and stand mixer found; 4 photos checked; none added before a tick" (word count unchanged).

7. **Overclaim: the PDF's §5.** "Room Recall spots unlisted items in a year of everyday room photos", but the run budget caps it at 6 photos per room.
   **Fix:** "Room Recall spots unlisted items in up to 6 everyday photos per room from the year before" (+3 words; offset by fix 10).

8. **Incomplete: the step column of the PDF's §6 table, against SKILL.md.** photo-agent is also used in Steps 4 (receipt OCR), 10 and 12b. file-agent is also used in 0, 3, 9, 10 and 12b. document-agent is also used in 10 and 12b. knowledge-agent also has `audio-transcription` (optional). The table also shows about 20 of the 33 actions without saying so.
   **Fix:** set the Steps cells to: photo "1–4, 8, 10, 10b, 12b"; document "4–5b, 10, 12b, 14"; file "0, 3, 7–11, 12b, 15"; knowledge "8, 15 (voice note optional)". Add to §7: "All 33 actions: references/capability-map.md." Watch the word count (fix 10).

9. **Positioning risk / mild overclaim: "UK".** PDF §5 ("UK single-item and valuables limits"), the tagline ("UK policy limits are checked") and the thumbnail ("UK policy limits") all say UK. The Skill actually quotes any policy's clauses; only its wording is UK-first. A US-heavy panel may read it as UK-only.
   **Fix:** "Single-item and valuables limits, quoted from your own policy, are checked before a loss and at each renewal". In the tagline: "Your policy's limits are checked before a loss." In the thumbnail: "UGREEN AI NAS Skill · policy limits checked".

10. **Word-limit risk.** My recount of the ten responses is 460 whitespace-separated words (including the table header and three status glyphs) and **499 when hyphens and slashes are split**, against the PDF's stated 454 and 493. It is under 500 either way, but the split count has no headroom, and fixes 7 and 8 add words.
    **Fix:** cut about 15 words. For example, in §2 drop "Most of us took that proof years ago in photos and receipts." and use "The proof is in photos and receipts nobody can find that morning." In §10 drop "Purchase prices only." (stated in item blocks). Then recount and restate the footnote numbers exactly.

11. **Mild overclaim: the tagline's "Proves your valuables were still at home".** Photos show an item was seen at home on those dates; they do not prove it was there at the time of the loss.
    **Fix:** "Shows your valuables were still at home, not just bought."

12. **Minor: the PDF date.** The PDF and the declaration are dated 4 November 2026, and it is 3 November now. This is fine if it is submitted on or after 4 November; otherwise match the date to the upload day.

No catalog misuse found. No unsupported files in the ZIP. No real personal data. All headline numbers (£12,584.92, 10 of 12, 83% and 92%, 30 fingerprints, £6,458.99, 7 files and 12 prompts, £5,626.99, 25%, the renewal deltas, 11 of 12, +2 items) match the scorer's headline numbers, apart from the wording in fix 1.
