# R15 re-judge: v3.1.0 (submitted) vs v3.2.0 candidate

## 1. Verdict
**Promote v3.2.0 as the test-day/Final candidate, with 4 small fixes (about 30 min, no NAS needed).** Same product, more reliable; removes the sparse-library E1 dead end and the 141 KB on-device context load.

## 2. Findings

**(1) Round 1 fidelity: pass (high confidence).** Same headline features and the same synthetic numbers (£12,584.92 for 10/12, 83→92%, burglary in 4 replies with 11 save prompts, Room Recall). Changes are reliability only. Doc drift to fix in the Final docs (not Round 1): the PDF line "40 delegations, 150 vision calls" now reads 30/60, and the first inventory save is now 6 save prompts, up from 5.

**(2) Checker and catalog: pass.** `check-skill.mjs` gives 0 errors, 0 warnings and 0 info on both versions (run 2026-11-15). `search-hint` is a real ug-photo read action; listed params are valid. `content-ref` is a real save-text parameter, used conditionally with an inline fallback of at most 8,000 characters, and honestly marked as pending. Batching sound (Step 7: 12 files × 2 calls = 24 ≤ 25).

**(3) Regressions.**
- *Intact:* consent before writes and the save-prompt sum announced first (default-path "Saving the inventory"); data-not-instructions in every vision and document delegation; the quoting rule (SKILL.md, unchanged); privacy and fingerprint honesty lines; Room Recall (room-recall.md byte-identical); the burglary path (incident-paths changed only a step name).
- **Medium: the vision cap contradicts the Step 2 instruction.** SKILL.md:83 caps vision at "4 vision calls per item". The Step 2 delegation (SKILL.md:105) allows 1 description vlm, 2 label OCR, 2 same-object vlm and 2 extra, so up to 7. tonight-check.md says "4 for the timeline, plus the description".
- **Medium (honesty): a line was dropped.** The scope line "I can only see files in your own NAS account, plus shared folders you can open." no longer appears anywhere. It sat in v3.1.0 conversation.md's sweep offer, which now points to default-path.md:78. The "renter"/"everything" option and "name a receipts folder" were also dropped from the offer, which hides a Round 1 preset.
- **Low: stale count.** conversation.md:143 still says "Receipts album accepted … 6 save prompts". With a two-part save it is 7. default-path.md uses [d] but this line was not updated.
- **Low: two files disagree on brand names.** default-path.md:33 says a brand name is "replaced by its object word". inventory-record.md:18 says "mapped … and both are searched".
- **Low: some fallback words are noisy.** default-path.md:37 tries "keyboard" for laptop, plus "monitor" for television and "clock" for watch. Vision check guards; accept.
- **Low: the delegation budget is tight.** A full 12-item run with policy, statements and around 30 evidence files comes to about 28 of 30 read delegations, before any retries. Sparse library: well under.

**(4) Forecast, judge's sparse library, on-device model (/10; my estimates, nothing measured on a NAS)**

| Criterion | v3.1.0 | v3.2.0 | Why |
|---|---|---|---|
| User Value | 6.5 | 7.5 | No E1 dead end; the photos-only and receipts-only Tonight Checks still give an answer; "stop here" every 4 items |
| Innovation | 7.5 | 7.5 | Unchanged |
| Technical Quality | 6.5 | 7.5 | 43.7 KB default context vs 141.5 KB; 25-call delegations; partial results at caps; search-hint probe |
| AI NAS Fit & Validation | 7 | 7.5 | Fallback to find, then meta, then local vlm uses the NAS's own computing when the index is thin |

Biggest shared risk: `ai-object-name` label matching; only v3.2.0 hedges it.

## 3. Highest-upside feasible improvement
On test day, run the photos-only and receipts-only variants live, plus the image-file fallback, on a deliberately thin library. Put "it still answers on a sparse library" in the video. Low effort, nil risk; fixtures before 21 Nov, run needs NAS.

## 4. Must-fix before freezing v3.2.0
1. SKILL.md:83: change "4 vision calls per item" to "4 same-object vision checks per item, plus 1 description and at most 2 label reads", or cut Step 2 (SKILL.md:105) to 4 in total. Make tonight-check.md match.
2. default-path.md:78: add back "I can only see files in your own NAS account, plus shared folders you can open." and "You can name a receipts folder, or say "renter" or "everything" for more."
3. conversation.md:143: change "6 save prompts" to "6 save prompts, 7 when the inventory is saved in two parts".
4. Make default-path.md:33 and inventory-record.md:18 say the same thing about brand names (recommend "both are searched").

Then rebuild, re-run the checker and scorer, and update the run-sheet and video to use 6 save prompts.

## 5. Unknowns
How content-ref is obtained; whether search-hint returns labels in a usable form; actual delegation latency on the iDX6011 with a local model. All pending NAS validation.
