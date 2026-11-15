# Inventory record, matching and Proof Score

## Category words

Photo search works on concrete object words, not category names. Step 1 searches these words for each chosen category:

| Preset / category | Object words |
| --- | --- |
| Electronics | laptop, computer, tablet, phone, television, monitor, headphones, speaker, games console, e-reader |
| Jewellery and watches | watch, ring, necklace, bracelet, earrings |
| Bicycles | bicycle, bike, e-bike |
| Musical instruments | guitar, piano, keyboard, violin, drum |
| Cameras and lenses | camera, lens, drone |
| Large appliances | vacuum cleaner, washing machine, fridge, dishwasher, coffee machine |
| Renter adds | coat, handbag, shoes, sports equipment |
| Everything adds | sofa, table, chair, bed, wardrobe, rug, books |

Words the user adds are searched as given.

## Fields of one inventory entry

| Field | Source | Rule when missing |
| --- | --- | --- |
| Item | photo-agent description of the primary photo | Required; drop a group with no identifiable object |
| Photo | primary photo ID and path, plus the other photos of the group | Required |
| Brand and model | visible logo or printed text, then the receipt line | "not visible"; item type only |
| Serial | text next to S/N, Serial, IMEI or Model on any photo of the group, or printed on the receipt | Blank; shown "read from photo, please check" until the user confirms |
| Last photographed | newest EXIF capture date among the item's photos, YYYY-MM-DD | Blank when no EXIF date; never the file date unless labelled as such |
| Ownership proof | photos of the item at home, serial-label photo, box or manual photo, receipt | "none found on NAS" |
| Value proof | receipt or invoice, order confirmation, user-confirmed statement line, valuation | "value needed" |
| Purchase date | receipt, order or statement line, YYYY-MM-DD | Blank |
| Purchase price (from receipt) | amount and currency exactly as printed | Blank; never estimated |
| Replacement cost (you add) | the user, only if they give it | Blank |
| Merchant | receipt, order or statement payee | Blank |
| Receipt | path of the value-proof file | Blank |
| Proof status | rules below | Always set |
| Policy flag | [policy-check.md](policy-check.md) | Blank unless a quoted limit applies |

## Saved inventory layout

File name home-inventory-YYYY-MM-DD in [home folder]/HomeInventory. Title line: "# Home Inventory YYYY-MM-DD".

**Table 1, Items**, with exactly this header:

`Item | Photo | Brand and model | Serial | Last photographed | Ownership proof | Value proof | Purchase date | Purchase price (from receipt) | Replacement cost (you add) | Merchant | Receipt | Proof status | Policy flag`

**Table 2, Integrity baseline** (the proof baseline), one row per confirmed evidence file:

`Evidence | Item | Path | Size | Modified | SHA-256 | Fingerprinted on`

**Summary** below the tables: items and totals per currency; Proof Score; burglary drill line; top three actions; re-photograph list; policy lines; new purchases to photograph; items not seen this run; count of non-item receipts ignored.

Rules:

- Dates are YYYY-MM-DD whatever format the source uses (a UK receipt printed 09/03/2024 is 2024-03-09).
- One row per object. Several photos of one object, including serial close-ups, are one row.
- SHA-256 values are written in full (64 characters) and only from a completed file-agent result.
- Proof status is one of: ✓ Matched, ? Check, ✕ No proof, not seen this run.
- The Policy flag cell is blank when no limit applies. Never write "within limit" or similar.

## Receipts that are not items

Before matching, exclude receipts and lines that are not goods in the chosen categories: groceries, toiletries and pharmacy, care or repair plans, extended warranties, services, delivery and similar. A care plan or warranty never matches the item it covers. Excluded receipts are not named anywhere in the saved inventory; give only their count ("3 non-item receipts ignored"). In Incident mode, emergency costs dated on or after the incident start are kept for the extra-costs section (see [incident-paths.md](incident-paths.md)).

## Matching an item to its value proof

Rule 0 (strongest): a serial or IMEI printed on a receipt or invoice equals the user-confirmed serial read from the item's photo. Result: ✓ Matched.

Otherwise a receipt line is ✓ **Matched** when all hold:

1. The line names the same brand or the same model as the item description, or the same distinctive model words.
2. The item type agrees (a laptop line is never matched to a phone photo).
3. The purchase date is on or before the newest photo date, when both are known.
4. For a receipt read from an image, both its date and its total are legible.

It is **? Check** (possible match) when only the item type and part of the brand or model agree, when two lines fit equally well, when an image receipt has an illegible date or total, or when the proof is a bank or card statement line. Possible matches are always shown for a yes or no and never accepted silently. A confirmed statement line becomes value proof labelled "statement line (confirmed)".

Otherwise the item has no value proof. Its status is ✕ **No proof** only for value; the Ownership proof column still lists its photos ("Ownership: photos (3) · Value: needed").

One receipt line supports one item unless its quantity is greater than one. A duplicate purchase flagged by reconcile counts once.

## Serials and IMEI

Serials are read from photos and shown for the user to check. An IMEI is accepted only with 15 digits and a valid Luhn check. Unconfirmed serials never go into the claim letter or the police serial list.

## Proof Score and burglary drill

- **Proof Score** = items with both ownership proof and confirmed value proof ÷ all items, as a whole percentage. ? Check items do not count until confirmed.
- **Provable value** = sum of confirmed purchase prices, per currency. Items without a price are counted, not valued.
- **Burglary drill line**: "If your home were emptied tonight, you could prove [provable value] for [a] of [n] items." Add "[b] items have no value proof" and, when a policy was checked, the over-limit line from [policy-check.md](policy-check.md).
- **Top three actions**, cheapest first: (1) confirm a pending ? Check (one reply); (2) take a photo: re-photograph a stale item, or photograph the serial label of electronics or a bike with none; (3) save a document: a receipt, order email as PDF or statement for an item without value proof. Within each kind, the highest-priced item first, then unpriced items. Each action says how it changes the score.

## Last seen

Last photographed is the evidence that an item was still at home. Items whose last photographed date is more than 12 months before today are listed under "Re-photograph" with the date. Items with no EXIF date are listed as "date unknown".

## Refresh runs

Step 0 loads the newest previous inventory and its baseline. On a later run:

- Items in the previous inventory but not found now are marked not seen this run, never deleted.
- New purchases to photograph lists unmatched in-category receipt lines with no item photo.
- Evidence files from the previous baseline are fingerprinted again; changed files are flagged "changed since [previous date]".
- If an inventory with today's date exists, the new file name gets -2.
