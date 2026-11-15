# Claim Pack layout

## Folder

`Claim-YYYY-MM-DD` (the date the incident started) inside the approved Claims folder:

| File | Contents |
| --- | --- |
| `01-claim-letter` | Cover summary, schedule of loss, then the letter with item blocks. The entry point. |
| `02-evidence-index` | Part A reader index and Part B integrity record |
| `03-incident-timeline` (theft) or `03-damage-record` (damage) | Camera events, or the damage record, damage photos, before gallery, fitted items and extra costs |
| `04-police-serial-list` | Theft only: confirmed serials and IMEI numbers |
| `evidence/` | Copies of the evidence files, original names unchanged; a file whose name repeats an earlier one sits in `evidence/[exhibit number]/` |

The folder is created with one mkdir with parents true (one prompt). Files are copied with cpmv type copy and overwrite false, one file per call (one prompt each); existing files are never overwritten. **Name clash**: when two evidence files share a name (two `IMG_0412.jpg` from different phones, two `receipt.pdf`), the parent marks the later one before announcing; its folder `evidence/[exhibit number]` is made with mkdir (one extra prompt) and the copy goes in there. The index lists its real path, for example `evidence/E05/receipt.pdf`, and the clash is reported in chat. Saved files are Markdown text from save-text. If document-agent writing also saved a letter file, its real path and format are listed as returned.

## Slim and full pack

- **Slim (default)**: per item, the primary photo and one value-proof file, plus confirmed serial-label photos for items on the police list, plus damage photos or camera snapshots, plus emergency-cost receipts.
- **Full** (on "full"): every confirmed photo and document for each item.
- Photos marked as showing a person are left out of both unless the user adds them.
- A whole bank statement is included only after the user answers the statement decision.
- Prompts = 1 folder + number of copies + number of saved files (3 or 4), +1 per name clash, plus 1 if the letter draft prompts. The exact number is stated once, before starting, as a sum ("1 folder + 7 copies + 4 documents = 12 taps, about a minute"); the full-pack number is the alternative in the same message. Each prompt is then introduced as "Approval [i] of [k] · [what]" (templates in [conversation.md](conversation.md)).

## Cover summary (top of 01-claim-letter)

Theft:

```text
CLAIM SUMMARY: prepared YYYY-MM-DD from the policyholder's own records
Incident:       Burglary · [start] to [end] [zone]
Crime ref:      [given, or you add]        Policy no: [you add]
Items:          [n] items · [total per currency] (purchase prices from receipts)
Proof:          [a] ownership and value · [b] ownership only · [c] none found
Evidence:       [n] files, each fingerprinted · [u] unchanged since inventory of [date] · all copies match their originals
Inventory:      saved [date], fingerprint [full 64]; policyholder confirmed it matches their email of that date
Camera:         [n] events, [s] snapshots included / footage preserved, available on request
```

Damage:

```text
CLAIM SUMMARY: prepared YYYY-MM-DD from the policyholder's own records
Incident:       [Flood / Fire / Escape of water / Accidental damage] · started [date time zone] · ongoing when this pack was prepared
Policy no:      [you add]
Items:          [n] items · [total per currency] (purchase prices from receipts)
Proof:          [a] ownership and value · [b] ownership only · [c] none found
Evidence:       [n] files, each fingerprinted · [u] unchanged since inventory of [date] · all copies match their originals
Inventory:      saved [date], fingerprint [full 64]; [policyholder confirmed it matches their email of that date / not checked]
Extra costs:    [total per currency]
```

Rules:
- No Crime ref line on a damage claim. Never "to now": a damage incident is "ongoing when this pack was prepared".
- No Camera line when no cameras are set up, or on the damage path unless cameras were used.
- With no saved inventory: Evidence reads "all found during this claim (no inventory saved before the loss)" and Inventory reads "none saved before this claim".
- The Inventory line says "matches" only if the user answered yes to the fingerprint check; otherwise "not checked".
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
   Ownership proof:            E01 photo (evidence/IMG_0019.jpg) · E02 serial label (evidence/IMG_0011.jpg)
   Value proof:                E03 receipt (evidence/r01-northgate-2024-03-09.pdf)
   Specified item:             [yes, named in schedule / no / not checked]
```

- Each block pastes straight into an online claim form.
- Every exhibit names its file in brackets.
- Age is arithmetic on real dates from purchase to incident start: "1 year", "2 years", "11 months", "1 year 10 months". Never "1 years" or "0 years".
- "Last photo date (camera)" is the newest photo before the incident start, with its place label. The letter never says "at home" unless the label is "at home".
- "Seen at home" is the Possession Timeline for the 12 months ending with the incident month, counting only photos taken before the incident start ([possession-timeline.md](possession-timeline.md)). Missing months are named when 1 to 3 are missing. "0 of the 12 months" is written as it is, never left out; the weak-proof advice stays in chat, not in the letter.

## Letter rules

- Order: summary box; schedule of loss; name, address and policy number marked "[you add]"; a short opening; circumstances block (theft) or damage record (damage); item blocks; extra costs; enclosed evidence by exhibit; a sentence that a verifiable integrity record of every file is enclosed; signature space "[you add]".
- Written in the first person as the policyholder. The user's own words are used as theirs: "Cause: burst pipe under the kitchen sink", never "as described by you".
- A field the user did not answer is written as `not given`, never as a bracketed placeholder. The only bracket in a finished letter is "[you add]", for things the user fills in before sending.
- No estimates, no replacement values, no opinions about cause or liability, no "proven", no personal identifiers beyond what the user supplied.
- Language: the user's conversation language. Terms: UK by default ("claim letter", "excess", "specified items", "crime reference"); US terms for US users ("deductible", "scheduled items", "police report number"), from the wording sets in [conversation.md](conversation.md); currency as printed.

## 02-evidence-index

**Part A, for the reader**: `Exhibit | Item | What it shows | File`
Example: `E03 | 14-inch laptop | Purchase receipt with date and price | evidence/r01-northgate-2024-03-09.pdf`. Photos read "Photo of the item, dated [camera date]", never "at home" unless the place label says so.

**Part B, integrity record**: `Exhibit | Copied path | Original path | Size | Original modified | EXIF capture date | SHA-256 | Copy matches original | Baseline`

- SHA-256 is written in full. Copy matches original is ✓ or ✕ FAILED.
- Baseline is "unchanged since YYYY-MM-DD", "changed since inventory" or "found during this claim".
- EXIF capture date is for photos, from the inventory or meta, followed by "(camera clock, no zone)" unless the EXIF data gives a zone; blank otherwise.
- Footer: "Created YYYY-MM-DD. Anyone can re-check any file with a standard SHA-256 tool. The fingerprint of this index is kept separately by the policyholder."

The index's own SHA-256 is computed after saving; it cannot appear inside the file. In chat the user is told to email themselves 02-evidence-index instead of copying a code.

## 03-incident-timeline

One row per chosen event, oldest first: date and time with zone, camera, event type, summary with names removed, evidence (snapshot exhibit number, or reference and expiry). Footer: "No person or vehicle has been identified."

## 03-damage-record

- The damage record fields from [incident-paths.md](incident-paths.md), in the user's words, "not given" where unanswered.
- Damage photos by exhibit, each with its camera date and time ("taken 2026-10-26 10:12:40 (camera clock)").
- Before gallery by exhibit, each with its camera date and place label.
- Room Recall items the user ticked, with the photos they were seen in (people excluded).
- Fitted items (units, flooring, worktops) listed separately when named, with no statement about which policy covers them.
- Extra costs: `Exhibit | Date | Merchant | What | Amount`.

## 04-police-serial-list

`Item | Brand and model | Serial or IMEI | Colour or marks | Photo exhibit`. Only user-confirmed serials.
