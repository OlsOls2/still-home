# Empty, partial and ambiguous results

User-facing wording for the common cases is in [conversation.md](conversation.md) (E1 to E8).

## Photos

- **Photo index not ready or searches empty**: use search-picture with dir on the named photo folder or the home folder, and say indexing may still be running.
- **More photos than the cap**: at most 30 per category; report which categories were truncated and offer the rest next run.
- **Serial close-up or label photo**: attach it to its group; never a new item.
- **A group may hold two items**: show it under "May be two items" and let the user split it.
- **No item photos**: stop Inventory mode (E1). Never use stock or other users' photos.
- **Photo too unclear to identify**: keep it with item type only and ask the user to name it.
- **No EXIF date**: leave Last photographed blank, or use the file date only when labelled "file date".
- **Photo not owned by the user** (a guest's phone, a shop display): the user removes the row in the draft.

## Receipts, statements and value

- **No value evidence at all**: save the inventory with ownership proof only (E2); remind the user that emailed receipts must be saved to the NAS as PDFs.
- **Receipt unreadable**: one vision read; if date and total are still not legible, any match stays ? Check; if nothing is legible, list it as unreadable.
- **Photographed receipt outside the receipts folder**: found by text search; treated like any other receipt.
- **Non-item receipt** (groceries, pharmacy, care plan, warranty, service, delivery): excluded and only counted. In Incident mode, emergency costs after the incident start are kept as extra costs.
- **Two receipts fit one item**: both shown as ? Check; the user chooses.
- **Duplicate purchase across files**: counted once (reconcile).
- **Statement line only**: ? Check until confirmed; never ✓ Matched automatically.
- **Foreign currency**: kept as printed; totals per currency; never converted.
- **More than 400 value files**: process the newest 400 and say how many were left.

## Policy

- **Policy unreadable or a term not stated**: no flag for that check (E6). Never use typical market limits.
- **Currency differs from the policy**: no comparison for those items; say why.

## Saving and baseline

- **HomeInventory folder missing**: created with mkdir parents true as part of Step 8.
- **Inventory already saved today**: new file gets -2.
- **Over 150 items**: save in parts (-part2 and so on); each part repeats the header.
- **Evidence file unreadable when fingerprinting**: listed in the baseline without a SHA-256.
- **Run budget reached or run interrupted**: offer to save a draft (E8); resume next run.
- **Album already exists**: never modified; offer a dated name.

## Incident

- **No saved inventory**: targeted proof search for the named items (E3). Never a dead end.
- **Inventory over 12 months old**: say its date; search for affected items not in it.
- **File changed since baseline**: kept, flagged "changed since inventory"; never shown as unchanged.
- **File missing since baseline**: listed as missing in the evidence index; the inventory row still stands.
- **No cameras, offline cameras or no events** (theft): continue without a timeline (E4). Offline and removed cameras are still listed, and earlier events are still returned.
- **Damage path**: no camera step and no footage line unless the user asks.
- **Window crosses a daylight saving change**: one query per side.
- **Event count reaches 200**: split the window (E7).
- **Person names or face labels in event summaries**: replaced with "person" before showing or saving.
- **Household events in the window**: the user can leave them out; they are never saved.
- **Camera evidence is a link, not a file**: recorded with expiry; letter says footage is available on request.
- **No damage photos after the incident start**: say so; suggest photographing the damage now, then search again.
- **Letter draft saved as a file by writing**: list its path and format as returned.

## Writes

- **Copy target exists**: overwrite is false; report the conflict and ask.
- **Copy SHA-256 differs from the original**: failed row; the pack is not presented as complete (E5).
- **User declines an approval**: nothing written for that step; keep the confirmed results (E5).
- **Serial or IMEI unconfirmed**: kept out of the letter and serial list; an IMEI needs 15 digits and a valid Luhn check.
