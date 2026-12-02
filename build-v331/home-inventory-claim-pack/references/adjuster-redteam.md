# Adversarial Adjuster Simulator & Duplicate-Claim Fraud Shield

Loaded only when the user asks to red-team their inventory or claim ("red-team my claim", "simulate an adjuster", "what would an insurer actually pay", "check for duplicate receipts"), or when Stage 3 / Step 11 runs the duplicate receipt guard.

## Safety & privacy rules

- Read-only until the user explicitly confirms `"yes, save"`. Never delete, move, or modify duplicate files.
- Quote policy clauses word for word; never give insurance advice or accuse the user of fraud. Phrase findings calmly as pre-claim hygiene checks.
- Strictly 1 PDF per `document-agent` delegation; at most 10 paths per `file-agent` hash delegation; at most 25 tool calls per delegation.

## Step A — Duplicate-Claim Fraud Shield (`ug-filemgr scan-dedupe`)

Run inside `file-agent` before summing provable totals (or as a standalone check):

`delegate --target file-agent --instruction 'Under [PASTE LITERAL DOCUMENTS OR RECEIPTS PATH], run ug-filemgr scan-dedupe with scope documents, and if receipt photos exist run scan-dedupe with scope images. Return every byte-identical duplicate group with exact file paths, file sizes, and count of redundant copies. Do not delete, rename, or move any file. Change nothing.'`

- **Canonical collapse rule:** For each byte-identical duplicate group, keep ONE canonical path (preferring `Documents/Receipts/` over `Downloads/`) for `document-agent` extraction and value totalling, and skip the duplicate copies so the provable total is NEVER inflated and local extraction time is saved.
- **Reporting:** If duplicates exist, print one calm line under `Pre-claim file checks`:
  `Duplicate receipt guard: [k] exact duplicate(s) skipped so your total is not double-counted ([copy filename] matches [canonical filename]).`
- If 0 duplicates exist, report `Duplicate receipt guard: 0 byte-identical duplicate receipts found.`

## Step B — True Net Payout Waterfall (Quote-Only Policy Math)

Using the deduplicated **Matched ✓** provable total and the verbatim policy clauses returned by `document-agent qa` (single-item limit, valuables limit, specified items schedule, excess, and any average/underinsurance clause):

1. Start with **Gross Provable Value** (sum of deduplicated Matched ✓ receipts only; add pounds and pence separately to verify to the penny).
2. Subtract **Unspecified Single-Item Limit Exposure** (for each unspecified item above the quoted single-item limit, `price - single-item limit`).
3. Subtract **Unspecified Valuables Cap Exposure** (if total unspecified valuables after single-item caps still exceeds the quoted valuables limit, subtract the excess over that cap).
4. Subtract the quoted **Policy Excess** (if stated in the policy; otherwise note `"excess not stated in policy"`).
5. Note any **Average / Underinsurance Clause** verbatim if quoted (never invent a percentage not in the policy).
6. Present the waterfall clearly:

```text
Adjuster Red-Team · True Net Payout Waterfall
- Gross provable value (deduplicated Matched ✓): £[gross]
- Single-item limit exposure (unspecified items): -£[single_cap_loss] (clause [c1])
- Valuables cap exposure (unspecified valuables): -£[val_cap_loss] (clause [c2])
- Quoted policy excess: -£[excess] (clause [c3])
= Estimated net payout ceiling tonight: £[net] (£[gap] silent gap)
```

## Step C — Item Evidence Grading, £-per-Minute Fix Ranking & Top 5 Adjuster Questions

1. **Evidence Grade per item:**
   - **Green (Adjuster-Ready):** Matched ✓ receipt + at-home photo within 12 months + clean file hygiene + within policy limits (or named in schedule).
   - **Amber (Likely Query):** Missing serial number, photo older than 12 months, statement-only `Check ?` value proof, or `mtime` newer than receipt date.
   - **Red (Likely Reduced or Rejected):** Unspecified item over single-item limit, duplicate receipt overlap, no value proof (`No value proof ✕`), or tampered file failing SHA-256 baseline.
2. **£-per-Minute Fix Ranking:** Rank the top 3 weekend fixes strictly by **pounds of net payout recovered per minute of effort** (for example: specifying over-limit items by email first, then photographing missing serial labels, then replacing statement-only proofs).
3. **Top 5 Tough Adjuster Questions:** List 5 concrete questions a real claims handler would ask about this specific vault, grounded ONLY in real returned gaps (never invented).

## Opt-In Save (`04-adjuster-red-team.md`)

Only if the user explicitly replies `"yes, save"` (after announcing `1 file = 1 save prompt`), save the report using `knowledge-agent save-text`:

`delegate --target knowledge-agent --instruction 'Save this exact verbatim adjuster red-team report using save-text with path [PASTE LITERAL TARGET FOLDER] and filename-hint 04-adjuster-red-team. Content: [PASTE COMPLETE MARKDOWN WITH ZERO APOSTROPHES]. Return verified, outputFile, and contentBytes.'`

Then run `file-agent` with `ug-filesystem sha256sum` on the returned `outputFile` and add once: `"Keep a copy off the NAS (USB or cloud) so it stays safe if the NAS is stolen or damaged."`
