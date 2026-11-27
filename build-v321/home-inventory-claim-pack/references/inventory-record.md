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

Words the user adds are searched as given. A brand or product name (for example from a receipt) is mapped to its generic object word and both are searched. Each object word has other words to try when it finds nothing ([default-path.md](default-path.md), Search words). Room Recall also uses soundbar, speaker, stand mixer, microwave, printer and lamp.

## Fields of one inventory entry

| Field | Source | Rule when missing |
| --- | --- | --- |
| Item | photo-agent description of the primary photo | Required; drop a group with no identifiable object |
| Category | the preset category whose object word found the photo | Required; used to group the item picker (the inventory has no room field) |
| Photo | primary photo ID and path, plus the other photos of the group. Groups that the Step 2 descriptions show to be the same object (same type, brand or model, and colour) on different dates are one item: the group with a serial label, else the most photos, is the evidence group; the rest are sightings that only date it in the timeline. If two objects of that type could exist, show "May be two items" instead | Required |
| Brand and model | visible logo or printed text, then the receipt line | "not visible"; item type only |
| Serial | text next to S/N, Serial, IMEI or Model on any photo of the group, or printed on the receipt | Blank; shown "read from photo, please check" until the user confirms |
| Last photo date (camera) | newest EXIF capture date among the item's photos, YYYY-MM-DD ([possession-timeline.md](possession-timeline.md)) | Blank when no EXIF date; never the file date unless labelled as such |
| Place | "at home", "elsewhere" or "place not recorded" for that photo, plus "last at home [date]" when it differs | "place not recorded"; never a position |
| Seen at home (last 12 months) | "k of 12" from the month strip | "0 of 12" |
| Ownership proof | photos of the item, serial-label photo, box or manual photo, receipt | "none found on NAS" |
| Value proof | receipt or invoice, order confirmation, user-confirmed statement line, valuation | "value needed" |
| Purchase date | receipt, order or statement line, YYYY-MM-DD | Blank |
| Purchase price (from receipt) | amount and currency exactly as printed | Blank; never estimated |
| Replacement cost (you add) | the user, only if they give it | Blank |
| Merchant | receipt, order or statement payee | Blank |
| Receipt | path of the value-proof file | Blank |
| Proof status | rules below | Always set |
| Policy flag | [policy-check.md](policy-check.md) | Blank unless a quoted limit applies |

## Saved inventory layout

File name home-inventory-YYYY-MM-DD in [home folder]/HomeInventory, or in [home folder]/Still Home/[label]/ for a labelled home ([homes.md](homes.md)). Title line: "# Home Inventory YYYY-MM-DD", followed by " · [label]" for a labelled home.

Under the title, one line: `home: [label]` or `home: (no label)`.

**Saved in two parts** (v3.2.0, when no content-ref is available and the text is over 8,000 characters; SKILL.md, Step 8): the main file home-inventory-YYYY-MM-DD holds the title, Items, Summary, the sections after it and Capabilities; home-inventory-YYYY-MM-DD-part2 holds the Integrity baseline and Seen at home, under the title line "# Home Inventory YYYY-MM-DD, part 2". Read together they are one inventory; Step 0 reads both, and each gets its own fingerprint.

**Table 1, Items**, with exactly this header:

`Item | Category | Photo | Brand and model | Serial | Last photo date (camera) | Place | Seen at home (last 12 months) | Ownership proof | Value proof | Purchase date | Purchase price (from receipt) | Replacement cost (you add) | Merchant | Receipt | Proof status | Policy flag`

**Table 2, Integrity baseline** (the proof baseline), one row per confirmed evidence file:

`Evidence | Item | Path | Size | Modified | SHA-256 | Fingerprinted on`

**Seen at home** below the tables: one line per item, the facts in words first and then the month strip ([possession-timeline.md](possession-timeline.md)), and any "two items of one type" caveat.

**Summary**: items and totals per currency; Proof Score, with "this is how much proof you have, not a payout estimate"; the Tonight Check ([tonight-check.md](tonight-check.md)): its first line, the limit lines when a policy was checked, and the three things to do; "Next Proof Check from [date]"; re-photograph list; policy lines; on a refresh, the "Since last inventory" line; new purchases to photograph; items not seen this run; count of non-item receipts ignored; "home place confirmed [date] from [photo path]" (never the position); the Receipts to file album ID if one was made; the off-NAS reminder "Keep a copy off the NAS (USB or cloud) so it survives a fire."

**Capabilities** (last section): what the probe found about this NAS ([probe.md](probe.md)), so later runs skip the probe and use the same fallbacks:

```
## Capabilities (checked YYYY-MM-DD)
photo_search_values: plain | object | keyword-only | not known
object_labels: as given | [label form search-hint returned, such as capitalised or another language] | not known
gps_fields: [latitude name], [longitude name] | none
scene_search: photos | categories | empty
save_prompts: not yet seen | one per call | one per batch | [n] per call (seen YYYY-MM-DD)
receipts_text_search: works | empty
receipts_album: not offered | declined | made | rejected
model: on-device (user said) | not stated
receipts_folder: home folder | [shared folder name the user gave] | none (user said no receipts)
```

Only field names and the words above are written: never positions, photo paths or file contents (`receipts_folder` holds only a folder name the user gave, v3.2.1; a repeat run searches it in Step 3 without asking again). On a refresh the section is carried forward and updated where a run learned more (for example `save_prompts` after the first save). A run whose recorded fallback fails re-runs that one check and records the new result.

Rules:

- Dates are YYYY-MM-DD whatever format the source uses (a UK receipt printed 09/03/2024 is 2024-03-09).
- One row per object. Several photos of one object, including serial close-ups, are one row.
- SHA-256 values are written in full (64 characters) and only from a completed file-agent result.
- Proof status is one of: Matched ✓, Check ?, No value proof ✕, not seen this run. "No value proof ✕" never hides ownership proof: the Ownership proof column still lists the photos.
- Place cells never hold a position, street or coordinates.
- The Policy flag cell is blank when no limit applies. Never write "within limit" or similar.

## One-page printable summary (optional)

Offered after the save for users who cannot email the file; saved with the Step 8 knowledge-agent delegation, filename-hint home-inventory-summary-[YYYY-MM-DD] (one approval, announced). It holds: title "Home inventory summary [date]"; the inventory file's path; its fingerprint in full, split into four groups of 16 characters for checking by eye; items and totals per currency; the Proof Score with "this is how much proof you have, not a payout estimate"; one line per item (item, purchase price, receipt file name, last photo date); policy lines if a policy was checked. Nothing else: no serials beyond those confirmed, no statements, no positions. The user prints it and keeps it with their policy papers.

## Receipts to file album (optional, Step 8)

Offered once after the draft; created only on a yes (one approval, announced). The text searches in Step 3 always run, so nothing depends on this album. The probe's check 5 decides whether it is offered at all ([probe.md](probe.md)). If the NAS rejects TOTAL as the keyword, skip the album, record `receipts_album: rejected`, say so in one line and drop it from the approval count ([capability-map.md](capability-map.md)). On a refresh, Step 3 reads the saved album with album-detail.

`delegate --target photo-agent --instruction 'Run albums with keyword Receipts to file and album-type condition. If no album has exactly that name, call create-album-condition with album-name Receipts to file and ocr-contains TOTAL, and return its real album_uuid and status. If one exists, change nothing and return its album_uuid.'`

## Receipts that are not items

Before matching, exclude receipts and lines that are not goods in the chosen categories: groceries, toiletries and pharmacy, care or repair plans, extended warranties, services, delivery and similar. A care plan or warranty never matches the item it covers. Excluded receipts are not named anywhere in the saved inventory; give only their count ("3 non-item receipts ignored"). In Incident mode, emergency costs dated on or after the incident start are kept for the extra-costs section (see [incident-paths.md](incident-paths.md)).

## Matching an item to its value proof

Rule 0 (strongest): a serial or IMEI printed on a receipt or invoice equals the user-confirmed serial read from the item's photo. Result: Matched ✓.

Otherwise a receipt line is **Matched ✓** when all hold:

1. The line names the same brand or the same model as the item description, or the same distinctive model words.
2. The item type agrees (a laptop line is never matched to a phone photo).
3. The purchase date is on or before the newest photo date, when both are known.
4. For a receipt read from an image, both its date and its total are legible.

It is **Check ?** (possible match) when only the item type and part of the brand or model agree, when two lines fit equally well, when an image receipt has an illegible date or total, or when the proof is a bank or card statement line. Possible matches are always shown for a yes or no and never accepted silently. A confirmed statement line becomes value proof labelled "statement line (confirmed)".

Otherwise the item has no value proof. Its status is **No value proof ✕**; the Ownership proof column still lists its photos ("Ownership: photos (3) · Value: needed"), and the draft lists the alternative value proofs in [policy-check.md](policy-check.md).

One receipt line supports one item unless its quantity is greater than one. A duplicate purchase flagged by reconcile counts once.

### Statement lines (Step 4, items still without a receipt)

Run only when statements were found, with every square-bracket description replaced by real values. A statement line stays **Check ?** until the user confirms it.

The statement delegation is in [default-path.md](default-path.md), Delegations.

## Serials and IMEI

Serials are read from photos and shown for the user to check. An IMEI is accepted only with 15 digits and a valid Luhn check. Unconfirmed serials never go into the claim letter or the police serial list.

## Proof Score and Tonight Check

- **Proof Score** = items with both proofs (ownership and confirmed value) ÷ all items, as a whole percentage. Check ? items do not count until confirmed. Say "items with both proofs", never "items proven".
- **Provable value** = sum of confirmed purchase prices, per currency. Items without a price are counted, not valued.
- **Tonight Check**: "If your home burned tonight, you could prove [provable value] for [a] of [n] items." When a policy was checked, add the over-limit line and, when it applies, the valuables-total line, from [policy-check.md](policy-check.md). Rules: [tonight-check.md](tonight-check.md); wording: [conversation.md](conversation.md).
- **Top three actions**, cheapest first: (1) confirm a pending Check ? (one reply); (2) take a photo: re-photograph an item not photographed at home for 12 months, or photograph the serial label of electronics or a bike with none; (3) save a document: a receipt, order email as PDF, statement or another alternative value proof. Within each kind, the highest-priced item first, then unpriced items. Each action says how it changes the score ("Proof Score [p0]% → [p1]%"). The three actions are shown as "3 things to do this weekend".

## Last seen

The Possession Timeline ([possession-timeline.md](possession-timeline.md)) is the evidence that an item was still at home. Items whose last photo **at home** is more than 12 months old are listed under "Re-photograph" with that date, even if a newer photo was taken elsewhere. Items with no EXIF date are listed as "date unknown".

## Refresh runs

Step 0 loads the newest previous inventory, its baseline and its capabilities. A refresh asked as "What changed since my last check?" is a **Proof Check**: chat shows only the deltas ([tonight-check.md](tonight-check.md)); the saved file still gets everything below. On a later run:

- Items in the previous inventory but not found now are marked not seen this run, never deleted.
- New purchases to photograph lists unmatched in-category receipt lines with no item photo.
- Evidence files from the previous baseline are fingerprinted again; changed files are flagged "changed since [previous date]".
- If an inventory with today's date exists, the new file name gets -2.
- The draft shows "Not seen this run" ("6 gone" removes an item only on the user's word) and "Bought since last time, no photo yet".
- A **Since last inventory** line goes in the draft summary and the saved file: "Since [previous date]: [x] new items, [y] not seen, [z] bought since last time, Proof Score [p0]% → [p1]%, provable value [v0] → [v1]. [n] proof files re-checked: [u] unchanged since [previous date], [c] changed."
- The Home Inventory album is never changed; the user may create "Home Inventory [YYYY]" or no album.
- The Receipts to file smart album, if one exists, is read with album-detail in Step 3; the text searches run as well.
