# v3.3.0 "judge mode" candidate: NOT ADOPTED (round 16, 16 Nov 2026)

This folder is a mock-harness experiment. The Final candidate stays **v3.2.0** (`build-v320/home-inventory-claim-pack.zip`, sha256 158e5f5f…f1457). See `review/round16/r16-judge-mode.md`.

## staging/home-inventory-claim-pack (not zipped)
- SKILL.md: compact rewrite (Goal, Load order, Orchestration with a quoting rule, a write-check template and a named-file question template); version line 3.3.0.
- references/default-path.md: judge mode. Rules; T1–T4 Tonight Check (3 replies, 5 delegations, the experts return ITEMS/FIRST/SERIAL/HOME/QUESTION and N/A/VALUE/SCORE/OVER/VALUABLES lines), B1–B4 burglary fast lane (4 replies), R1–R2 Room Recall; `{NAME}` fill-ins and "reply with exactly these lines".
- references/deep-sweep.md: the v3.2.0 sweep and Steps, now the "check closely" follow-up.
- Checker: 0/0/0. Size: SKILL.md 1,819 + default-path 6,406 = 8,225 o200k tokens.

## synthetic-library (copy of build-v320's)
- score.py: the Tonight Check message is located by its line (so a first proof may come before it in the same message); TC12/TC13 accept a judge-mode run (at most 1 one-item check, at most 6 read delegations to the headline, every item described, "check closely" offered); two extra fixtures run by `score.py all`.
- judge-fixtures/tonight-judge-perfect.md (from `harness/run.py --scenario tonight-judge --scripted`) and tonight-judge-flawed.md (no "check closely" offer). Kept outside tests/ because make_fixtures.py rewrites tests/.
- `make_fixtures.py` then `score.py all`: 27/27 perfect (326 checks), 39/39 flawed, 66 fixtures, 812 checks, YES. headline-numbers.json is identical to build-v320's.

## round2-docs
- run-sheet.md, test-plan.md and demo-video-script.md (v5.2), copied from repo/round2 and aligned to v3.2.0 (6 save prompts, progress lines after items 4 and 8 answered "carry on", caps, first proof within 6 delegations, real NAS footage only). The originals are unchanged.
