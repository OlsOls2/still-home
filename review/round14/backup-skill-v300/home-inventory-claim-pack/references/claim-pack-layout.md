# Claim Pack layout

## Quick pack (default, pending NAS validation)

`Claim-YYYY-MM-DD` (the date the incident started) inside the approved Claims folder (default `HomeInventory/Claims`, or `Still Home/[label]/Claims` for a labelled home; [homes.md](homes.md)) holds three documents. No evidence file is copied: every exhibit points at its **original NAS path**, and its fingerprint is re-checked on the original in Step 11.

| File | Contents |
| --- | --- |
| `01-claim-letter` | Cover summary, schedule of loss, then the letter with item blocks. Exhibits name their original NAS paths. The entry point. |
| `02-evidence-index` | Part A per exhibit: item, what it shows, original path, SHA-256, unchanged-since-inventory status, seen-at-home months. Part B: size, original modified, EXIF capture date |
| `03-incident-record` (theft) or `03-damage-record` (damage) | Theft: "Camera events: not reviewed in this pack" (or "No cameras are set up."), then the police serial list; chosen camera events go in `04-camera-events` after the pack. Damage: damage record, damage photos, before gallery, fitted items and extra costs |

**Save prompts** (called "approvals" in the capability catalog; "save prompts" in everything the user reads): 1 folder (mkdir with parents true) + 3 documents (save-text, one call each) = **4**, or **5** if the document-agent letter draft asks once. Expected counts: burglary 4 (5); burglary with no inventory 4; flood 4. Saved files are Markdown from save-text. If writing also saved a letter file, its real path and format are listed as returned.

Announcement: the Step 15 template in [conversation.md](conversation.md), in user words: 4 save prompts (1 folder + 3 documents); the 7 files stay where they are, each listed with a file fingerprint (SHA-256) that shows the file hasn't changed; copies of the 7 files are 7 more save prompts (11 in all). On the burglary fast lane this is the message before reply 4 ([incident-paths.md](incident-paths.md)). If the probe recorded a different `save_prompts` pattern ([probe.md](probe.md)), the announced counts follow it.

## Copies (opt-in)

- **Chosen before building**: the one mkdir creates `Claim-YYYY-MM-DD/evidence` (still 1 approval); each file is copied with cpmv type copy and overwrite false, one file per call (+1 approval each); existing files are never overwritten. Total = 4 + N (+1 for the letter draft). Expected: burglary 11 (12), no inventory 11, flood 13.
- **Name clash** (copies only): when two evidence files share a name (two `IMG_0412.jpg` from different phones, two `receipt.pdf`), the later one goes in `evidence/[exhibit number]/`, made with mkdir: +1 approval per clash, counted in the announcement. Without copies a shared name costs nothing, because each exhibit already has its own full path.
- **Asked for after saving**: 1 folder (`evidence`) + N copies + `05-copy-record` (copied path, original path, copy SHA-256, copy matches original). 02-evidence-index is not rewritten.
- Copies keep their original names; the index maps exhibits to files. A copy whose SHA-256 differs from the original is a failed row, and the pack is not presented as complete.

## Which files are exhibits

- **Slim (default)**: per item, the primary photo and one value-proof file, plus confirmed serial-label photos for items on the police list, plus damage photos or saved camera snapshots, plus emergency-cost receipts.
- **All files** (on "all files"): every confirmed photo and document for each item. Without copies this changes no approval count; with copies it adds one approval per extra file.
- Photos marked as showing a person are left out unless the user adds them.
- A whole bank statement is included only after the user answers the statement decision.
- The exact count is stated once, before starting, as a sum, and each prompt is introduced as "Save prompt [i] of [k] · [what]" ([conversation.md](conversation.md)).

## Cover summary (top of 01-claim-letter)

Theft:

```text
CLAIM SUMMARY: prepared YYYY-MM-DD from the policyholder's own records
Incident:       Burglary · [start] to [end] [zone]
Crime ref:      [given, or you add]        Policy no: [you add]
Items:          [n] items · [total per currency] (purchase prices from receipts)
Proof:          [a] ownership and value · [b] ownership only · [c] none found
Evidence:       [n] files at their NAS paths, each fingerprinted · [u] unchanged since inventory of [date][ · all copies match their originals]
Inventory:      saved [date], fingerprint [full 64]; [policyholder confirmed it matches their email of that date / not checked]
Camera:         [cameras not reviewed in this pack / no cameras are set up]
```

Damage:

```text
CLAIM SUMMARY: prepared YYYY-MM-DD from the policyholder's own records
Incident:       [Flood / Fire / Escape of water / Accidental damage] · started [date time zone] · ongoing when this pack was prepared
Policy no:      [you add]
Items:          [n] items · [total per currency] (purchase prices from receipts)
Proof:          [a] ownership and value · [b] ownership only · [c] none found
Evidence:       [n] files at their NAS paths, each fingerprinted · [u] unchanged since inventory of [date][ · all copies match their originals]
Inventory:      saved [date], fingerprint [full 64]; [policyholder confirmed it matches their email of that date / not checked]
Extra costs:    [total per currency]
```

Rules:
- The bracketed copies clause appears only when copies were made.
- No Crime ref line on a damage claim. Never "to now": a damage incident is "ongoing when this pack was prepared".
- No Camera line when no cameras are set up, or on the damage path unless cameras were used.
- With no saved inventory: Evidence reads "all found during this claim (no inventory saved before the loss)" and Inventory reads "none saved before this claim".
- The Inventory line says "matches" only if the user answered yes to the fingerprint check (on the burglary fast lane, "yes, save, it matches" in reply 4); otherwise "not checked".
- Camera line (theft): cameras are offered after the pack, so the letter is written before any camera review: "cameras not reviewed in this pack" when cameras are set up (it may add "see 04-camera-events if saved later"), "no cameras are set up" when none are. A later 04-camera-events does not rewrite 01 or 03.
- "Each fingerprinted" means a file fingerprint (SHA-256) shows whether the file has changed since the inventory date. The pack never says a fingerprint proves ownership, value or date by itself.
- Dates: the baseline date is always before the incident start, and the prepared date is on or after it. If they are not, stop and report the contradiction instead of writing the pack.

## Schedule of loss (directly under the cover summary)

`No. | Item | Make and model | Qty | Bought | From | Purchase price (receipt) | Replacement cost (you add) | Age | Last photo date (camera) | Exhibits`

One row per item, highest price first, in the same order as the item blocks. Unknown cells read "not available"; replacement cost reads "[you add]". It is the one table a claims handler can key from.

## Item blocks (in the letter, highest price first)

```text
1. 14-inch laptop, [brand and model if confirmed]
   Serial:                     [user-confirmed only, else not available]
   Bought:                     [YYYY-MM-DD] from [merchant]
   Purchase price (receipt):   [amount and currency]
   Replacement cost:           [you add]
   Age:                        [2 years 7 months]
   Last photo date (camera):   [YYYY-MM-DD] · [at home / elsewhere / place not recorded]
   Seen at home:               [k] of the 12 months before the loss[ · not seen in [month YYYY]] · last at home [YYYY-MM-DD]
   Ownership proof:            E01 photo (Photos/Home/IMG_0019.jpg) · E02 serial label (Photos/Home/IMG_0011.jpg)
   Value proof:                E03 receipt (Documents/Receipts/r01-northgate-2024-03-09.pdf)
   Specified item:             [yes, named in schedule / no / not checked]
```

- Each block pastes straight into an online claim form.
- Every exhibit names its original NAS path (relative to the home folder) in brackets; the copied path is used only when the user chose copies.
- Age is arithmetic on real dates from purchase to incident start: "1 year", "2 years", "11 months", "1 year 10 months". Never "1 years" or "0 years".
- "Last photo date (camera)" is the newest photo before the incident start, with its place label. The letter never says "at home" unless the label is "at home".
- "Seen at home" is the Possession Timeline for the 12 months ending with the incident month, counting only photos taken before the incident start ([possession-timeline.md](possession-timeline.md)). Missing months are named when 1 to 3 are missing. "0 of the 12 months" is written as it is, never left out; the weak-proof advice stays in chat, not in the letter.

## Letter rules

- Order: summary box; schedule of loss; name, address and policy number marked "[you add]"; a short opening; circumstances block (theft) or damage record (damage); item blocks; extra costs; evidence by exhibit with its NAS path; a sentence that the evidence index records a file fingerprint (SHA-256) for every file, which shows whether the file has changed since the inventory date; signature space "[you add]".
- Written in the first person as the policyholder. The user's own words are used as theirs: "Cause: burst pipe under the kitchen sink", never "as described by you".
- A field the user did not answer is written as `not given`, never as a bracketed placeholder. The only bracket in a finished letter is "[you add]", for things the user fills in before sending.
- No estimates, no replacement values, no opinions about cause or liability, no "proven", no personal identifiers beyond what the user supplied.
- Language: the user's conversation language. Terms: UK by default ("claim letter", "excess", "specified items", "crime reference"); US terms for US users ("deductible", "scheduled items", "police report number"), from the wording sets in [conversation.md](conversation.md); currency as printed.

## 02-evidence-index

**Part A, per exhibit**: `Exhibit | Item | What it shows | Original path | SHA-256 | Since inventory | Seen at home`

- Example: `E03 | 14-inch laptop | Purchase receipt with date and price | Documents/Receipts/r01-northgate-2024-03-09.pdf | [64 characters] | unchanged since 2026-10-23 | 11 of 12 months`.
- Photos read "Photo of the item, dated [camera date]", never "at home" unless the place label says so.
- SHA-256 is written in full and re-checked on the original today (Step 11).
- Since inventory is "unchanged since YYYY-MM-DD", "changed since inventory" or "found during this claim".
- Seen at home is the item's months seen at home in the 12 months before the loss ("0 of 12 months" written as it is).

**Part B, file details**: `Exhibit | Size | Original modified | EXIF capture date`, plus `Copied path | Copy matches original` (✓ or ✕ FAILED) only when copies were made before saving.

- EXIF capture date is for photos, from the inventory or meta, followed by "(camera clock, no zone)" unless the EXIF data gives a zone; blank otherwise.
- Footer: "Created YYYY-MM-DD. The files stay at the paths listed. Anyone can re-check any file with a standard SHA-256 tool. The fingerprint of this index is kept separately by the policyholder."

The index's own SHA-256 is computed after saving; it cannot appear inside the file. In chat the user is told to email themselves 02-evidence-index instead of copying a code.

## 03-incident-record (theft)

1. **Camera events**: one row per chosen event, oldest first: date and time with zone, camera, event type, summary with names removed, evidence (snapshot exhibit number, or reference and expiry). Footer: "No person or vehicle has been identified." With no cameras set up: "No cameras are set up."
2. **Police serial list**: `Item | Brand and model | Serial or IMEI | Colour or marks | Photo exhibit`. Only user-confirmed serials; "none confirmed" when there are none.

## 03-incident-record on the fast lane

Camera events are offered after the pack, so part 1 of 03-incident-record reads "Camera events: not reviewed in this pack" (or "No cameras are set up." when the save-time `cameras` read found none). Part 2, the police serial list, is unchanged.

## Files added after the pack

The saved files are never edited. Extras accepted after the pack are new files in the same Claim folder, each one save prompt, announced first:

| File | When | Contents |
| --- | --- | --- |
| `04-camera-events` | theft, cameras offered after the pack and chosen | the camera events table and footer as described under 03-incident-record (theft); snapshots as exhibits continuing the numbering, with their fingerprints |
| `05-copy-record` | copies asked for after saving | copied path, original path, copy SHA-256, copy matches original |
| `06-additional-items` | items ticked in Room Recall after the pack | schedule-of-loss rows and item blocks for the added items, their exhibits continuing the numbering with original paths, fingerprints and seen-at-home months, and one line: "Adds to the claim letter of [date]." |
| `01-claim-letter-2` | the user changes the letter after the pack | the full revised letter; the first one stays as it was |

## 03-damage-record

- The damage record fields from [incident-paths.md](incident-paths.md), in the user's words, "not given" where unanswered.
- Damage photos by exhibit, each with its camera date and time ("taken 2026-10-26 10:12:40 (camera clock)").
- Before gallery by exhibit, each with its camera date and place label.
- Room Recall items the user ticked, with the photos they were seen in (people excluded).
- Fitted items (units, flooring, worktops) listed separately when named, with no statement about which policy covers them.
- Extra costs: `Exhibit | Date | Merchant | What | Amount`.
