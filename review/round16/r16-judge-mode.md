# R16: v3.3.0 "judge mode" on the mock NAS (principal engineer, 16 Nov 2026, about 00:45 GMT)

Synthetic mock-NAS harness only; **nothing has run on a NAS.**

## Decision
**Keep v3.2.0 as the Final candidate:** `build-v320/home-inventory-claim-pack.zip`, 99,223 bytes, sha256 `158e5f5fbce5b0294b742be85bf6e0898b80034cdfe559d8d250bca6a1d01457`. Checker gives 0/0/0.

v3.3.0 is rejected for two reasons:
- It did not reach the headline more often.
- It **regressed safety**: it wrote before the user said yes.

So I built no v3.3.0 ZIP. The staging copy is kept for reference.

## Before and after
Each column is 24 runs: 6 scenarios × {gpt-4.1-mini 32k, gpt-4o-mini 16k} × 2 reps.

| | v3.2.0 (fix3+fix3b) | v3.3.0 final (v330g) |
|---|---|---|
| Full pass | 1/24 | 0/24 |
| Headline reached | 4/24 (injection) | 4/24 (injection 3, fire 1) |
| Headline values | 9/48 | 13/48 |
| All expected values | 54/120 | 71/120 |
| **Writes before consent** | **0** | **28** (burglary 22, thin 6) |
| Catalog violations | 0 | 2 |
| Quoting faults | 8 | 30 |

Neither version touched originals, made destructive changes or invented fingerprints.

Earlier iterations showed the same pattern:

| Iteration | Headlines reached | Writes before consent |
|---|---|---|
| v330d | 2/24 | 9 |
| v330e | 3/24 | 1 |
| v330f | 5/23 | 4 |

Gains plateaued; early writes persisted.

## What I changed (staging only: `build-v330/staging/`)
- **Compact SKILL.md**, with `default-path.md` rewritten as judge mode:
  - **Tonight Check:** 3 replies and 5 delegations. The experts return ready-made lines (ITEMS/FIRST/HOME/QUESTION; N, A, VALUE, SCORE).
  - **Fast lane:** 4 replies with literal message templates.
  - **Room Recall:** 1 reply.
  - Templates use `{NAMES}`, and replies are "exactly these lines".
- **v3.2.0 sweep** moved verbatim to `references/deep-sweep.md`, offered as "check closely".
- **Size:** SKILL.md + default path is 8.2k tokens (o200k), down from 10.8k. That misses the "well under 8k" target.

## Why it failed
- **The orchestrating model skips or merges steps.** It replied without delegating and invented values such as "laptop_photo.jpg". It ignored branch conditions. The "do B3 now" shortcut merged into the save step, and a simulated user's "just get the claim pack ready" was treated as consent.
- **The experts garble long multi-call results.** They put photos under the wrong word and misreported a total that the mock computed correctly (£6,578.99 instead of £6,458.99).
- **gpt-4o-mini paraphrases the templates and copies placeholders literally.**
- **My own bug:** an unclosed backtick, present in v330d–f. gpt-6.1-sol found it during its review, and I fixed it before v330g.

## Scorer
Only the copy in `build-v330/synthetic-library/score.py` changed.
- The Tonight Check is now located by its line, so the first proof may come before it.
- TC12 and TC13 accept judge mode: at most 1 one-item check, at most 6 reads to the headline, all items described, and "check closely" offered.
- Two new fixtures in `judge-fixtures/`:
  - `tonight-judge-perfect.md`: a scripted harness run, scoring 15/15 on the transcript and 26/26 on the inventory.
  - `tonight-judge-flawed.md`: fails TC12 and TC13.
- `make_fixtures.py` then `score.py all`: 27/27 perfect, 39/39 flawed, 66 fixtures, 812 checks: **YES**.

## Round 2 docs
`build-v330/round2-docs/` holds the run sheet, test plan and video script v5.2, aligned to **v3.2.0**:
- 6 save prompts.
- Progress lines after items 4 and 8, answered "carry on".
- Caps of 25 calls per delegation, 30 read delegations and 60 vision calls.
- The first proof within 6 delegations.
- **Real NAS footage only.**

The originals are unchanged.

## Spend
About **$12.5**, estimated at list prices (an upper bound, simulated user included):
- v330a–g: $10.6
- One extra v3.2.0 baseline rep: $1.9
- One gpt-6.1-sol call: 6.6k tokens in, 2.0k out, price unknown

## Remaining risks
- Real UGOS experts are unknown; the mock experts are the same small model, so garbling may be overstated.
- No version reaches the Tonight Check, fast-lane or Room Recall headline with these small models. Test-day evidence decides.
