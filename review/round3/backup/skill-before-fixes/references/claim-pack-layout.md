# Claim Pack layout

## Folder

`Claim-YYYY-MM-DD` (incident date) inside the approved Claims folder:

| File | Contents |
| --- | --- |
| `01-claim-letter` | Cover summary, then the letter with item blocks. The entry point. |
| `02-evidence-index` | Part A reader index and Part B integrity record |
| `03-incident-timeline` (theft) or `03-damage-record` (damage) | Camera events, or damage photos, before gallery and extra costs |
| `04-police-serial-list` | Theft only: confirmed serials and IMEI numbers |
| `evidence/` | Copies of the evidence files, original names unchanged |

The folder is created with one mkdir with parents true, so there is one folder prompt. Files are copied with cpmv type copy and overwrite false, one file per call, so each copy is its own prompt; existing files are never overwritten. Saved files are Markdown text from save-text. If document-agent writing also saved a letter file, its real path and format are listed as returned.

## Slim and full pack

- **Slim**: per item, the primary photo and one value-proof file (receipt, order or statement), plus confirmed serial-label photos for items on the police list, plus damage photos or camera snapshots.
- **Full**: every confirmed photo and document for each item.
- Prompts = 1 folder + number of copies + number of saved files (3 or 4). The exact number is stated before starting.

## Cover summary (top of 01-claim-letter)

```text
CLAIM SUMMARY: prepared YYYY-MM-DD from the policyholder's own records
Incident:       [Burglary / Flood / Fire / Accidental damage] · [start] to [end] [timezone]
Crime ref:      [given, or ________]        Policy no: ________
Items:          [n] items · [total per currency] (purchase prices from receipts)
Proof:          [a] ownership and value · [b] ownership only · [c] none found
Evidence:       [n] files, each fingerprinted · [u] unchanged since inventory of [date]
Camera:         [n] events, [s] snapshots included / footage preserved, available on request
Extra costs:    [damage only: total per currency]
```

Omit the Camera line for the damage path unless cameras were used.

## Item blocks (in the letter, highest price first)

```text
1. 14-inch laptop, [brand and model if confirmed]
   Serial:                     [user-confirmed only, else not available]
   Bought:                     [YYYY-MM-DD] from [merchant]
   Purchase price (receipt):   [amount and currency]
   Replacement cost:           [you add]
   Age:                        [years and months from purchase date to incident date]
   Last photographed at home:  [YYYY-MM-DD]
   Ownership proof:            E02 photo · E03 serial label
   Value proof:                E01 receipt
   Specified item:             [yes, named in schedule / no / not checked]
```

Each block pastes straight into an online claim form. Age is arithmetic on real dates only.

## 02-evidence-index

**Part A, for the reader**: `Exhibit | Item | What it shows | File`
Example: `E01 | 14-inch laptop | Purchase receipt with date and price | evidence/r01-receipt.pdf`

**Part B, integrity record**: `Exhibit | Copied path | Original path | Size | Original modified | EXIF capture date | SHA-256 | Copy matches original | Baseline`

- SHA-256 is written in full. Copy matches original is ✓ or ✕ FAILED.
- Baseline is "unchanged since YYYY-MM-DD", "changed since inventory" or "found during this claim".
- EXIF capture date is for photos, from the inventory or meta; blank otherwise.
- Footer: "Created YYYY-MM-DD. Anyone can re-check any file with a standard SHA-256 tool. The fingerprint of this index is kept separately by the policyholder."

The index's own SHA-256 is computed after saving and given to the user in chat; it cannot appear inside the file.

## 03-incident-timeline

One row per chosen event, oldest first: time with timezone, camera, event type, summary with names removed, evidence (snapshot file exhibit number, or reference and expiry). Footer: "No person or vehicle has been identified."

## 03-damage-record

Damage record fields from [incident-paths.md](incident-paths.md); damage photos by exhibit with capture date; before gallery by exhibit with capture date; extra costs table: `Exhibit | Date | Merchant | What | Amount`.

## 04-police-serial-list

`Item | Brand and model | Serial or IMEI | Colour or marks | Photo exhibit`. Only user-confirmed serials.

## Letter rules

- Order: summary box; blank name, address and policy number lines; incident details; circumstances block (theft) or damage record (damage); item blocks; extra costs; enclosed evidence by exhibit; a sentence that a verifiable integrity record of every file is enclosed; closing and signature space.
- No estimates, no replacement values, no opinions about cause or liability, no personal identifiers beyond what the user supplied.
- Language: the user's conversation language. Terms: UK-first ("claim letter", "excess", "specified items"), currency as printed.
