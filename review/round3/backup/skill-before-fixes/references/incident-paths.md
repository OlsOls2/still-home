# Incident paths

## Incident type

Infer from the first message, then confirm in the same line as the window:

- **Theft path**: burglary, break-in, theft, stolen, robbed.
- **Damage path**: flood, leak, escape of water, fire, smoke, storm, accidental damage.
- Anything else: ask "Was anything stolen, or was it damaged?"

## Incident window

Use the NAS timezone. Derive the UTC offset separately for the start and the end (daylight saving may differ) and pass both, with the timezone, to the camera query.

| User says | Proposed window, then confirm |
| --- | --- |
| "last night" | yesterday 18:00 to today 08:00 |
| "today" or "this morning" | today 00:00 to now |
| "yesterday" or a named day | that day 00:00 to 23:59 |
| "while we were away from [day] to [day]" | first day 00:00 to last day 23:59 |
| exact times | as given |

For the damage path only the start matters; the end is now.

## First-hours checklists

Theft (sent once after the window is confirmed):

- Report to the police and note the crime reference number. Many policies require it; quote the policy's condition if known.
- Tell the insurer as soon as possible; quote the notification time limit if known.
- Ask the network or maker to block stolen phones and tablets; list any confirmed IMEI or serial from the inventory.
- Photograph any damage (door, window, lock) before tidying or repairs.

Damage (sent once after the start is confirmed):

- Photograph and video the damage before clearing up.
- Keep damaged items for inspection if it is safe to.
- Keep receipts for emergency costs: drying, repairs, hire, temporary accommodation, replacement essentials.
- Ask the insurer before permanent repairs.

These are general steps, not insurance advice.

## Theft path

1. Crime reference number: ask once, optional. If given, it goes in the cover summary.
2. Circumstances block for the letter, from the user's words only: date and time discovered, how entry was made, forced entry (yes, no or not known), police attended (yes, no or not yet), insurer notified (yes or not yet). Unknown fields stay blank.
3. Camera timeline: list cameras of every status including removed ones; let the user choose cameras and leave out indoor or household events; strip person names from summaries before showing or saving; request snapshots with purpose export_request.
4. Police serial list: one page with item, brand and model, confirmed serial or IMEI, colour or marks from the description, and the photo exhibit number.

## Damage path

1. Damage record for the letter, from the user's words only: date and time the damage started, cause as the user describes it, rooms affected, water depth or extent if given, damaged items kept for inspection (yes or no), temporary work done.
2. Damage photos: photos taken from the incident start to now, confirmed by the user, copied and fingerprinted.
3. Before gallery: the affected items' inventory photos and room photos taken before the incident start, to show pre-loss condition.
4. Extra costs: receipts dated on or after the incident start for emergency costs. They are exempt from the services exclusion here and listed separately from items.
5. No camera section and no "no footage" line in the letter unless the user asks for cameras.
6. Wider categories: offer the "Everything" preset (furniture, kitchen, bedding, books, clothing), because damage claims cover far more than valuables.

## No saved inventory

Never stop at "no inventory". Run the targeted proof search (SKILL.md Step 10) for the named items only:

- Photos of each item taken before the incident start: keyword and object search, at most 10 per item, one vision check on the newest photo.
- Serial labels among those photos found by text search.
- Receipts by their text (item words and TOTAL) and by file name; statements by file name.
- Extract and match with [inventory-record.md](inventory-record.md). Files found this way have no baseline and are marked "found during this claim".

Afterwards, offer to save a full inventory once things are calmer.

## Saved inventory is old

If the newest inventory is more than 12 months old, say its date in the item picker and run the targeted search for any affected item not in it.
