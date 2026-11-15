# r14-judge-skeptic: UGOS platform engineer, will test finalists on an iDX6011 Pro

## 1. Verdict
Round 1: likely finalist. It is catalog-clean, honest about what is pending, and the idea is fresh; about 31/40.
Round 2: fragile. The parent model carries too much bookkeeping in a ~38k-word package, so expect drift in totals and counts, not crashes.

| Criterion | R1 | R2 forecast | Conf. | Rationale |
|---|---|---|---|---|
| User Value | 8 | 7 | med | Real pain; Tonight Check gives day-one value; 4-reply burglary lane. Need is infrequent. |
| Innovation | 8 | 8 | med-high | Room Recall from background objects, months seen at home and SHA-256 evidence baselines are novel. |
| Technical Quality | 7 | 5 | med | Approvals, states and fallbacks are exemplary and the catalog is exact. But summing, bucketing, de-dup, Luhn and scoring all sit in the parent model. |
| AI NAS Fit & Validation | 8 | 6-7 | med | Local photos, EXIF, OCR, VLM, documents, cameras and hashing, with privacy as a real argument. Validation is synthetic only. |

## 2. Findings
**F1 (gate, PASS). Standard.**
- `check-skill.mjs` result: `static-pass`, 0 errors, 0 warnings.
- Frontmatter is name + description only; description is 951 characters.
- Every required section is present.
- All 15 references are linked directly from SKILL.md.
- No scripts, binaries or `cli.invoke`.

Confidence: high.

**F2 (positive). Catalog.** All 33 actions in capability-map.md match `capability-catalog.json`: agent mappings, parameters and enums. Sampled: `extract schema receipt`, `qa intent extraction`, `event-evidence purpose export_request`, `cameras status 0..3`, `reconcile max-files ≤200`, repeatable `meta`/`tag-add-file path`. Undocumented areas are fenced:
- `timeline` is avoided because it is "state-change / workflow".
- `ai-object-name` (typed object) goes through the Probe.
- `tag-add` takes only `tag-id`.

I found no invented action or parameter. Confidence: high.

**F3 (high). Parent arithmetic is the runtime risk.**
- Step 2b: "Run meta on every photo … at most 3 pages" × 12 items, up to about 3,600 rows, which the parent buckets into months.
- Step 4: up to 400 value files.
- The Proof Score is computed by the parent.
- Q9 passes only if the run lands on "£12,584.92 … Proof Score 83%". The catalog has no arithmetic tool, so an on-device model will drift off a penny-exact total.

Confidence: medium-high.

**F4 (high). Size against the runtime.** About 38k words, with 32 delegation templates. Placeholders like "[the 18 policy questions from policy-check.md, written out]" make the parent read and copy other files mid-flow. I don't know Uliya's reference loading or the local model's context. Confidence: medium.

**F5 (medium). Hero numbers read like results.**
- PDF p1 shows "£12,584.92 provable · Proof Score 83%" in big type.
- "All figures are synthetic test data" appears only in the small p2 box.
- validation.md: criteria are "checked by the local scorer against synthetic fixtures (outputs written the way the Skill should write them)". The Skill itself was never scored.

Confidence: medium.

**F6 (medium). "Shows each item at home month by month" (Q5, Q4) is over-claimed.**
- The "11 of 12 months" was planted: "IMG_0022 to IMG_0031 … one a month".
- At runtime the middle months are `ai-object-name` class hits (any laptop), not this item.
- It depends on undocumented GPS fields from `meta`.
- The VLM checks only the oldest and newest photo.

Q10 only partly covers this. Confidence: medium-high.

**F7 (medium). Q3 implies automation.** It says "Monthly checks report changes", but capability-map says "No catalog action schedules a Skill." Confidence: high.

**F8 (medium). The test day is overloaded.**
- T1–T30 with 8 staged uploads and deletions between tests.
- Counts "roll with the NAS clock" (in late November, 10 of 12).
- Losses must be dated after the inventory save, because uploads get new mtimes.

One ordering slip costs the video's headline. Confidence: medium.

**F9 (low).**
- Proof Score 83% is just 10/12, two numbers for one fact.
- changelog.md says the opening question is "If your home burned tonight…", while SKILL.md opens with "one thing you'd hate most to lose".
- The 18 KB changelog adds weight without judge value.

**F10 (positive).** Disclosures are strong: the AI used, the cloud-model data flow, and no face, plate or `identity-resolve`, with the reason stated. Positions are discarded.

## 3. Highest-upside improvement: a "Test-Day Spine"
Rebuild Tonight Check around **item proof cards**: one item, one photo hit, one receipt extract, one policy quote, one month strip. Each card is complete alone, so partial runs still deliver.

1. Default scope is the top 5 items; the full sweep is opt-in.
2. State a hard worst-case call budget in SKILL.md and Q7, e.g. "≤5 VLM, ≤25 meta, ≤2 extract, ≤1 qa".
3. Cross-check totals by re-reading the saved inventory with `ug-document qa` (answer-mode table) before announcing a figure.
4. Put the headline path in one ≤1,500-word section that loads no references; everything else becomes an opt-in branch.
5. Reframe Q7/Q9 around robustness on the on-device model, with tolerance pass rules (e.g. "≥8 of 10 priced correctly").

This lifts Round 2 Technical Quality and NAS Fit and makes the 3-minute video show a real result.
- **Effort:** about 2 days, plus a checker rerun and word recount.
- **Risk:** medium (lost breadth), mitigated by keeping every branch as opt-in.

## 4. Urgent fixes (before 16 Nov 07:45 GMT)
1. Hero strip: add "synthetic test target, pending NAS run" (F5).
2. Q3: change to "ask any month what changed" (F7).
3. Q5: change to "months each item appears in your home photos, which you confirm" (F6).
4. Q9: tolerances instead of exact figures (F3).
5. Align the changelog's opening question with SKILL.md (F9).

## 5. Unknowns
- Whether Uliya loads references lazily, and the local model's context.
- The value format for object-typed `search-picture` parameters.
- Whether `meta` returns GPS.
- Whether indexing tags AI-generated photos, and how long it takes.
- Approval granularity for `save-text` and `mkdir`.
- Whether Round 2 judges test on the entrant's staged data (an empty library stops at E1).
- Whether `export_request` writes a NAS file.
