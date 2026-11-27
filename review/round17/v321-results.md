# Round 17: Still Home v3.2.1, build and verification results
Built 27 Nov 2026, about 20:45–22:00 GMT. Mock harness and synthetic library only; **nothing has run on a NAS**.

## Package
| | v3.2.0 (base) | v3.2.1 |
|---|---|---|
| ZIP | 99,223 B, sha256 158e5f5f…1457 | **105,142 B, sha256 `bd208164d4c485e86fea37607c15dd97ea73eab3391de9574df2658e4d1f20b9`** |
| Files / unzipped / largest | 17 / 250,126 B / 33.6 KB | 17 / 268,741 B / 38.0 KB (validation.md) |
| Description | 962 chars | 1,008 chars (limit 1,024) |
| Default-path instructions (SKILL.md + default-path.md) | 45,996 B (~11.5k tokens at chars/4) | 51,839 B (~13.0k tokens) |
| Uliya `check-skill.mjs`, folder | static-pass 0/0/0 | **static-pass 0/0/0** |
| Uliya `check-skill.mjs`, unzipped ZIP | static-pass 0/0/0 | **static-pass 0/0/0** (unzipped == folder, `diff -r` clean) |
| Catalog check (`review/round12/verify_catalog.py`) | 34 actions, 41 delegate lines, 1 known false positive | identical: 34 actions, 41 delegate lines, same 1 false positive (`filename-hint` inside the save-check bracket) |

No scripts, manifests or README in the ZIP. Snapshot, repo/skill, repo/dist, build-v320 and the PDF not modified (snapshot MANIFEST 22/22 OK; build-v320 ZIP still 158e5f5f…; no file under build-v320 or repo newer than the snapshot manifest). `final-v310` does not exist in this workspace.

## Scorer (synthetic library, `build-v321/synthetic-library/score.py all`)
| | v3.2.0 | v3.2.1 |
|---|---|---|
| Perfect fixtures | 26/26 (311 checks) | **27/27 (326 checks)** |
| Flawed caught | 38/38 | **42/42** |
| Fixtures / checks | 64 / 782 | 69 / 862 |
| Outcome | YES | **YES** |

New/changed: FL3 (4 links-only default, 5 with draft, 11 with copies), FL8 (letter drafted after reply 4 and before the first save prompt; nothing drafted, written or prompted before reply 4), FL13 (no copies by default), TC12 (progress lines only after "more"), TC15 (first-4 Tonight Check automatic, "more", Room Recall line, no writes until the full check). New fixtures: fast-lane-copies-perfect/flawed, fast-lane-early-letter-flawed (caught by FL8), tonight-check-first4-question-flawed (TC12, TC15), tonight-check-first4-write-flawed (TC5, TC6, TC15). Scorer fix: FL4 no longer reads "policy number" in "add your name, address and policy number" as a policy-check offer.

## Scripted harness (mock NAS; `build-v321/harness`, v3.2.0 baseline from `harness/`)
| Scenario | v3.2.0 | v3.2.1 |
|---|---|---|
| tonight | PASS · transcript 15/15, inventory 26/26 · 6 prompts · 28 delegations, 142 tool calls, 32 vision | **PASS** · transcript 16/16, inventory 26/26 · 6 prompts · 28 / 142 / 32 · first-4 Tonight Check and Room Recall line present |
| burglary (default) | PASS · 14/14, claim 20/20 · **11 prompts** · 7 delegations | **PASS** · 14/14, claim 19/19 (`--links`) · **4 prompts** · 8 delegations, 24 tool calls |
| burglary-copies (new) | n/a | **PASS** · 14/14, claim 20/20 · 11 prompts |
| fire | PASS · walkthrough 10/10 · 0 writes | **PASS** · 10/10 · 0 writes |
| injection | PASS · quoting 7/7 · 0 writes | **PASS** · 7/7 · 0 writes |
| Catalog / quoting faults, writes before consent, originals touched, cap breaches | 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 |

**Consent gate check** (`build-v321/verify/consent_check.py` on each transcript.json: any write, save prompt or `writing` call before the saving yes):
- v3.2.1: tonight 0 before "yes, save"; burglary 0 before reply 4, letter drafted after reply 4 and before the first prompt; burglary-copies the same; fire and injection 0 writes.
- v3.2.0 baseline: burglary has **1 `writing` call before reply 4** (event 10), confirming gate 1; others 0.

**#5 kept, not reverted:** the scripted harness and scorer pass with zero writes before consent.

Caveat: the scripted model replays the fixtures, so these runs prove that the Skill design, fixtures, mock NAS and scorer agree. They are not evidence of model compliance. No live-model runs were made this round; the last live evidence (v3.2.0, 4 of 24 runs reached the headline) is unchanged.

## Test-day clock (`--as-of`)
- **D = 2026-11-28 (PST):** generate, make_photos, make_fixtures and `score.py all` → 27/27, 42/42, YES. Laptop 11 of 12, no photo in May 2026, last at home 2026-11-18, receipt r01-northgate-2024-04-09.pdf, Tonight Check £12,584.92 for 10 of 12, burglary 4 / 11 prompts, notify by 2026-12-28. Saved: `build-v321/verify/headline-numbers-asof-2026-11-28.json`.
- **D = 2026-12-04: the build fails** (`make_fixtures.py` assertion "laptop"). With a December D the history moves 2 months, so photos from 5–22 Oct land after D (the laptop's last photo at home on 2026-12-18, the running watch on 2026-12-11). Before the loss, the laptop then reads 10 of 12 with two empty months. **This is not a v3.2.1 regression:** the v3.2.0 library fails the same way (`verify/asof-2026-12-04-v320-library-failure.txt`). It affects any D from 1 to 4 Dec. The test plan and run sheet now say so. Not fixed this round (see risks).

## Cross-artifact consistency (`build-v321/verify/consistency.py` → `verify/consistency.txt`): 27/27 pass
Checks cover SKILL.md, all 16 references and the 3 Round 2 docs:
- no "send-ready", "ready to send" or the old originals line
- "ready for you to check and send" in the description, conversation, incident-paths and the video
- burglary 4 (links only) wherever a burglary count is given, and 11 only as the with-copies count; headline-numbers 4/5/11/12
- inventory first save 6
- the letter drafted after reply 4, with no "After reply 3, the letter"
- the first-4 "Say "more"…" line and the Room Recall trigger, worded identically everywhere
- the first prompt identical in quick-start, test plan, run sheet and video
- window 28 Nov–4 Dec 2026 and deadline 6 Dec 23:45 PT (07:45 GMT Mon 7 Dec) in all 3 docs, with no stale dates
- no internal review or build paths in the Skill or the docs
- version 3.2.1
- shared-folder wording, removal steps, money figures

## What changed (summary; full list in `build-v321/CHANGES.md`)
1. Gate 1: the letter draft (Step 14) runs only after "yes, save", as the first action of Step 15.
2. Gate 3/4 wording:
   - Contents of originals are never changed, and a tag and an album are added only on the user's yes.
   - "Ready for you to check and send" once the user adds their name, address and policy number.
3. Gate 2: when the home folder has no receipts and no policy, the first proof's last question asks for a shared folder by name, or "no receipts".
   - The answer feeds Step 3 (receipts, plus a policy find) and Step 10, and is saved as `receipts_folder`.
   - It adds no reply and no delegation (first proof still at most 6).
   - The scope line is corrected.
4. Burglary defaults to links only, 4 save prompts (5 with the letter draft); "with copies" gives 11 (12).
5. The first-4 Tonight Check appears automatically, followed by "more". Room Recall can run before any loss.
6. quick-start.md:
   - a 3-line judge script
   - the strip from `-part2`
   - removal steps
   - a timing table
7. Round 2 docs:
   - new dates
   - video script v6 on the tightened shot list, with the capture checklist and fallback cut
   - the 8 test-day checks
   - the optional real-room segment
   - no internal paths

## Files
- Skill: `build-v321/home-inventory-claim-pack/` and `build-v321/home-inventory-claim-pack.zip`.
- Build script: `build-v321/build_skill_zip.py`. Changelog: `build-v321/CHANGES.md`.
- Round 2 docs: `build-v321/round2-docs/{run-sheet,test-plan,demo-video-script}.md`.
- Synthetic library: `build-v321/synthetic-library/` (its score output is in `score-results-v321.txt`).
- Harness: `build-v321/harness/` (runs in `runs/v321-*`). The v3.2.0 baseline runs are in `harness/runs/r17-base320-*`, which is scratch.
- Verification: `build-v321/verify/`, holding the consent and consistency scripts and outputs, plus the as-of results.

## Remaining risks
1. **December test day (high).** The `--as-of` build fails for D = 1–4 Dec (pre-existing).
   - Fix before such a day: keep shifted history before D in `clock.hist`. One option is to clamp dates that land on or after D in D's month to D−1 before 17:00, keeping them more than 10 minutes apart.
   - Then re-check the laptop's 11 of 12 and re-score. D = 1 Dec would still lose its December photo.
   - D = 28–30 Nov is fine; 28 Nov was verified.
2. **Instruction size grew.** The default path is about 51.8 KB, up from 46.0 KB (about +1.5k tokens), against judges' concern about heavy orchestration for small on-device models. Live small-model compliance was already weak (4 of 24 reached the headline in v3.2.0) and is untested for v3.2.1.
3. **The first-4 Tonight Check only appears to help.** It shows Proof Score 100% for 4 of 4 and then 83% for all 12, which could read as a drop. Judge this on the day. The wording says "first 4 of 12 items".
4. **The links-only pack puts more work on the user.** They must attach the proof files from the paths listed in 02-evidence-index. The pack-saved message offers "copy the evidence". `score.py claim --case noinv --links` (the T10 links pack) has no fixture yet.
5. **Room Recall before any loss** (T46) has no scorer fixture. With `upload-for-T13/` present, the after-fire photo falls inside a no-loss window.
6. **Photos-only and E1 fixtures** still use the v3.2.0 batch lines (their scorers don't check batch wording). The first-4 behaviour is scored only on the full library.
7. **Gate 2 shared-folder question** is untested in the harness (it needs a library with Documents in a share). It is covered by T44 on the day.
8. **Every NAS behaviour is still pending NAS validation**: probe forms, the save-prompt pattern, whether `writing` prompts, content-ref, timings and the `-part2` strip rendering.
