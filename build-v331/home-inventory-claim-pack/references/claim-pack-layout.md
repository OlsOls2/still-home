# Claim Pack layout

## Quick pack (default; ready for the user to check and send once they add their name, address and policy number; pending NAS validation)

`Claim-YYYY-MM-DD` (the date the incident started) inside the approved Claims folder (default `HomeInventory/Claims`, or `Still Home/[label]/Claims` for a labelled home; [homes.md](homes.md)). If Step 0 found a folder of that name (a second pack for the same loss), the new one is `Claim-YYYY-MM-DD-2`, then `-3`; an earlier pack is never written into.

| File | Contents |
| --- | --- |
| `01-claim-letter` | Cover summary, schedule of loss, then the letter with item blocks and the numbered exhibit list. The entry point. |
| `02-evidence-index` | Part A per exhibit: item, what it shows, file in the pack (or original path), SHA-256, unchanged-since-inventory status, seen-at-home months. Part B: size, original path, original modified, EXIF capture date, copy matches original |
| `03-incident-record` (theft) or `03-damage-record` (damage) | Theft: "Camera events: not reviewed in this pack" (or "No cameras are set up."), then the police serial list; chosen camera events go in `04-camera-events` after the pack. Damage: damage record, damage photos, before gallery, fitted items and extra costs |
| `evidence/` | Copies of the exhibits, only with copies and 8 or fewer (below) |

**Evidence** (decided before the announcement, said in it):

- **Burglary (theft path): links only by default** (v3.2.1, as in the Round 1 proposal): no copies, no tag; exhibits name their original paths. 1 folder + 3 documents = 4 save prompts, +1 if the letter draft asks. Copies only when reply 4 says "with copies", then by number of files as below.
- **Damage path, or "with copies"**, by number of exhibit files:
  - **8 or fewer: copies.** One mkdir makes `Claim-YYYY-MM-DD/evidence` (parents true, still 1 prompt); after the Step 11 re-check, each file is copied with cpmv type copy and overwrite false, one call per file (+1 prompt each), and each copy's SHA-256 is compared with its original. The folder can then be downloaded or shared as it is.
  - **More than 8: one claim tag.** No copies; exhibits keep their original paths, and every exhibit gets the tag `claim-YYYY-MM-DD` in one tag-add-file call (+1 tag-add if the tag is new): up to 2 prompts, so the files can be selected together in File Manager.
- **"links only"** (the damage path's opt-out; the burglary default): no copies, no tag; exhibits name their original paths.

**Save prompts** ("approvals" in the catalog; "save prompts" in everything the user reads): 1 folder + 3 documents, + N copies and +1 per name clash with copies, +1 if the document-agent letter draft asks. Expected on the synthetic library: burglary with an inventory 4 (5 with the letter draft), 11 with copies (12); burglary with no inventory 4, 11 with copies; flood (9 files, claim tag) up to 6; any pack with links only 4. Saved files are Markdown from save-text. If writing also saved a letter file, its real path and format are listed as returned. If the probe recorded a different `save_prompts` pattern ([probe.md](probe.md)), the announced counts follow it.

**Order of the save**: after reply 4, the Step 14 letter draft (before any prompt); mkdir; Step 11 re-check of the originals (reads); copies and their fingerprints, or the claim tag; 01, 02, 03; the fingerprint of 02.

## Copies

- Copies keep their original names; the index maps exhibits to files. A copy whose SHA-256 differs from its original is a failed row, and the pack is not presented as complete (E5).
- **Name clash**: when two evidence files share a name (two `IMG_0412.jpg` from different phones, two `receipt.pdf`), the later one goes in `evidence/[exhibit number]/`, made with mkdir: +1 prompt per clash, counted in the announcement. Without copies a shared name costs nothing.
- **Asked for after a links-only pack** ("copy the evidence"): 1 folder (`evidence`) + N copies + `05-copy-record` (copied path, original path, copy SHA-256, copy matches original). 02-evidence-index is not rewritten.
- An unclear copy result is checked with stat on the expected path before anything else; a file is never copied twice.

## Which files are exhibits

- **Slim (default)**: per item, the primary photo and one value-proof file, plus confirmed serial-label photos for items on the police list, plus damage photos or saved camera snapshots, plus emergency-cost receipts. For a confirmed unphotographed EXIF capture device (Shot-at-Home Ghost-Gear), cite 2–3 newest home-cell EXIF photos shot by that device as its ownership-proof exhibits in `01-claim-letter` and `02-evidence-index`.
- **All files** (on "all files"): every confirmed photo and document for each item. With copies it adds one prompt per extra file, and above 8 files the claim tag is used instead.
- Photos marked as showing a person are left out unless the user adds them.
- A whole bank statement is included only after the user answers the statement decision.
- The exact count is stated once, before starting, as a sum, and each prompt is introduced as "Save prompt [i] of [k] · [what]" ([conversation.md](conversation.md)).

## Cover summary (top of 01-claim-letter)

Theft:

```text
CLAIM SUMMARY: prepared YYYY-MM-DD from personal records
Incident:       Burglary · [start] to [end] [zone]
Crime ref:      [given, or you add]        Policy no: [you add]
Items:          [n] items · [total per currency] (purchase prices from receipts)
Proof:          [a] ownership and value · [b] ownership only · [c] none found
Evidence:       [n] files[ copied into evidence/ / at their NAS paths], each fingerprinted · [u] unchanged since inventory of [date][ · all copies match their originals]
Inventory:      saved [date], fingerprint [full 64]; [policyholder confirmed it matches their email of that date / not checked]
Camera:         [cameras not reviewed in this pack / no cameras are set up]
```

Damage:

```text
CLAIM SUMMARY: prepared YYYY-MM-DD from personal records
Incident:       [Flood / Fire / Escape of water / Accidental damage] · started [date time zone] · ongoing when this pack was prepared
Policy no:      [you add]
Items:          [n] items · [total per currency] (purchase prices from receipts)
Proof:          [a] ownership and value · [b] ownership only · [c] none found
Evidence:       [n] files[ copied into evidence/ / at their NAS paths], each fingerprinted · [u] unchanged since inventory of [date][ · all copies match their originals]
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
- Dates: an inventory saved on or after the incident start never stops the pack. Its files read "found during this claim (inventory saved after the loss began)", the Inventory line reads "saved [date], after the loss began; not used as a baseline", and the claim continues. An incident start later than today is asked about once before anything is written.

## Schedule of loss (directly under the cover summary)

`No. | Item | Make and model | Qty | Bought | From | Purchase price (receipt) | Replacement cost (you add) | Age | Last photo date (camera) | Exhibits`

One row per item, highest price first, in the same order as the item blocks. Unknown cells read "not available"; replacement cost reads "[you add]". It is the one table a claims handler can key from.

## Item blocks (in the letter, highest price first)

```text
1. [item], [brand and model if confirmed]
   Serial:                     [user-confirmed only, else not available]
   Bought:                     [YYYY-MM-DD] from [merchant]
   Purchase price (receipt):   [amount and currency]
   Replacement cost:           [you add]
   Age:                        [years and months]
   Last photo date (camera):   [YYYY-MM-DD] · [at home / at home (session-anchored) / elsewhere / place not recorded]
   Seen at home:               [k] of the 12 months before the loss[ · not seen in [month YYYY]] · last at home [YYYY-MM-DD]
   Ownership proof:            E01 photo ([file name]) · E02 serial label ([file name])
   Value proof:                E03 receipt ([file name])
   Specified item:             [yes, named in schedule / no / not checked]
```

- Each block pastes straight into an online claim form.
- Every exhibit names its file: the file name in `evidence/` when copied, else its original NAS path (relative to the home folder).
- Age is arithmetic on real dates from purchase to incident start: "1 year", "2 years", "11 months", "1 year 10 months". Never "1 years" or "0 years".
- "Last photo date (camera)" is the newest photo before the incident start, with its place label. The letter never says "at home" unless the label is "at home".
- "Seen at home" is the Possession Timeline for the 12 months ending with the incident month, counting only photos taken before the incident start ([possession-timeline.md](possession-timeline.md)). Missing months are named when 1 to 3 are missing. "0 of the 12 months" is written as it is, never left out; the weak-proof advice stays in chat, not in the letter.

## Letter rules

- Order: summary box; schedule of loss; name, address and policy number marked "[you add]"; a short opening; circumstances block (theft) or damage record (damage); item blocks; extra costs; the **numbered exhibit list** (E01, E02, …: what each shows and its file in `evidence/` or its NAS path); a sentence that the evidence index records a file fingerprint (SHA-256) for every file, which shows whether the file has changed since the inventory date; signature space "[you add]".
- Written in the first person as the policyholder. The user's own words are used as theirs: "Cause: burst pipe under the kitchen sink", never "as described by you".
- A field the user did not answer is written as `not given`, never as a bracketed placeholder. The only bracket in a finished letter is "[you add]", for things the user fills in before sending.
- No estimates, no replacement values, no opinions about cause or liability, no "proven", no personal identifiers beyond what the user supplied.
- Language: the user's conversation language. Terms: UK by default ("claim letter", "excess", "specified items", "crime reference"); US terms for US users ("deductible", "scheduled items", "police report number"), from the wording sets in [conversation.md](conversation.md); currency as printed.

## 02-evidence-index

**Part A, per exhibit**: `Exhibit | Item | What it shows | File | SHA-256 | Since inventory | Seen at home`

- Example: `E03 | [item] | Purchase receipt with date and price | evidence/[file name] | [64 characters] | unchanged since [YYYY-MM-DD] | [k] of 12 months`.
- Photos read "Photo of the item, dated [camera date]", never "at home" unless the place label says so.
- SHA-256 is written in full and re-checked on the original today (Step 11).
- Since inventory is "unchanged since YYYY-MM-DD", "changed since inventory" or "found during this claim".
- Seen at home is the item's months seen at home in the 12 months before the loss ("0 of 12 months" written as it is).

**Part B, file details**: `Exhibit | Size | Original path | Original modified | EXIF capture date`, plus `Copy matches original` (✓ or ✕ FAILED) when copies were made.

- EXIF capture date is for photos, from the inventory or meta, followed by "(camera clock, no zone)" unless the EXIF data gives a zone; blank otherwise.
- Footer: "Created YYYY-MM-DD. Originals stay at the paths listed. Anyone can re-check any file with a standard SHA-256 tool. The fingerprint of this index is kept separately by the policyholder."

The index's own SHA-256 is computed after saving; it cannot appear inside the file. In chat the user is told to email themselves 02-evidence-index instead of copying a code.

## 03-incident-record (theft)

1. **Camera events**: on the fast lane cameras come after the pack, so this reads "Camera events: not reviewed in this pack" (or "No cameras are set up." when the save-time `cameras` read found none). Chosen events go in `04-camera-events`: one row per event, oldest first: date and time with zone, camera, event type, summary with names removed, evidence (snapshot exhibit number, or reference and expiry). Footer: "No person or vehicle has been identified."
2. **Police serial list**: `Item | Brand and model | Serial or IMEI | Colour or marks | Photo exhibit`. Only user-confirmed serials; "none confirmed" when there are none.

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
- Damage photos by exhibit, each with its camera date and time ("taken YYYY-MM-DD HH:MM:SS (camera clock)").
- Before gallery by exhibit, each with its camera date and place label.
- Room Recall items the user ticked, with the photos they were seen in (people excluded).
- Fitted items (units, flooring, worktops) listed separately when named, with no statement about which policy covers them.
- Extra costs: `Exhibit | Date | Merchant | What | Amount`.
