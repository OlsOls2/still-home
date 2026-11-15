# r15-judge-r2: Round 1 gate check and Round 2 judge forecast (frozen v3.1.0 snapshot)

## 1. Verdict
**Round 1: passes the gate. No change needed before 07:45 GMT.** Round 2 forecast: **about 7.3/10 average.** That is a likely finalist and a credible Silver, Bronze or Most Creative entry. Gold is held back by speed and by how sparse the results will be on an ordinary home library, not by the idea.

## 2. Findings

**(a) Round 1 gate (true gates only): none found.**
- The ZIP is 87,273 bytes, and its sha256 `410a2c09…f7e5` matches LIVE-STATE. It has one top folder, `home-inventory-claim-pack/`, holding SKILL.md and 14 `references/*.md` files. Each reference is linked directly from SKILL.md. There are no scripts, binaries or manifests, and no credentials or personal data. The only name in the files is the entrant's own authorship line in disclosures.md. Confidence: high.
- Running `node uliya-skill-kit/scripts/check-skill.mjs` on the unzipped skill gives **status "static-pass": 0 errors, 0 warnings, 0 info** (catalog 2.0.0). Confidence: high.
- The `name` is valid and the description is 962 characters, under the 1,024 limit. SKILL.md has Goal, Required input, capability evidence, Orchestration, and Completion and failure sections. Confidence: high.
- The PDF is 2 pages and answers all 10 questions. The word count is self-reported at 489, against a 500 cap. Third-party components, licences, data flows and AI use are all disclosed, and Q8 separates implemented, not implemented and pending NAS validation. It fits the theme and clearly proposes an AI NAS solution. Confidence: high.
- Not a gate: the PDF fonts are Helvetica and not embedded (low severity, it renders everywhere). The 489-word count is self-reported, but even a looser count stays near the cap, and the questions are what is scored.

**(b) Round 2 forecast: a judge with an ordinary library, about 20 minutes, then the video**

| Criterion | Score | Rationale |
|---|---|---|
| User Value | **7** | The question "what could I prove tonight?" is real and easy to grasp, and the burglary fast lane is concrete. But a typical judge NAS has phone photos and few or no receipt or policy files. The Tonight Check will mostly say "Receipt: none found" and give a low Proof Score. The judge sees honest emptiness, not value. |
| Innovation | **8** | Two ideas are genuinely distinctive: "months seen at home" possession evidence from EXIF positions, and Room Recall from everyday photos. Fingerprinted evidence before a loss is clever. This is the strongest Most Creative angle. |
| Technical Quality | **6** | The design is strong on permissions and failure handling: save prompts announced, the save check, data-not-instructions, caps. But it has never run on a NAS. Every catalog action is stability "unknown", and `ai-object-name` is an undocumented "object" type. The default run allows 40 delegations, 150 vision calls and about 220 KB of instructions. On a local model that is slow and fragile. |
| AI NAS Fit & Validation | **8** | It makes meaningful use of local photos, documents, cameras, sha256 and save-text, and states the on-device privacy position honestly. Validation is strong on synthetic data with a scorer and a hidden answer key. It drops to 6 or 7 if the judge's own run diverges from the video. |

**The three things most likely to score it down:**
1. **Latency and the step budget (high).** The spine is a probe, Step 0, Step H, the first proof, Steps 1–4, then 2b for 12 items, with up to 150 vision calls. On an on-device VLM, a 20-minute session may time out or still be sweeping. The judge then never sees the Tonight Check, the headline. Confidence: medium (latency is unknown).
2. **Ordinary data gives empty or weak output (high).** Receipts and policies rarely sit on a NAS. Many libraries are missing GPS, which gives "place not recorded" (E10) and removes the "seen at home" hook. Object labels may not match the user's word (e.g. "laptop" vs "computer"). Result: "£0 provable, Proof Score low". Confidence: medium-high.
3. **Video vs re-test mismatch (medium).** The video shows Sam's synthetic numbers on the entrant's NAS, which is reset after the test day. The judge's run has no prior inventory, so "unchanged since inventory" can't appear and the "11 save prompts" will differ. The rule that the Skill must "function as shown" is then judged on feel. Separately, `test-day/run-sheet.md` is still v3.0.0, a test-day execution risk (medium).

**What would put it in Gold contention:** on a stranger's library, a first proof in about 2 minutes and a useful Tonight Check in under about 8. It also needs a photos-only result that still helps: the items photographed, a re-photograph or scan list, and the weekend actions. Room Recall works on almost any library, because phones geotag room photos, so it would be offered as the obvious "try me" path. Add a short judge quick-start, and a video that says plainly the judge's numbers will differ, plus which steps need receipts.

## 3. Highest-upside feasible improvement (Round 2)
**A "fast judge path" reliability pass in v3.2.0, without new features:**
- **(i) Tighter defaults:** a first proof in at most 6 delegations and 4 vision calls. The default sweep becomes 6 items and about 30 vision calls, with "more" to continue. Show partial Tonight Check figures if a cap or timeout hits.
- **(ii) A photos-only Tonight Check line set:** what you've photographed, what to scan or photograph this weekend, and a Proof Score explained even at a low value.
- **(iii) Object-word synonyms**, with a fallback to scene and OCR search.
- **(iv) `references/quick-start.md`**, linked from SKILL.md: three prompts to try on any library, what each needs, and what output to expect.

Effort is about 1–1.5 days of Markdown and checker work. The risk is low to medium: it is wording and budget, which the rules allow. Re-score on the synthetic library and keep the video numbers in step. **It can be done before 21 Nov without NAS access.** Final tuning of the caps then happens on the test day.

## 4. Urgent fixes
- Round 1: **none.** Do not touch the submission.
- Round 2 prep: update `test-day/run-sheet.md` to v3.1.0. Add a timing log for vision and delegation latency to the test plan's first hour, and set the default caps from it.

## 5. Unknowns
- What the judge's NAS will hold: an empty, UGREEN-seeded or reset library. If it is empty, E1 stops the run and User Value collapses.
- Real latency of the on-device VLM, and whether UGOS prompts once per write or once per batch.
- The `ai-object-name` parameter format and its label vocabulary, and whether `meta` returns GPS.
- Whether judges will follow a quick-start doc, or improvise prompts.
