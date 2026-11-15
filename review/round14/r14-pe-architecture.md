# r14-pe-architecture: Principal Software Engineer #1

## 1. Verdict
Statically clean, catalog-accurate, and every headline number adds up. Runtime design is the risk: about 150 KB of instructions per path, all aggregation left to the parent model, and Core 1 in an impossible order. The scorer tests fixtures, not the Skill.

## 2. Findings

**Verified (ran it)**
- Checker: static-pass, 0 errors / 0 warnings / 0 info, on both the frozen dir and the unzipped ZIP (byte-identical). The checker only parses delegates in SKILL.md. The 22 delegates in the references also pass (I appended them to a copy).
- Scorer (/tmp copy): `score.py all` exits 0, 19/19 perfect, 19/19 flawed caught, 384 checks. Same as the committed results.
- Arithmetic is correct:
  - the 10 receipts sum to £12,584.92;
  - Proof Score 10/12 = 83%, 11/12 = 92%;
  - £13,033.92; £4,598; £6,458.99;
  - 30 days from 28 Oct is Fri 27 Nov.
- "33 actions / 7 CLIs" is correct, and every action, parameter and enum used is in catalog 2.0.0.

**Findings (read-only judgment unless marked)**
1. **GATE: Core 1 order is impossible (high confidence).**
   - First proof prints "Seen at home: 11 of 12 months" (conversation.md, PDF Q4).
   - But the home GPS cell is asked "once, after Step 1" (possession-timeline.md; conversation.md:81), and First proof runs before Step 1.
   - The test photos do carry GPS (make_photos.py:177).
   - So the runtime must either ask an unscripted question or label "at home" with no home confirmed, which breaks its own rule.
2. **HIGH: Tests can pass while the Skill fails (verified).**
   - The first-proof "perfect" transcript has 1 `meta` call, no time window, no `vision-vlm` and no home question, yet outputs a 12-month strip.
   - The fast-lane gold omits the Step 14 `writing` call, and its single `sha256sum` takes 7 `path=` values (the catalog says path is not repeatable).
   - score.py checks strings and counts only: no provenance, call sufficiency or catalog validity.
3. **HIGH: Quoting.**
   - Delegates must be single-quoted (checker rule), but they carry item names ("Diver's automatic wristwatch"), the user's words, home labels (apostrophes allowed, homes.md:19) and whole documents (Step 15 save-text).
   - There is no escaping rule, so the first apostrophe can break a delegation.
4. **HIGH: Output size and arithmetic done in prose.**
   - Step 2b says "Run meta on every photo": up to 3×100 photos for each of 12 items, i.e. as many as 3,600 rows with raw GPS returned to the parent.
   - The parent then rounds to 3 decimal places, finds the busiest and neighbouring cells, buckets months, checks Luhn digits and splits DST, all without code.
   - This contradicts "positions never passed to another step". The 54-photo synthetic library hides it.
5. **HIGH: Context size.**
   - About 149–155 KB (~38k tokens) per path before any tool results. conversation.md (36 KB) is mandatory.
   - changelog.md and validation.md (38 KB, test-only) are linked as reading.
   - Sam's numbers and paths appear 37× in the runtime references, so a model that copies the examples passes test day undetected.
   - A local model's context may truncate this.
6. **MEDIUM: Burglary with no inventory, "same 4 replies".** Step 10 → Step 2b needs a home cell, and no reply confirms it.
7. **MEDIUM: The copies offer contradicts itself.** SKILL.md Step 9 offers copies with reply 4; Step 15 says "after the pack"; claim-pack-layout defines both.
8. **MEDIUM: Missed headline.** Unspecified valuables total £5,626.99 against a £5,000 limit (clause 4.4, validation T3), but the Tonight Check shows only single-item limits.
9. **LOW:**
   - the probe's "5 checks" actually runs checks 0, 1, 2, 3 and 5;
   - "6 groups" (room-recall.md:106) vs "6 photos" (SKILL.md);
   - the fingerprint "matches your emailed copy" assumes the user kept the hash.

**Send-ready pack by default: feasible.**
- **Copies via `cpmv`:** the only documented route. `src` is not repeatable and approval is per call (gateway), so N files cost N extra prompts: Sam 4+7 = 11, a 10-item claim about 24.
- **Reject the batch routes:** `batch-move` (actionType undocumented) and `organize`, because both move originals.
- **Recommended:**
  - copies by default when there are 8 files or fewer;
  - above that, one claim tag on every exhibit via a single `tag-add-file` with repeated paths (+1–2 prompts) for bulk select in File Manager (pending validation);
  - re-announce the count if probe check 4 shows per-delegation approval.
- **Cost:** the PDF's "4 save prompts" must become "11, send-ready".

## 3. Highest-upside investment
**A mock-NAS harness with a real LLM in the loop, then a minimum-path rewrite driven by what fails.**
- **The harness:**
  - five mock experts over out/nas returning catalog-shaped envelopes;
  - every call validated against capability-catalog.json (parameters, repeatability, enums), approvals simulated, quoting parsed;
  - the frozen Skill loaded into one cloud model and one model with a local-size context, running T23–T28;
  - transcripts scored with score.py plus a new provenance check: every £, % and SHA value shown must appear in an earlier result.
- **What it catches:** findings 1, 2, 3 and 6 immediately; it also measures finding 5.
- **The rewrite:**
  - children aggregate (Step 2b returns month and place counts, never GPS);
  - home question asked first;
  - path-scoped references of about 60 KB or less;
  - changelog and validation out of the ZIP;
  - placeholders instead of Sam's numbers in the templates.
- **Effort:** 2–3 days harness, 1–2 days fixes.
- **Risk:** low to medium, since the checker, scorer and harness rerun after each change.
- **Upside:** Round 2 reliability, plus an honest Q8 line: "N of M flows pass in simulated execution; not a NAS run".

## 4. Urgent fixes (before 2026-11-16 07:45 GMT)
1. Put the home-place question (or the E10 default) before First proof and in the no-inventory path.
2. Add a delegate quoting rule (escape `'`).
3. Cap Step 2b `meta` and have the child return counts.
4. Unlink or remove changelog.md and validation.md from the runtime.
5. Make copies a single offer; add the valuables-limit line to the Tonight Check.
6. Fix the gold transcripts so they obey the catalog.

## 5. Unknowns
- The runtime model and its context size.
- How nested quotes are parsed.
- Approval granularity.
- Whether `meta` returns GPS fields.
- Scene search vocabulary.
- File Manager's tag view and bulk download.

Everything about NAS behaviour is pending NAS validation.
