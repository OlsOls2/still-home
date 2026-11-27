# Incident paths

## Incident type

Infer from the first message, then confirm in the same line as the window:

- **Theft path**: burglary, break-in, theft, stolen, robbed.
- **Damage path**: flood, leak, escape of water, fire, smoke, storm, accidental damage.
- Anything else: ask "Was anything stolen, or was it damaged?"

The type picks every opening message: the theft or damage start message, its own first-hours checklist and its own Room Recall offer. A burglary is never opened with a lost-room question; it gets the before-and-after offer.

## Burglary fast lane (default for theft)

A burglary victim needs a pack they can send, not a conversation. The theft path runs as **4 user replies** to a Quick pack that is ready for them to check and send once they add their name, address and policy number, and everything else is offered after the pack is saved. **Links only is the default** (v3.2.1): exhibits name their original paths, so the save-prompt sum announced before reply 4 is 1 folder + 3 documents = **4 save prompts, 5 if the letter draft asks**. "with copies" in reply 4 opts in to copies: 1 folder + N copies + 3 documents with 8 files or fewer, 4 + up to 2 for a claim tag above 8 ([claim-pack-layout.md](claim-pack-layout.md)). Nothing is drafted, written or prompted before reply 4; the letter is drafted right after it (SKILL.md, Step 14). Pending NAS validation.

| # | User reply | What the Skill shows before it |
| --- | --- | --- |
| 1 | What happened and when ("We were burgled last night; [items] were taken") | The start message. If the user's first message already says what and when, it is reply 1 and nothing is asked. Otherwise one question: "What happened, and when were things last as normal?" |
| 2 | Confirms the items and the window (and, with no inventory, the home photo) | One message: the window in one line, the items found in the inventory (or by the targeted search) as a numbered list, the theft first-hours checklist as bullets, "To block now" for any confirmed IMEI, and the question last. With no saved home place, Step H runs first and its question rides on this one: a single "yes" confirms items, window and home |
| 3 | Crime reference number, or "later" | Per item, its proof in one line each (receipt, seen at home, weakest proof named in plain words), then: "Crime reference number? Or say later." |
| 4 | "yes, save" (links only), or "yes, save, with copies" | The Quick pack announcement: the total re-read from the saved inventory, the files, the save-prompt sum (4, links only) with the "with copies" sum as the alternative, and the first and last 8 characters of the inventory's fingerprint: "If you kept a copy of your inventory, say "yes, save, it matches" if yours does." |

Then the letter draft (Step 14, reads the confirmed facts only), then the save prompts, each introduced as "Save prompt [i] of [k]". The **fingerprint check runs during the save** (Step 11, reads only, before any copy and before 02-evidence-index is written): every exhibit is re-checked on its original path and recorded as "unchanged since [inventory date]", "changed since inventory" or "found during this claim". No reply is needed for it.

What the fast lane leaves out of the first four replies:

- **Circumstances**: taken from reply 1's own words. How entry was made, forced entry, police attended and insurer notified are "not given" unless reply 1 or 3 said them. The pack never shows a bracketed placeholder.
- **Letter review**: the letter draft is not shown for an "ok"; the user reads it in the pack. Changes afterwards are saved as a new file (`01-claim-letter-2`), never by editing the saved one.
- **Inventory match**: if reply 4 is a plain "yes, save", the cover says the inventory fingerprint was "not checked".

**After the pack** (the pack-saved message, with the one "how to send it" line, then offers, each a yes or no; none is required):

Room Recall before and after ([room-recall.md](room-recall.md); ticks saved as `06-additional-items`, 1 save prompt), the policy check ([policy-check.md](policy-check.md); read only) and camera events ([Theft path](#theft-path); `04-camera-events`, 1 save prompt). Wording: [conversation.md](conversation.md).

Copies are offered only in the reply-4 announcement ("with copies"); after a links-only pack they are made only if the user asks ("copy the evidence"). Expected counts on the synthetic library: [validation.md](validation.md).

Damage paths (fire, flood) keep their own order below; Room Recall comes earlier there, because the user often cannot list a burned room.

## Incident window

Use the NAS timezone. In chat, windows are human dates ("Wed 28 Oct, 18:00 to Thu 29 Oct, 08:00 GMT"); files use YYYY-MM-DD. Derive the UTC offset separately for the start and the end (daylight saving may differ, for example across the last Sunday of October in the UK) and pass both, with the timezone, to the camera query.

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

1. Crime reference number: asked once, as fast-lane reply 3; optional ("later"). If given, it goes in the cover summary; otherwise "[you add]".
2. Circumstances block, from the user's own words in the fast-lane replies only (or the theft details template, if the user asks to add details after the pack): when discovered, how entry was made, forced entry (yes, no or not sure), police attended (yes or not yet), insurer notified (yes or not yet), where the items were (in the home, shed or garage, away from home). Unanswered lines are "not given".
3. Where the items were: "shed or garage" or "away from home" brings the quoted outbuildings or away-from-home limit into the Step 13 decisions ([policy-check.md](policy-check.md)). The letter only lists the facts.
4. Camera timeline (offered after the pack in the fast lane; the `cameras` read runs during the save so 03-incident-record can say "No cameras are set up" when true): list cameras for every status value with include-deleted; no cameras set up gives E4a and no question. Let the user choose cameras and leave out household events; strip names; request snapshots with purpose export_request.
5. Police serial list (second part of 03-incident-record): item, brand and model, confirmed serial or IMEI, colour or marks, photo exhibit.
6. Room Recall before and after, offered after the pack and run when accepted ([room-recall.md](room-recall.md)).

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

Never stop at "no inventory". Run the targeted proof search (Step 10: photo, serial-label and receipt searches for each named item, then file-name search for receipts and statements) for the named items, at most 10 per batch:

- Step H first when no home place is saved: the home question rides on fast-lane reply 2, so the reply count stays 4.
- Receipts in a shared folder: when the home-folder document search finds no receipts, reply 2's question adds "If your receipts are in a shared folder, add its name."; a name given there is searched before reply 3 (one more read delegation), so the reply count stays 4. Never search a shared folder the user did not name.
- Photos of each item taken before the incident start: object search with brand names mapped to object words, at most 10 per item, one vision check on the newest photo, its place label.
- The seen-at-home line for each claimed item: the Step 2 item-check search over the 12 months before the loss, so the Possession Timeline is there even without an inventory.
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
