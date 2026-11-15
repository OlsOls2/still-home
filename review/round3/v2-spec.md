# Home Inventory Claim Pack v2.0 build spec (30 Oct 2026)

Synthesised from review/round3/judges.md, users.md, uiux.md, competitors.md. Read all four before building.

## Positioning (why we beat ~11 rival claim-pack Skills)
Baseline features every rival has (hashes, never invent prices, copy-not-move, Strong/Partial/Missing) are table stakes. Our headline differentiators:
1. **Proof baseline + re-verify**: at inventory save time store each evidence file's SHA-256 + date; at claim time re-hash and report "unchanged since <date>" per file. Proves evidence pre-dates the loss.
2. **Underinsurance & limits check (quote-only)**: total receipted value vs policy contents sum insured, single-item limit, valuables total, specified items; flags items over limit not specified; explains average/underinsurance risk by quoting the policy, never giving advice.
3. **Ownership vs Value proof split**: each item shows Ownership evidence (photos, box, manual, serial label) and Value evidence (receipt, bank/card statement line, order confirmation PDF) separately; "Proof Score" with the 3 cheapest actions to raise it ("Burglary drill: if emptied tonight you could prove £X of £Y; do these 3 things").
4. **"Last seen" proof**: date each item was last photographed; list items not photographed in >12 months to re-snap.
5. **Works with no inventory**: incident mode does targeted proof search for named items (OCR text photo search + filesystem + document search) instead of demanding a full scan.
6. **Theft AND damage paths**: theft asks crime reference number, circumstances block, first-hours checklist (police, insurer, block IMEI, photograph before tidying); flood/fire path collects post-incident damage photos, room "before" gallery, emergency-cost receipts, damage letter variant, no camera section.
7. **Insurer-ready pack**: 01 claim letter with summary box, item blocks to paste into online claim forms, evidence index E01.. with copy-matches-original ticks, one-page serial/IMEI list for police, camera snapshots exported into the pack (not expiring links) where the catalog supports export, "Purchase price (from receipt)" + "Replacement cost (you add)" + age columns. UK-first wording (claim letter, excess, specified items) but no hard-coded timezone: use NAS timezone.

## Technical fixes (from judges)
- Find receipts by OCR text (catalog's OCR-text photo search), not filenames; add test.
- Cap model calls per run (batching, resumable progress, stated caps) to avoid timeouts.
- Remove hard-coded GMT/BST line; use NAS timezone.
- Re-lookup tag ID after creation; tag files in one call if supported.
- Include removed cameras when listing.
- Strip people's names from event summaries before saving; no face recognition, say so.
- Match on serial/IMEI when invoice shows one.
- Save inventory to a fixed folder path.
- Camera evidence export option (verify in catalog).
- Fewer approvals: announce exact count up front, batch where supported (verify whether copy accepts multiple files), running tally; offer slim pack (1 photo + 1 receipt per item).
- Interpret "last night" as 18:00 yesterday–08:00 today, confirm.
- Remove "200-event timeline" claim anywhere (catalog default 10, no stated max).
- Every capability/flag used MUST be verified against uliya-skill-kit docs; anything not verifiable is phrased as "if available" with a fallback, never assumed.

## Conversation UX
Add references/conversation.md (linked from SKILL.md) with exact templates from uiux.md: start, progress "Step n of 4" with counts, draft review showing decisions first, completion messages, top 5 error states; plain language (no "SHA-256" to users; say "fingerprint"/"verifiable"); "nothing leaves your NAS"; ✓ Matched / ? Check / ✕ No proof symbols.

## Terminology
Use "verifiable integrity record" consistently (never "tamper-evident"). Hook: avoid flippant burglary line; candidate: "Burgled or flooded? Your proof is already on your NAS."

## Numbers
One set of numbers everywhere, taken from the synthetic library answer key (write them to repo/round2/synthetic-library/headline-numbers.json).

## Constraints
Uliya standard: SKILL.md entry point, references/*.md each linked from SKILL.md, no scripts/manifests in the Skill ZIP; name lowercase-hyphen; description ≤1024 chars; official checker must pass with 0 errors/0 warnings: `node uliya-skill-kit/scripts/check-skill.mjs <dir>`. ZIP ≤10MB. Brand-neutral (no third-party trademarks). No real personal data. Keep SKILL.md readable (target ≤ ~4,500 words; move detail to references).
