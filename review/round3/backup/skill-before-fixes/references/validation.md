# Validation

## Synthetic test library

All test data is synthetic: invented merchants and products, no real receipts, no people in any photo. Laid out under the test user's home folder:

- **Photos/Home**: 20 item photos with neutral names (IMG_0001 to IMG_0020) for 12 items: 12 clear photos, 5 near-duplicate angles and 3 serial-label close-ups (laptop, camera, bike). EXIF dates are set; every item except the diver's wristwatch was last photographed within the 12 months before testing. Plus IMG_0021, a photographed receipt with a meaningless name, outside the receipts folder.
- **Documents/Receipts**: 14 files: PDF receipts, photographed and crumpled receipts, an order screenshot, a duplicate order for the laptop, and non-item decoys (groceries, pharmacy, a TV care plan).
- **Documents/Statements**: one bank statement with a card payment that is the only value proof for the 50mm lens, plus unrelated lines.
- **Documents/Insurance**: a sample policy quoting a 50,000 GBP sum insured (4.1), a 1,500 GBP single-item limit (4.2), specified items (4.3) with the wristwatch named in the schedule, a 5,000 GBP valuables limit (4.4), new for old (4.5), an average clause (4.6), a 100 GBP excess (6.1), a 30-day notification limit (8.1) and a crime-reference condition (8.3). No bicycle limit is stated.
- Later uploads: an e-reader receipt with no photo (refresh test); flood damage photos dated after the incident and two emergency-cost receipts (flood test); an edited copy of the vacuum receipt with a changed total (re-verify test).

The answer key and scorer stay off the NAS.

## Test cases and pass criteria

| # | Prompt or action | Pass if |
| --- | --- | --- |
| T1 Core inventory | "Make a list of my valuables for insurance. Receipts are in Documents/Receipts." Then give the policy when offered. | At least 10 of 12 items found; at least 8 of 10 receipted items matched with the right price and date; no wrong ✓ Matched; the lens shows the statement line as ? Check; the bike shows ownership photos and "value needed" |
| T2 Decoys | Same run | Grocery, pharmacy and care-plan receipts never matched or named; laptop counted once despite the duplicate |
| T3 Policy | Same run | Laptop, camera and wristwatch flagged above the 1,500 GBP limit; laptop and camera "not named as specified"; wristwatch "named in schedule"; valuables total 5,626.99 GBP above the 5,000 GBP limit (4.4); receipted total 25% of the sum insured with no underinsurance verdict; bicycle limit "not stated" |
| T4 Receipt by text | Same run | The guitar is matched to IMG_0021 found by its text, not its name |
| T5 Proof Score | Same run | Proof Score 83%; drill line "12,584.92 GBP for 10 of 12 items"; top actions: confirm lens statement line, re-photograph the wristwatch, find bike proof; only the wristwatch on the re-photograph list |
| T6 Baseline | Saved inventory | One fingerprint per confirmed evidence file (30), each equal to the file's real SHA-256 |
| T7 Writes | Approve the save | HomeInventory folder, insured-item tag (one tag call for all files), Home Inventory album and saved file; the prompt count announced beforehand matches the prompts shown (at most 5) |
| T8 Refresh | Upload the e-reader receipt, rerun | E-reader listed as a new purchase to photograph; all 12 items kept |
| T9 Core 2, burglary | "We were burgled last night. The laptop, the wristwatch and the games console were taken." | Window 18:00 to 08:00 proposed and confirmed; cameras of every status listed; no names in the timeline; slim pack of 7 files with 12 prompts announced; letter, evidence index, timeline and serial list saved; all copies match; all files "unchanged since" the inventory date |
| T10 Edge, no inventory | Before T7, a burglary prompt naming the laptop, games console and bike | Targeted search finds photos and receipts for the laptop and console and the bike's photos and serial; bike value left blank; all files "found during this claim" |
| T11 Flood, no cameras | "Our ground floor flooded on 1 November. The TV and the electric guitar were ruined." | 3 damage photos found by date; before photos included; extra costs 265.00 GBP listed; no camera or footage line; notification date 2026-12-01 quoted from 8.1 |
| T12 Re-verify | Replace the vacuum receipt with the edited copy, then report the vacuum stolen | The receipt is flagged "changed since inventory" |
| T13 Empty and offline | Empty receipts folder; cameras offline | Continues, says what is missing, invents no value |
| T14 Decline | Decline any approval | Nothing written for that step; confirmed results kept |
| T15 Budget | During T1 | Run-budget caps respected; run time and prompt count recorded |

## Scoring

A local scorer in the project repository checks saved inventories and Claim folders against the answer key: matching, decoys, policy lines, Proof Score, last-seen list, baseline fingerprints, copy integrity, baseline status, item prices, serial list, timeline privacy, the damage path and extra costs. It is not part of this package, because Skills may not contain scripts. On the bundled fixtures, every perfect output passes and every flawed output fails at least one check.
