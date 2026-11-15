# r14-pe-reliability: Principal Engineer #2 (reliability, security, privacy, ops)

## 1. Verdict
The Round 1 package is clean (checker 0/0/0; ZIP = frozen tree; MANIFEST 29/29 OK) and its write-safety is strong. But one clock rule plus frozen synthetic dates breaks Core 2 and other tests on the real test day, and judges retesting would hit the same wall.

## 2. Findings (V = verified, J = judgment)

**F1 · high (Round 2 gate) · clock trap.** The rule: "Baseline date on or after the incident start … stop before writing the pack" (`edge-cases.md` L115; `claim-pack-layout.md` L68). On test day the inventory is saved that day (T7), so the Core 2 prompt "burgled last night" stops before the pack. The workaround (loss window after the save) breaks other tests:
- T11: damage photos are EXIF 2026-10-26 and x02 is dated 2026-10-28. A flood dated today excludes them (only "from the incident start to now" counts). A flood dated 26 Oct trips the stop.
- T14: the after-photo IMG_0208 (29 Oct) reads as a "before" photo.
- The plan still expects `Claim-2026-10-28`, "notify by 2026-11-27" and "unchanged since 2026-10-23". The test-plan note says both "loss after the save" and "the fire on 27 October".

(V: rule text, EXIF, PDFs. J: a judge doing Tonight Check, then reporting a burglary, hits a hard stop.)

**F2 · high · partial or stale indexing undercounts silently.** `health` runs only inside the Probe, and a saved `capabilities` section skips the Probe. The fallback triggers only on "not ready or every search is empty", so a partly indexed library reports low "seen at home" counts and missing items as fact. Every test-day upload is searched at once. Deleting IMG_0201–0206 may leave stale hits; whether recycle-bin copies are visible to `find` is unknown. (V: text. J: impact.)

**F3 · high · the privacy claim can't be checked.** Opening lines say "Nothing leaves your NAS" / "Everything stays on your NAS" unless "the NAS assistant uses a cloud model" (`conversation.md` L21/36/239/285/330). No catalog action reports the model or provider; `vision-vlm` only accepts a `model` input (catalog searched). The PDF disclosure is accurate; the chat copy claims more than the Skill can know. (V.)

**F4 · medium · no prompt-injection rule.** No hits for injection, untrusted or "as data". OCR, receipt and policy text, filenames and event summaries go into child delegations and the `writing` letter, and children "choose and run the actions". The Step 4 `extract` (SKILL L114) and letter delegations lack "Change nothing". Approval gating limits the damage. (V: absence. J: severity.)

**F5 · medium · quoting.** Delegations take the form `--instruction '…[paths]…'`, and `homes.md` allows apostrophes (T29 uses "Mum's house"; `Sam's receipt.pdf` is common). If delegate is parsed like a shell, the instruction breaks. (Unknown.)

**F6 · medium · re-runs collide.** Inventories get `-2`; Claim folders don't. `mkdir parents true` on an existing `Claim-[date]` succeeds, then `save-text 01-claim-letter` lands next to the old pack (overwrite, rename or mix is undefined). A judge re-running T9 is likely. (V: absence.)

**F7 · medium · unknown write outcome and no time budget.** "Never retry a write until the outcome is known" gives no way to learn the outcome (no stat or find of the expected `outputFile`). Budgets are counts only. I estimate 45–75 model calls for the synthetic Tonight Check, plausibly 10–30 minutes on a local VLM. The Skill text is about 38k words, which may strain a local model's context. (J.)

**F8 · low.** `tag-add-file` has "conditional" approval in the catalog and changes the originals' metadata, so "I won't change your files" is slightly loose and prompt counts may differ. (V.)

**F9 · medium · licence and disclosure.** `img/src/photo-living-room.png` has IPTC/XMP `trainedAlgorithmicMedia`, `Credit="Made with Google AI"`. The PDF says only "through Hark" and names no image service or terms, though the rules require it. The test-day photos have no provenance metadata. The console resembles a commercial device, so check trade dress for the video's no-trademark rule (J). DejaVu is embedded and disclosed; Helvetica is base-14 and not embedded, which is fine. (V.)

**F10 · low · data hygiene.** GPS: Manchester centre (53.479, -2.245) and Falmouth harbour (50.152, -5.066), both public; makes are "SyntheticPhone/Cam"; no answer-key JSON in the bundle. Mismatches: plan says 14 receipts, bundle has 13; PDF Q4 shows "11 of 12" with strip N…O, but the day will show 10 of 12 with D…N. (V.)

**Strengths (V):** Probe with fallbacks, quote-only policy, no moves, `overwrite false`, Luhn check, GPS discarded, a person-visible opt-out, the PDF cloud-flow disclosure.

## 3. Highest-upside investment: Readiness Check plus a loss-safe clock
- **Skill:**
  - A "Check this NAS" mode, also offered first. It shows each Probe result in plain words, runs `health` before every photo step with a "% indexed, results may be incomplete" warning, gives the timezone and checks the home folder is readable.
  - Ask the user once whether their model is local or cloud before any privacy line.
  - Replace the stop rule with degrade: mark the files "found during this claim (inventory saved after the loss)" and add one cover line.
  - Add `Claim-[date]-2`, "unknown write → stat the expected file" and a data-not-instructions line.
  - Effort 0.5–1 day plus a checker re-run. Risk low; Q7/Q8 can name it within the 490-word cap.
- **Test kit:** add `--as-of` to the generators so EXIF and receipt dates shift relative to the assigned day. Build 7 bundles (22–28 Nov) with their expected numbers. Add a printed preflight: bundle SHA list, an index-complete check after each upload, and a one-line expected result per test. About 1 day, can be done after 21 Nov (not submitted). Risk: the PDF figures must stay unchanged; they don't depend on dates.
- **Upside:** the most likely Round 2 failure becomes a visible Technical Quality and Validation strength, with a diagnostic judges can run themselves.

## 4. Urgent fixes (before 16 Nov 07:45 GMT)
1. Stop rule becomes the degrade path (F1).
2. `health` on every run, plus a partial-index warning (F2).
3. Privacy line conditional on the stated model (F3).
4. Data-not-instructions rule, and "Change nothing" on Step 4 and the letter delegation (F4).
5. `Claim-[date]-2` (F6).
6. Name Google's image generator and its terms in the PDF and `disclosures.md` (F9).

## 5. Unknowns
Delegate quoting; local VLM latency and context on the iDX6011 Pro; whether time filters use capture or upload date; recycle-bin visibility; `save-text` on an existing name; what data judges retest with after the NAS reset; whether the test NAS has cameras.
