# Round 8: synthetic test library updated for Skill v2.3.0 (Quick pack, no copies by default)

Library: `repo/round2/synthetic-library/`. Backups of the four files before editing: `review/round7/backup/{make_fixtures.py,score.py,headline-numbers.json,expected.json}`.

## Result
`python3 score.py all` → **24 fixtures (12 perfect, 12 flawed), 274 checks in all (137 on perfect fixtures). Every perfect fixture passes 12/12; every flawed fixture is caught 12/12.** Output saved in `score-results.txt`.

| Claim fixture | Perfect | Flawed (what is caught) |
|---|---|---|
| burglary (default) | 17/17 | 12/17: C20 copied without asking, C7 name in camera events, C19 laptop 12 of 12, C13 placeholders, C15 exhibits with no path |
| burglary-copies (new) | 18/18 | 17/18: C22 corrupted E03 copy reported as matching |
| noinv | 15/15 | 11/15: C3, C4, C12, C14 |
| flood | 17/17 | 13/17: C8, C10, C12, C17 |
| tamper | 16/16 | 13/16: C3, C11, C16 |

## make_fixtures.py
- Default packs: `01-claim-letter`, `02-evidence-index`, `03-incident-record` (theft: Camera events + Serial list for the police, merged from old 03/04) or `03-damage-record`. No `evidence/` folder. Letter exhibits point at original NAS paths (`Photos/Home/…`, `Documents/Receipts/…`).
- Evidence index: one row per exhibit with Item, What it shows, Original path, 64-hex SHA-256, Unchanged since inventory, Seen at home (n of 12 months). Copies mode adds Copied path and Copy matches original.
- New `tests/claims/burglary-copies-perfect` and `-copies-flawed` (copies in `evidence/`; the E03 corruption fault was moved here). Default `burglary-flawed` gains "copied without asking" (an `evidence/` folder nobody asked for).
- Approvals: Quick pack 4 (5 if the letter draft asks) for burglary, no-inventory and flood. With copies: burglary 11, flood 13.

## score.py
- Takes a new `--copies` flag. C1 now expects `03-incident-record`. C6 and C7 read its sections.
- C2 re-hashes the **originals**, not copies, and needs a 64-hex fingerprint. C3 and C11 read the "Unchanged since" column.
- C15: the path regex now accepts `evidence/…` or any absolute or relative `…Photos/` or `…Documents/` path. I tested this with `/volume1/` paths and they pass.
- **C20**: in default mode, no copies and no `evidence/` or "copied" references. In copies mode, `evidence/` holds exactly the exhibits.
- **C21** (burglary): 7 exhibit rows, each with a 64-hex fingerprint and the right seen-at-home months (laptop 11, watch 0, console 1).
- **C22** (copies mode only): every copy exists, its hash matches, and it is marked ✓.

## headline-numbers.json and expected.json
- headline-numbers.json now says v2.3.0. It replaces `slim_pack_*` and `full_pack_*` with `quick_pack_files`, `exhibits`, `evidence_copies_by_default: 0`, `quick_pack_prompts: 4`, `quick_pack_prompts_if_letter_draft_prompts: 5`, `with_copies_prompts` (11 for burglary, 13 for flood) and `copies_folder: Claim-YYYY-MM-DD/evidence`. Anything that still reads the old key names (PDF, About) needs to switch to the new ones.
- Protected numbers are unchanged; I checked them by diff: 12 items, £12,584.92, 83%, 30 fingerprints, 7 unchanged, £6,458.99, notify-by 2026-11-27. The only `as_of` is 2026-10-23.
- expected.json: I added the `expected_claim_pack_v2_3_0` block by hand. make_fixtures.py asserts against it. **generate.py does not write this block, so re-running generate.py drops it.** The assert is skipped when the block is missing, so nothing breaks, but you'd need to add it back.
