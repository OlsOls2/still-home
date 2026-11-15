# Round 8 build: Skill v2.3.0 (6 Nov 2026)

## Edits
- `repo/skill/home-inventory-claim-pack/references/validation.md` line 52 now reads: "Scorer: 12 perfect fixtures pass, 12 flawed caught, 274 checks (137 on perfect fixtures); each flawed fixture fails at least one check." I checked this with `python3 score.py all` in `repo/round2/synthetic-library`. That run includes burglary-copies, so it covers `--copies` mode. It reports 12/12 perfect (137 checks) and 12/12 flawed caught. Adding up the per-fixture totals gives 274.
- Stale strings I fixed:
  - `repo/README.md`: (v2.2.2) changed to (v2.3.0).
  - `repo/round2/test-plan.md`:
    - The title now says v2.3.0.
    - In Core 2, the old text ("slim pack… 12 approvals… Approval i of 12… all copies match") is replaced by the Quick pack wording: 4 approvals (5 if the letter draft prompts), copies opt-in (11 in all), and the folder holds 01/02/03.
    - In T9, "04-police-serial-list" now reads "the police serial list in 03-incident-record".
  - `repo/round2/test-day/run-sheet.md`: v2.2.2 changed to v2.3.0 in two places.
- Strings I left as they are, on purpose:
  - The `changelog.md` history entries.
  - "red bike": this is the T18 Timeline fixture, which is a real fixture and correct.
  - `evidence/`: every remaining mention is copies-only (name clash, capability map, edge cases, conversation "12 in total" for copies plus the clash).
- PDFs: all three copies are identical (md5 12d8e818…). They already say v2.3.0 and contain none of the stale strings, so I did not touch them.
- Date strings after 2026-11-16 that remain are fixture policy deadlines and are correct: notify-by 2026-11-20, 2026-11-25 and 2026-11-27 (protected). The changelog also mentions "no 2026-11-23 dates remain". All ZIP timestamps are 2026-11-06 09:00 or earlier.

## Checks
- Mirror: `rm -rf` followed by `cp -a`. `diff -r` is clean.
- `check-skill.mjs` gives static-pass 0/0/0 on the source, the mirror and the unzipped ZIP. The unzipped ZIP also matches the source under `diff -r`.
- `review/round8/verify_catalog.py <skill>` checks:
  - the 33 capability-map rows (action, effect/approval, params, CLI→agent);
  - all 36 delegate lines across SKILL.md and the 12 references (target agent exists, hyphenated action names belong to the target agent, params belong to the target agent);
  - inline `ug-x action` mentions.

  Result: **problems: none** on the source and on the mirror. It also prints single-word matches for checking by eye. The ones it prints are all English words, or "timeline" as part of event-timeline.

## Artifacts
| File | Bytes | Entries | SHA-256 |
|---|---|---|---|
| home-inventory-claim-pack.zip (= out/, = repo/dist/, byte-identical) | 69,533 | 15 | 35813396b8a88b51ff961a73b0b751e6b5f6fd0a7f467a8fb6a8566c56a2ba72 |
| home-inventory-claim-pack-repo.zip | 6,479,855 | 156 | 25e93a9b6aa521ca0a94fde53b1341f0130f7b380e3455722ba7da6493b9c0cb |
| test-day-nas-files.zip | 10,222,190 | 145 | 1061c5be84bad718caee9ffd07f46b498167f76e107816c5787e8064bfb4ee17 |

- **Skill ZIP**: built with `review/round8/build_zip_v230.py` (fixed timestamp 2026-11-06 09:00, fixed order). A second build was byte-identical.
- **Repo ZIP**: built with `review/round8/build_repo_zips_v230.py`.
  - Old entries whose files no longer exist were dropped: the 03-incident-timeline and 04-police-serial-list files, and the default-pack `evidence/` folders.
  - New files were added: burglary-copies-perfect/flawed and the 03-incident-record files.
  - `synthetic-library/out/` and `__pycache__` are excluded, as before.
  - Every file in the ZIP matches the repo tree.
- **Test-day ZIP**: contains no expected.json, photo-key.json, headline-numbers, score or fixture files. Its `UPLOAD-ORDER.txt` comes from `review/round8/UPLOAD-ORDER-v2.3.0.txt`, which has the version updated plus one line asking you not to move uploaded files, because Quick pack exhibits stay at their original paths.
- **Backups** of the v2.2.2 ZIPs: `review/round8/backup/`.
