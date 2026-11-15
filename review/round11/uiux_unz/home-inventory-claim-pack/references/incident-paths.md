# Incident paths

## Incident type

Infer from the first message, then confirm in the same line as the window:

- **Theft path**: burglary, break-in, theft, stolen, robbed.
- **Damage path**: flood, leak, escape of water, fire, smoke, storm, accidental damage.
- Anything else: ask "Was anything stolen, or was it damaged?"

The type picks every opening message: the theft or damage start message, its own first-hours checklist and its own Room Recall offer. A burglary is never opened with a lost-room question; it gets the before-and-after offer.

## Incident window

Use the NAS timezone. Derive the UTC offset separately for the start and the end (daylight saving may differ, for example across the last Sunday of October in the UK) and pass both, with the timezone, to the camera query.

| User says | Proposed window, then confirm |
| --- | --- |
| "last night" | yesterday 18:00 to today 08:00 |
| "overnight" (damage) | yesterday 18:00 as the start |
| "today" or "this morning" | today 00:00 to now |
| "yesterday" or a named day | that day 00:00 to 23:59 |
| "while we were away from [day] to [day]" | first day 00:00 to last day 23:59 |
| exact times | as given |

For the damage path only the start matters; files say "ongoing when this pack was prepared", never "to now".

## First-hours checklists

Send only the list for the path, as its own message, right after the window is confirmed (templates in [conversation.md](conversation.md)). Load the inventory first (Step 9) so the IMEI and the policy deadline are available. Step 9 also looks for documents named like policy, insurance or schedule; a found policy is offered by name, and the checklist never asks for a file name.

Theft:
1. Report to the police and keep the crime reference number; quote the policy's theft condition if known.
2. Tell the insurer; quote the notification limit and give it as a date, counted from the incident start.
3. Ask the network or maker to block stolen phones and tablets; a "To block now" line gives any confirmed IMEI straight after the picker.
4. Photograph damage to doors, windows or locks before repairs.

Damage:
1. Make it safe: stopcock off (US: water shut-off valve), and the electrics if water is near sockets. If the NAS is in the affected room, move it somewhere dry once it is safe to switch off.
2. Photograph and video the damage before clearing up.
3. Keep damaged items for inspection if it is safe to.
4. Keep receipts for emergency costs; save emailed ones as PDFs to the NAS.
5. Ask the insurer before permanent repairs; give the notification date if known.

These are general steps, not insurance advice.

## Theft path

1. Crime reference number: asked once, inside the theft details template; optional. If given, it goes in the cover summary; otherwise "[you add]".
2. Circumstances block, from the user's answers to the theft details template only: when discovered, how entry was made, forced entry (yes, no or not sure), police attended (yes or not yet), insurer notified (yes or not yet), where the items were (in the home, shed or garage, away from home). Unanswered lines are "not given".
3. Where the items were: "shed or garage" or "away from home" brings the quoted outbuildings or away-from-home limit into the Step 13 decisions ([policy-check.md](policy-check.md)). The letter only lists the facts.
4. Camera timeline: list cameras for every status value with include-deleted; no cameras set up gives E4a and no question. Let the user choose cameras and leave out household events; strip names; request snapshots with purpose export_request.
5. Police serial list (second part of 03-incident-record): item, brand and model, confirmed serial or IMEI, colour or marks, photo exhibit.
6. Room Recall before and after, when offered and accepted ([room-recall.md](room-recall.md)).

## Damage path

1. Damage record from the damage details template only: when it started, cause in the user's words, rooms affected, extent, damaged items kept for inspection, emergency work done. Unanswered lines are "not given".
2. Damage photos: photos taken from the incident start to now, grouped into sessions (a gap of 30 minutes or more starts a new session); the user picks sessions by number. Each photo keeps its camera date.
3. Before gallery: the affected items' inventory photos and room photos taken before the incident start.
4. Room Recall for the affected rooms, when offered and accepted.
5. Extra costs: receipts dated on or after the incident start for emergency costs (drying, repairs, hire, temporary accommodation, essentials). They are exempt from the services exclusion here and listed separately from items.
6. Fitted items (units, flooring, worktops) the user names are listed separately in the damage record, with no statement about cover.
7. No camera section and no "no footage" line unless the user asks for cameras.
8. Wider categories: the "Everything" offer, once, with the item picker.

## No saved inventory

Never stop at "no inventory". Run the targeted proof search (SKILL.md Step 10) for the named items, at most 10 per batch:

- Photos of each item taken before the incident start: object search with brand names mapped to object words, at most 10 per item, one vision check on the newest photo, its place label.
- The seen-at-home line for each claimed item: the Step 2b search over the 12 months before the loss, so the Possession Timeline is there even without an inventory.
- Serial labels among those photos found by text search.
- Receipts by their text (item words and TOTAL) and by file name; statements by file name.
- Room Recall can rebuild a room's contents when the user cannot list them.
- Extract and match with [inventory-record.md](inventory-record.md). Files found this way have no baseline and are marked "found during this claim".

Afterwards, offer to save a full inventory once things are calmer.

## Saved inventory is old

If the newest inventory is more than 12 months old, say its date in the item picker and run the targeted search for any affected item not in it.

## Voice note (optional, either path)

When the user offers a voice note describing what happened:

`delegate --target knowledge-agent --instruction 'Transcribe this voice note with audio-transcription: [voice note path]. Return the transcript text only. If it cannot be read, say so.'`

Only the words the user approves go into the circumstances block or damage record.
