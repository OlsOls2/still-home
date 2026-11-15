# Round 8 – Skill docs: v2.3.0 "Quick pack"

Checker: `node uliya-skill-kit/scripts/check-skill.mjs repo/skill/home-inventory-claim-pack` → 0 errors, 0 warnings, 0 info.
SKILL.md: 4,296 words (wc -w; was 5,203). Description: 866 chars. Mirror ./home-inventory-claim-pack/ re-copied (rsync not installed; rm + cp -a; diff -r clean).

## Quick pack (all marked pending NAS validation)
- Default: Claim-YYYY-MM-DD with 01-claim-letter, 02-evidence-index, 03-incident-record (camera events + police serial list) or 03-damage-record = 1 folder + 3 documents = 4 approvals (5 if letter draft asks). No copies; exhibits cite original NAS paths; fingerprints re-checked on originals (Step 11).
- 02 Part A: exhibit, item, what it shows, original path, SHA-256, since-inventory status, seen-at-home; Part B: size, modified, EXIF date (+ copied path / match only with copies).
- Copies opt-in: folder = Claim-…/evidence (still 1), +1/file, name clash +1 only with copies; after saving = 1 folder + N + 05-copy-record.
- Counts: burglary 4(5) / 11(12); no inventory 4 / 11; flood 4 / 13.

## Files changed (repo/skill/home-inventory-claim-pack/)
- SKILL.md: Goal, Orchestration approvals, Steps 12a/13/14/15, completion, version 2.3.0; prose trimmed; Step 5b, receipts album, statement qa and Room Recall delegations moved out with pointers.
- references: claim-pack-layout (rewritten pack sections, 04 merged into 03-incident-record, exhibit paths original), conversation (tally + Step 15 + ready templates; "taps" → "approvals"), edge-cases, capability-map (cpmv/mkdir rows, copy rows, new document-write approval row), validation (T9/T10/T11, "First hour on test day" 5 checks, pending list), policy-check (Renewal Watch delegation), inventory-record (statement + Receipts to file album delegations), room-recall (both delegations), incident-paths, disclosures (one line each), changelog 2.3.0.

## Notes for other workers
- Example exhibit paths now Photos/Home/IMG_0019.jpg, Documents/Receipts/r01-northgate-2024-03-09.pdf — fixtures/scorer should expect original paths, 03-incident-record, no 04 file, no evidence/ folder by default.
- validation.md scorer counts line (11 fixtures / 114 checks) left untouched for the scorer worker.
