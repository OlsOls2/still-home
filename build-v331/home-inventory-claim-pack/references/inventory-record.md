# Inventory record, matching and Proof Score

## Saved inventory layout

File name `home-inventory-YYYY-MM-DD` in `[home folder]/HomeInventory` (or `[home folder]/Still Home/[label]/` for a labelled home). Title: `# Home Inventory YYYY-MM-DD` (plus ` · [label]` if labelled). Line 2: `home: [label]` or `home: (no label)`.

**Split over 8,000 chars (when no `content-ref`):** Main file `home-inventory-YYYY-MM-DD` holds Title, Items, Summary, Policy, Re-photograph, New purchases, Not seen, Capabilities. Part 2 `home-inventory-YYYY-MM-DD-part2` (`# Home Inventory YYYY-MM-DD, part 2`) holds Integrity baseline and Seen at home.

**Table 1 — `## Items` (exact header):**
`Item | Category | Photo | Brand and model | Serial | Last photo date (camera) | Place | Seen at home (last 12 months) | Ownership proof | Value proof | Purchase date | Purchase price (from receipt) | Replacement cost (you add) | Merchant | Receipt | Proof status | Policy flag`

**Table 2 — `## Integrity baseline` (one row per confirmed evidence file):**
`Evidence | Item | Path | Size | Modified | SHA-256 | Fingerprinted on`

**`## Seen at home`:** One line per item (`[Item]: seen at home in [k] of the last 12 months · [not seen in Month YYYY · ]last at home YYYY-MM-DD · months: ■ ■ ...`).

**`## Summary`:** Item count & receipted total per currency; `Proof Score: [p]% ([a] of [n] items have both proofs: ownership and value). This is how much proof you have, not a payout estimate.`; Burglary drill (`If your home were emptied tonight, you could prove [value] for [a] of [n] items...`); Top three actions; `Next Proof Check from [date]`; `## Re-photograph` (items >12 months old); `## Policy (quoted from your policy, not advice)` (clauses 4.1–4.9, 6.1, 8.1, 8.3, 8.4, bicycle limit `not stated` if absent, renewal date); `## New purchases to photograph`; `## Not seen this run`; ignored non-item receipt count (`3 non-item receipts ignored`); `Home place confirmed YYYY-MM-DD from [photo path]`; off-NAS reminder (`Keep a copy off the NAS (USB or cloud) so it survives a fire.`).

**`## Capabilities (checked YYYY-MM-DD)` (last section):**
```
photo_search_values: plain | object | keyword-only | not known
object_labels: as given | not known
gps_fields: lat/lon present | none
exif_gear_fields: Make, Model, LensModel | none
pdf_metadata_fields: CreationDate, ModDate, Producer | none
scene_search: photos | categories | empty
save_prompts: not yet seen | one per call | one per batch | [n] per call
receipts_text_search: works | empty
receipts_album: not offered | declined | made | rejected
model: on-device (user said) | not stated
receipts_folder: home folder | [shared folder name] | none
```

## Field & formatting rules

- Dates: `YYYY-MM-DD` everywhere in saved files (never file mtime unless labelled). One row per object.
- Brand/model: only visible text/logo or receipt line; else `"not visible"`. Replacement cost: blank unless user gave it (never estimated).
- Place: only `"at home"`, `"at home (session-anchored)"`, `"elsewhere"`, or `"place not recorded"` — never coordinates.
- Confirmed unphotographed EXIF capture devices (EXIF Ghost-Gear, only after explicit user confirmation in Draft review): save as a first-class row with `Photo: 0 photos (EXIF Shot-at-Home)`, `Ownership proof: 2-3 newest home-cell EXIF photos shot by device` (fingerprinted in `## Integrity baseline`), and `Seen at home (last 12 months): Shot at home [m] of 12`. Never include unconfirmed Ghost-Gear in `## Items` or `Proof Score`.
- SHA-256: full 64 hex chars strictly from `file-agent` `sha256sum` in this run.
- Proof status: **Matched ✓**, **Check ?**, **No value proof ✕**, or `not seen this run` (never `"No proof"`). `No value proof ✕` still lists photos in Ownership proof.
- Policy flag: blank when no limit applies (never write `"within limit"`).

## Non-item exclusions & matching

- **Exclude** groceries, toiletries/pharmacy, care/repair plans, extended warranties, services, and delivery (except post-loss emergency costs on the Damage path). Never list excluded receipts; show only their count. Duplicate receipts for one purchase count once.
- **Matched ✓:** Serial/IMEI matches confirmed photo serial, OR brand/model + item type match + purchase date <= newest photo + legible date & total.
- **Check ?:** Statement line (never auto-accepted; price stays blank until user replies `"1 yes"`), partial match, or unclear receipt image.
- **No value proof ✕:** No matching receipt or statement line.

## Proof Score & optional extras

- `Proof Score = round(100 × Matched ✓ items / total items)` (not a payout estimate; never 100% if items are unchecked).
- **One-page printable summary (opt-in after save):** `filename-hint home-inventory-summary-YYYY-MM-DD` (1 save prompt, announced), listing inventory path, full SHA-256 in four 16-char groups, totals, Proof Score, 1 line/item, and policy lines.
- **Receipts to file album (opt-in, Step 8):** Only if Probe check 5 succeeded and user agrees: `albums keyword="Receipts to file" album-type=condition` → `create-album-condition ocr-contains=TOTAL`.
