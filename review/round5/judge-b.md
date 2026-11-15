# Judge B: Round 1 review (simulated UGOS platform engineer)
Entry: Home Inventory Claim Pack v2.1.0 · Automate Your Workflow · round5/snapshot

## Verified
- `check-skill.mjs`: static-pass, 0 errors / 0 warnings.
- My own script checked all 33 actions against catalog 2.0.0. Every CLI/action exists, the agent mappings are right, every parameter name and enum value is valid, every required parameter is supplied, and the effect/approval labels match.
- Description is 919 chars (≤1,024). All 12 references are linked from SKILL.md line 21. No scripts are in the ZIP.
- PDF: ten answers, 446 words. It has the AI, licence and data-flow disclosures. It is compliant.
- Scorer: 11/11 perfect fixtures pass, 11/11 flawed fixtures caught. These are the author's own fixtures, not evidence of how the NAS behaves.

## Scores
| Criterion | Score | Conf. | Rationale |
|---|---|---|---|
| User Value | 8.5 | Med-high | A sharp, real problem. Ownership and value proof are separate, and the limit check is money-relevant. There is a no-inventory path. Weakness: the best payoff needs an inventory saved before the loss. |
| Innovation | 8.0 | Med | Possession Timeline, Room Recall and the re-verified fingerprint baseline are distinctive versus Sortly/Encircle-style apps. |
| Technical Quality | 7.5 | Med | Catalog-clean, explicit fallbacks, budgets, copy-only writes, announced approval counts, no retry on writes. Deductions: 15+ steps make it fragile, there are two real defects, and some searches have no cap. |
| AI NAS Fit & Validation | 9.0 | High | Uses the photo index, OCR, VLM, documents, surveillance, tags and albums, all locally. The test plan has numeric pass criteria. |
| **Mean** | **8.25** | | Likely finalist, not a lock. |

## NAS risks
1. **Context.** SKILL.md is 31 KB (~8k tokens) and conversation.md ~6k. The package is ~34k tokens in all, before 400-file lists and per-photo meta results (Step 2b: up to 12×300). Expect rules dropped late in a run on the local model.
2. **Object-typed parameters.** In search-picture, `ai-object-name`, `ocr-contains` and `dir` are typed `object`, and no example shows the format. If they need JSON, Steps 1, 2b, 3 and 10 all come back empty. This is the first test-day check.
3. **search-screen / search-classify may return categories, not photos.** The return summaries are vague. Room Recall (line 170), the headline feature, has no object-index fallback.
4. **Unbounded scene search.** Lines 170 and 200 run "meta on every result" with no page cap, and search-screen has no time filter.
5. **cpmv `overwrite false`.** Name collisions are not handled (two `IMG_0412.jpg` from different phones, or two `receipt.pdf`). Prompts are N+S+1: 12 in the demo, 20–30 for a real 10-item burglary. Whether `tag-add-file` prompts once or per path is unknown.
6. **GPS in meta.** The field names are undocumented. The date-only fallback (E10) is sound, but then "at home" falls back to "seen". Positions also pass through a cloud model if one is chosen. This is disclosed.
7. **Smart album.** The catalog attaches the enum `image|video|folder|oexe` to every `create-album-condition` parameter, so a strict validator may reject `ocr-contains TOTAL`. Optional feature, low impact.
8. **Budget.** The worst case is about 220 VLM/OCR calls, possibly 30–60 minutes on the local model. No limit on total run time.
9. **Minor.** `cameras include-deleted true` (line 186) can list removed cameras.

## Highest-upside improvement
**An object-index route for Room Recall.** Map each room to anchor objects (living room → sofa, television; kitchen → oven, refrigerator; bedroom → bed; study → desk, monitor). Run `search-picture ai-object-name` for each anchor with start-time/end-time, page-size 100, first page only. Keep photos where at least 2 anchors co-occur. Use this when scene search is empty or returns only categories.
Effort: about 1 hour (line 170, room-recall.md, E9, one fixture). Risk: low, because it uses the same documented actions as Step 1. It protects the most differentiating feature from its likeliest failure.

## Urgent fixes
1. **about-short.md**: "One SKILL.md plus ten references" → "One SKILL.md plus twelve references". It currently contradicts the PDF and the ZIP.
2. **SKILL.md line 222**: after "one file per call:", add: "If a file with that name is already in the evidence folder, create evidence/[exhibit number] with mkdir and copy it there (one extra prompt); report it." Then add "+1 per name clash" to the prompt formula in claim-pack-layout.md line 23.
3. **SKILL.md lines 170 and 200**: add "page-size 100, first page only", and change "Run meta on every result" → "Run meta on at most 100 results".
4. **capability-map.md, conditional table**: add a row: "ai-object-name / ocr-contains / dir are typed object; format undocumented → plain word, verified first on test day (T1)."
5. Optional: in gallery-2 the watch's last photo is 2023-01-03, which undercuts the "still at home" pitch. Swap the item or label it "re-photograph".

## Unknowns
- The value format for object-typed parameters, and what search-screen and search-classify return.
- Whether search time filters use capture or upload date (mitigated by re-dating from meta).
- Whether one approval covers a multi-path `tag-add-file`, and whether `writing` prompts at all.
- Whether event-evidence returns a NAS file or only an expiring link.
- The on-device model's context window and speed on the iDX6011 Pro.

*Internal simulated diagnostic; not an official UGREEN judgement.*
