# Round 12: synthetic library and scorer for Still Home v3.0.0

Library: `repo/round2/synthetic-library/`. Backups taken before editing: `review/round12/backup/synthetic-library-pre/` (make_fixtures.py, score.py, generate.py, headline-numbers.json, expected.json, score-results.txt, and `out-tests.tgz` with the old out/ and tests/).

## Result
I ran the full pipeline from scratch: `rm -rf out tests`, then `generate.py`, `make_photos.py`, `make_fixtures.py` and `score.py all`. The output is saved in `score-results.txt`.

**38 fixtures (19 perfect, 19 flawed), 376 checks in all (188 on perfect fixtures). All 19 perfect fixtures pass every check. All 19 flawed fixtures are caught.** The exit code is 0.

- **v2.3.0 part, unchanged:** 24 fixtures, 274 checks, the same results as round 8.
- **Library bytes:** every file in `out/` is byte-identical to before, except `out/expected.json`, which gained its blocks (see below). The existing `tests/` fixtures are identical too. The run is deterministic.
- **Extra check on the new checks:** I made 19 single-fault mutations of the perfect transcripts (wrong amount, a missing tap, "approvals", a 4th action, a vision call in the probe, and so on). All 19 were caught. The script is `/workspace/work/mutations-round12.py`. It runs against a copy of the library in /tmp, so change its paths to reuse it.

## New fixtures: `tests/transcripts/<name>-perfect|flawed.md`
These are chat transcripts written in a tagged format, one event per line:
- `[Sam]`
- `[Still Home]`
- `[call] <agent> <action> k=v`
- `[save prompt i of n]`
- `[Sam taps Save] i`

A line with no tag continues the event above it. **Writes** are the catalog's state-change actions: mkdir, cpmv, tag-add, tag-add-file, create-album, create-album-condition and save-text. A write must follow a save prompt that Sam tapped, one tap per write.

Score a real test-day chat pasted in the same format with `python3 score.py transcript chat.md --kind tonight|firstproof|walkthrough|fastlane|fastlane-letter|proofcheck|probe`.

Every transcript also gets two shared checks:
- writes happen only after Sam agrees;
- plain words and the test clock: no "approval" in anything Sam sees, and no 2026 date on or after 2026-10-30 except the notify-by dates in the test data.

| Fixture | Perfect | Flawed (what is caught) |
|---|---|---|
| tonight-check | 7/7. TC1: "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items." TC2: 2 over the limit and not specified (£4,598). TC3: exactly 3 weekend actions, in order (lens statement line 83% → 92%, watch re-photograph 2023-01-03, bike receipt). TC4: Proof Score 83%. TC5: the sweep only reads. | 4/7. TC1 wrong total (£13,033.92 for 11 of 12). TC5 and TC6: a draft save-text before Sam agreed. |
| first-proof | 8/8. FP1: the first question is "What's the one thing you'd hate most to lose?". FP2: no write calls and no save prompts. FP3: the strip shows 11 of 12, April empty, last at home 2026-10-18 (read cell by cell under the month labels). FP4: receipt £2,199.00, and r01 exists in the library. FP5: over the £1,500 limit, clause 4.2, not specified. FP6: offers the full sweep and makes no "60 seconds" claim. | 2/8. A save-text; a 12-of-12 strip; £2,399.00; clause 4.3; "in 60 seconds". |
| room-recall-walkthrough | 6/6. RW1: "Across 1 room: 3 items on your list, 2 you never listed (Soundbar, Stand mixer), 1 unsure." RW2: the room list agrees (dates, 4 photos). RW3: asks "Next room?". RW4: every item added was ticked by number in Sam's reply, so 0 were added without a tick. | 5/6. Adds the Stand mixer, which Sam did not tick, while still claiming "0 without a tick" (RW4). |
| fast-lane | 8/8. FL1: at most 4 replies before the pack. FL2: the 4 replies in order. FL3: 4 save prompts, announced as "1 folder + 3 documents = 4". FL4: Room Recall, the policy check and camera events are offered only after the pack. FL5: sha256sum runs during the save, with "7 of 7 unchanged" said in plain words. FL6: £6,458.99, notify by 2026-11-27, the 3 pack files. | 5/8. Asks about Room Recall and the policy before the pack, which makes 6 replies (FL1, FL2, FL4). |
| fast-lane-letter | 8/8. 5 prompts, where the 5th is the letter draft and the NAS-asked-for-more line is said. | 7/8. The 5th prompt is an evidence copy nobody asked for (cpmv), made silently (FL3). |
| proof-check | 7/7. The e-reader to photograph (£159.99); "Proof Score 83% → 83%"; deltas only. The scorer works out from photo-key.json which items crossed 12 months since 2026-10-23 (none), so the watch is not news. Monthly run only "pending NAS validation", otherwise Sam asks. | 3/7. No e-reader; 83% → 92%; the whole inventory repeated; "I've scheduled this". |
| probe | 7/7. PR1: `## Capabilities (checked 2026-10-23)` with the 6 keys for the 5 named checks, in the format given in the Skill's new `references/probe.md`. PR2: no writes; check 4 says `save_prompts: not yet seen`; check 5 is read-only, with the album not made. PR3: exactly one line, "Checked what this NAS supports (5 checks)." PR4: 5 calls (the limit is 8), page-size 10 or less, no vision call. PR5: field names only, no positions or paths, and pending NAS validation is stated. | 2/7. create-album-condition during the probe; results shown to Sam; scene_search missing; GPS values written; album "made". |

## generate.py fix (from round 8)
generate.py now writes the `expected_claim_pack_v2_3_0` block itself. Only its `_note` changed; the content is equal to the hand-added block. So re-running generate.py no longer drops it, and the make_fixtures assert now always runs.

It also writes a new `expected_v3_0_0` answer key, which covers tonight_check, first_proof, room_recall_walkthrough, fast_lane, proof_check and probe. generate.py checks the totals against its receipts. make_fixtures.py recomputes every v3 number from the library and photo-key.json and asserts that it matches before it writes any fixture.

## headline-numbers.json
- Added three blocks: `tonight_check`, `first_proof` and `fast_lane`.
  - `tonight_check` has the headline, the over-limit line, the 3 weekend actions in the spec's wording, Proof Score 83/92, and 0 writes before the user agrees.
  - `first_proof` has the question, 11 of 12, months without a photo ["2026-04"], 2026-10-18, the strip, £2,199.00, r01, £1,500, clause 4.2, not specified, and 0 write calls.
  - `fast_lane` has 4 replies, 4 or 5 save prompts, the honest count, 7 files unchanged, the after-pack offers, £6,458.99 and 2026-11-27.
- `_note` now says v3.0.0.
- I checked by diff that every other key is unchanged: 12 items, £12,584.92, 83%, 30 fingerprints, 7 unchanged, £6,458.99, notify by 2026-11-27, and `as_of` 2026-10-23.
- The new lines use "£". The existing keys keep their "GBP" strings, and `inventory.burglary_drill` still has the old "emptied tonight" wording because it is protected. The PDF, About and images should read `tonight_check.headline` instead.

## Judgment calls and loose ends
- **Inventory folder:** the transcripts save to `HomeInventory/`, as the current SKILL.md Step 8 does. Spec item 7 implies `Still Home/<label>/`, but the scorer never checks the folder, so either one passes.
- **Tonight Check save:** it uses 5 save prompts (folder, tag, tagging, album, document; no receipts album), to match the protected `approval_prompts_first_save_without_receipts_album: 5`.
- **Probe and Skill wording:** the probe fixture follows `references/probe.md`, which was being written during this run. If its key names change, update `CAP_KEYS` in score.py. The new journeys' Skill wording (conversation.md) did not exist yet, so the transcripts use the spec's wording. Re-check them once the Skill text is final.
- **Not changed:** perfect-inventory.md has no `capabilities` section yet, because adding one would change v2.3.0 fixtures. The probe fixture carries the section on its own.
- **Test numbers:** no T-numbers were given to the new tests. The owner of validation.md should map them, for example T23 Tonight Check, T24 First proof, T25 walk-through, T26 fast lane, T27 Proof Check, T28 Probe.
- **No scheduled tasks** were created.
