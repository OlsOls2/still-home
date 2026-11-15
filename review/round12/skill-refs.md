# Round 12: Skill reference files (v3.0.0)

Scope: `repo/skill/home-inventory-claim-pack/references/*`, except conversation.md, capability-map.md and changelog.md. Follows review/round12/spec-v3.md. Numbers come from repo/round2/synthetic-library/headline-numbers.json. No new numbers.

## New files
- **probe.md**: the 5 first-run checks. Each one has its call, pass result, fallback and the `capabilities` key it sets. Reads only, about 5 calls (at most 8), no vision, one user line. Check 4 (save-prompt granularity) is worked out from the first write the user approves. Check 5 tests only the read half (search-picture ocr-contains TOTAL); the album itself is made only on the user's yes.
- **tonight-check.md**: First proof (laptop 11/12, no April, 2026-10-18; £2,199.00; over the £1,500 limit, clause 4.2, not specified), the Tonight Check message, Proof Check deltas (e-reader £159.99; 83% → 83%) and the fallback when scheduling isn't available.
- **homes.md**: optional labels, `Still Home/<label>/`, what each home keeps, condition record deferred.

## Changed
room-recall.md (walk-through, total line, no-inventory mode, ticks/unsure/excluded), inventory-record.md (Capabilities section, `home:` line, Tonight Check), incident-paths.md (burglary fast lane), claim-pack-layout.md (save prompts, fast-lane camera line, post-pack files 04/06/01-claim-letter-2, fingerprint wording), edge-cases.md, disclosures.md, validation.md (T23–T29, First hour now maps to probe.md, T5/T7/T8/T9/T13 adjusted; scorer counts line untouched).

## For other workers (please align)
1. **Default folder**: an unlabelled home stays `[home folder]/HomeInventory`, so existing inventories still load. Only labelled homes use `Still Home/<label>/`.
2. **Fast lane**: cameras are offered after the pack. 03-incident-record now reads "Camera events: not reviewed in this pack" or "No cameras are set up.". Chosen events go in a new `04-camera-events`. Room Recall ticks go in `06-additional-items`. **The scorer's T9 fixture for 03 needs updating.**
3. Reply 4 can be "yes, save, it matches" (inventory fingerprint check) so it doesn't add a 5th reply. There is no letter "ok" review on the fast lane.
4. Step numbers (0–15, 2b, 10b) are still referenced. SKILL.md should keep them.
5. The conversation.md Step 15 template should say "save prompts" and "Save prompt i of k".
