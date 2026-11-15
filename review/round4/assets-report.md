# Assets report: submission assets updated to Skill v2.1.0

Written 3 Nov 2026, 23:15 GMT; assets dated 4 November 2026. Editing closes **16 Nov 2026 07:45 GMT**. All numbers come from `build-report.md` §6 / `repo/round2/synthetic-library/headline-numbers.json` and the fixtures it is built from. **Nothing has run on a NAS**, and every asset still says so ("pending NAS validation", "synthetic data", "illustrative mock-up").

## 1. Proposal PDF

- **Files (identical, md5 `90fadf8d1fbbfe1031991bbbd9f64798`):**
  - `/workspace/work/ugreen/home-inventory-claim-pack-proposal.pdf`
  - `repo/proposal/home-inventory-claim-pack-proposal.pdf`
  - `out/home-inventory-claim-pack-proposal.pdf`
- **Previews re-rendered:** `out/p0.png`, `out/p1.png` (70 dpi) and `out/pv-1.png`, `out/pv-2.png` (60 dpi).
- **Source:** `repo/proposal/answers_v2.py` (content) and `repo/proposal/mkpdf_v2.py`. The script now prints both counts in the footer and asserts ≤490 whitespace / ≤500 strict. `answers-v2.txt` was regenerated.
- **Layout:** 2 pages, A4 (595×842 pt). Both pages were rendered at 110 dpi and inspected: no orphan words, no overflow and no clipped text. In Q6, step references use non-breaking spaces so "8 albums" and similar never split.

**Word counts** (ten substantive answers; `repo/proposal/wc_v2.py` and `wc_strict` in mkpdf):

| Q | Whitespace | Strict |
|---|---|---|
| 1 | 25 | 26 |
| 2 | 37 | 38 |
| 3 | 37 | 38 |
| 4 | 52 | 52 |
| 5 | 67 | 70 |
| 6 | 64 | 91 |
| 7 | 36 | 37 |
| 8 | 56 | 58 |
| 9 | 47 | 49 |
| 10 | 33 | 34 |
| **Total** | **454** (limit 490) | **493** (limit 500) |

The header, tiles and figure (not part of the ten answers) add 90 whitespace / 92 strict words. The footer now prints "454 whitespace-separated words; 493 if hyphenated and slashed names are split (limit 500)". **Both counts are now under 500**; before this change the strict count was 528.

**What changed:**

- **Meta and signature:** v2.1.0, 4 November 2026.
- **Header line:** "Prove what you owned, what it cost and that it was still at home, from your own photos." The rivals' "Burgled or flooded?" framing is dropped.
- **Tiles:**
  - £4,598 over the single-item limit, not specified;
  - 11 of 12 months the red bike was seen at home;
  - +2 items Room Recall found you never listed;
  - 7 of 7 files unchanged since the inventory.
- **Figure:** "match, seen at home, limits" and "Room Recall, re-verify".
- **Q2:** Olly's wording is kept verbatim.
- **Q3:** tightened to 37 words. The "Proof Score with its three cheapest fixes" phrase (the rival's headline) is gone.
- **Q4:** v2.1 numbers. The drill line is £12,584.92 for 10 of 12 items; laptop and camera are over the £1,500 limit and not specified; the burglary is 7 files, 12 approvals, £6,458.99.
- **Q5:** now leads with the unique ideas: proof it was still at home (12-month at-home strip, positions never saved), Room Recall (unlisted items, only ticked items added), UK single-item/valuables limits before a loss and at renewal (Renewal Watch). It ends with the inventory-app vs chat-AI contrast.
- **Q6:** agents corrected (judges change #4). **Judgement call:** the table is grouped by expert agent ("Agent (CLI) | Steps | Actions"), not by step:
  - The step-by-step version judges.md proposed measured 78 whitespace / **123 strict**, which cannot fit under 500 strict.
  - The agent-grouped table still gives every step number and attributes every CLI to the right agent: ug-document → document-agent, and ug-knowledge save-text at steps 8 and 15.
  - It adds the new actions: meta, search-screen (Room Recall), reconcile (Renewal Watch), create-album-condition.
- **Q7:** "One opening question with defaults" and the data-flow clause were dropped. Data flows stay in the footer.
- **Q8:**
  - ✓ SKILL.md v2.1.0, twelve references, 0 errors and 0 warnings, 33 catalog actions; the scorer passes all 112 checks on perfect fixtures and catches all 11 flawed fixtures.
  - ✕ **No NAS run yet**; replacement-cost lookup and mailbox import are out of scope.
  - ○ Pending NAS validation: OCR, photo place data, Room Recall vision, smart-album updates, approval counts, snapshot export.
- **Q9:** matches `test-plan.md`: Core 1 inventory, Core 2 burglary, and **Edge: Room Recall (T13)**, which replaces the no-inventory edge.
- **Q10:** "Snapshot export" (now under Q8 pending) and "replacement cost is the user's" were trimmed.
- **AI disclosure:** unchanged. It still says Hark gave "drafting and review assistance on … this proposal", which is true.

## 2. Gallery and thumbnail

**Generator:** `/workspace/work/ugreen/mkimg_v3.py`, also copied to `repo/images/mkimg_v3.py`.
- It reads `headline-numbers.json` and enforces a 26 px minimum text size at native 1500×1000. It flags overflow and orphan words, and computes WCAG contrast for every colour pair it draws.
- Result: no problems. The lowest contrast is 5.21:1 (amber on pale green); everything passes AA.
- Each image was viewed at full size, on a 400 px-wide contact sheet, and the thumbnail at 333×222.

**Files in `/workspace/work/ugreen/img/`** (also copied to `repo/images/`):

| File | Content |
|---|---|
| `thumbnail.png` | "Prove it was still at home." Card rows: Owned ✓, Paid ✓, **Last seen ✓ (at home · 11 Oct)**, Limits !, Unchanged ✓ |
| `gallery-1-inventory.png` | Leads with "Found before any loss: £4,598 of kit over the single-item limit and not specified". Also: "Saved 2026-10-23 · 12 items · £12,584.92 receipted"; an "Item · last at home" column; "✕ No value proof"; "10 of 12 items with both proofs"; the 25%-of-sum-insured line with "items on the NAS only" |
| `gallery-2-claim-pack.png` | Subtitle: "3 items · £6,458.99 · 7 evidence files, all unchanged since the inventory". E01–E03 shown, then a collapsed "E04–E07 ✓ copied and checked" row; "Copy check ✓ verified"; Claims/Claim-2026-10-28; crime ref "[you add]"; the flood/fire 03-damage-record row; "Last photo date (camera)". Exhibit order follows the fixture (laptop E01–E03, watch E04–E05, console E06–E07) |
| `gallery-3-still-at-home-room-recall.png` | Month strips:<br>- red bike 11 of 12 (■■■■■–■■■■■■);<br>- watch 8 of 12 (with elsewhere and place-not-recorded marks);<br>- grey bike 0 of 12, re-photograph.<br>Legend uses shape plus word. "Positions are never saved". Room Recall for the living room: ✓ TV, console and guitar; + soundbar and stand mixer with tick boxes; ? unsure device shown only; photos kept out; "Nothing is added without your tick" |
| `gallery-4-renewal-watch.png` | What changed (6 terms with clauses; single item £2,500 → £1,500). Now over the limit and not specified: laptop £2,199.00 + camera £2,399.00 = £4,598.00. Unspecified valuables £5,626.99 now over £5,000. Renews 2027-02-01, refresh suggested from 2027-01-25. "Nothing is sent to your insurer" |

- Every image carries the "Illustrative mock-up · synthetic data · not a NAS screenshot" bar.
- The old `gallery-3-agents.png` was removed from `img/` and `repo/images/`. Backups of all v2 images are in `/workspace/work/ugreen-img-v2.bak/`.
- **Caveat:** at 400 px width, body text renders at about 7 px. Headlines and key numbers read clearly; tables are fine print. That is the limit of a 1500 px canvas with this much content.

## 3. Tagline and captions

- `out/tagline.txt` (189 characters; backup at `/workspace/work/tagline.txt.round4.bak`):
  > Proves your valuables were still at home, not just bought. Room Recall lists a lost room's contents from everyday photos. UK policy limits are checked before a loss. All on your UGREEN NAS.
- `out/captions.txt`: one short caption per image, in upload order (thumbnail, then galleries 1–4).

## 4. Demo video script

`repo/round2/demo-video-script.md` (backup at `/workspace/work/demo-video-script.md.round4.bak`):
- Rewritten for v2.1.0. Target 2:50, about 350 spoken words.
- Segments: hook (three insurer questions), System Info, T1 with the home-place question, receipt by text, summary plus limits (£4,598), T16–T18 at-home strips, T7 approvals, T9 burglary pack, T13 Room Recall with a tick, T19 Renewal Watch, close.
- Rules: real NAS footage only, no mock-ups, no trademarks, no music, and only the numbers the recorded run shows. If GPS or scene search fails on the NAS, show the fallback or cut the segment.
- Test numbers were updated to T1–T22: the decline test is now T21.

## 5. About

`out/about.md` = `repo/proposal/devpost-about.md`. `out/about.json` was regenerated as a JSON string of the same text. Backups: `/workspace/work/about.md.round4.bak`, `/workspace/work/about.json.round4.bak`.
- A "What only this Skill does" box sits at the top: still at home, Room Recall, UK limits, Renewal Watch, proof dated before the loss.
- **Inspiration is verbatim** (checked with diff).
- Length is down from 1,387 to 1,160 words while adding three features.
- Testing says "Nothing has run on a NAS yet". The status label is "✕ No value proof", never "proven".

## 6. Other files changed

- `/workspace/work/ugreen/home-inventory-claim-pack-repo.zip`: rebuilt to include the new PDF, images, script and About.
  - Same exclusions as before (`round2/synthetic-library/out/`, `__pycache__`).
  - 188 entries, 9.2 MB, md5 `f45e3c45355ee7919d93b89a29388057`.
  - Previous copy: `/workspace/work/home-inventory-claim-pack-repo.zip.round4-assets.bak`.
- **Not touched:** the Skill source, the mirror and the Skill ZIP (md5 `cd29a5d0…` unchanged), `out/built-with.txt` (no new CLI, so no tag change needed) and the test-day bundle.

## 7. What Olly must do

1. **Q5 (and Q2) in your own words.** The FAQ asks for entrants' own words in the PDF answers, and judges.md change 3 says only you can write them. Q5 is a Hark draft built from the facts. Rewrite it in your voice if you can, keeping these three ideas: still at home, Room Recall, UK limits/Renewal Watch.
   - Budget: Q5 may grow by at most **7 strict words** (total 493/500). Re-run `cd repo/proposal && python3 mkpdf_v2.py`; it refuses to build over 490/500.
   - If you rewrite Q2/Q5 yourself, you could update the AI disclosure to say so, but only if it's true.
2. **Upload before 16 Nov 07:45 GMT:**
   - the PDF;
   - the thumbnail;
   - galleries 1–4, in order, with the captions from `out/captions.txt`;
   - the new tagline.
   - Delete the old gallery-3 ("You stay in control") from Devpost.
   - The Skill ZIP is unchanged from the build (`cd29a5d0…`).
3. **Paste the About** from `out/about.md` into Devpost yourself (automation can't edit it).
4. **Testing day (if selected):** record only real runs per the script. Note whether `meta` returns GPS and whether scene search knows "living room" and "study", because several claims hang on that.
5. **Known risk:** at phone width, gallery tables are fine print. Only the headlines are glanceable.
