# Room Recall

"Your photos remember what was in the room."

After a fire, flood or burglary, insurers ask for a room-by-room list, and people forget things. Room Recall reads the last year of ordinary home photos of a room (a birthday on the sofa, a dog by the TV) and lists every insurable object it can see, including in the background. Each object is marked **on your list** (your inventory), **seen in your photos, never listed**, or **unsure**. Nothing is added to the claim without the user's tick.

## When it runs

- Fire or flood: offered once after the item picker, or straight away when the user names a room ("the fire took the living room"), with the cap stated up front.
- Burglary fast lane: offered only **after** the Quick pack is saved, as one of the extras ([incident-paths.md](incident-paths.md)). Ticked items found then go into a follow-up pack; the saved pack is never edited. The offer is worded by loss type: fire or flood asks about a lost room; burglary offers to compare before and after photos (Room Recall offers in [conversation.md](conversation.md)).
- The same offer asks once: "Photos with people in them: use them only to date things, or skip them? use / skip".
- Works without a saved inventory (no inventory needed; photo AI indexing must be on): see "No inventory" below.
- Read-only. The only writes are the claim-pack writes the user later approves.

## Walk-through: room by room

Room Recall is a walk-through, not a form. It works the same with or without a saved inventory, so no inventory is needed.

1. **First room.** "Which room should we start with?" (pre-filled with the room the user named, for example "the living room"). The cap line and the people question come with this first question only.
2. **Per room**: find and read its photos (below), then show three groups, each headed in words:
   - **On your list ✓**: objects matching the inventory.
   - **Seen in your photos, never listed +**: objects with no inventory item of that type, with the dates seen and "(brand not visible)" unless printed.
   - **Unsure ?**: shown so the user can say what it is; never added as it stands.
   Then one line on what was left out (see Excluded photos) and the tick request: "Reply with the numbers to add, for example "4, 5". Nothing is added until you tick it."
3. **Next room?** After the ticks (or "none"), ask "Next room?" with "done" as the other answer. At most 5 rooms per run; finished rooms are kept if the run stops, and the next run resumes at the next room.
4. **Total**, when the user says "done" or the cap is reached, one line:

   > Across [r] room[s]: [a] items on your list, [b] you never listed ([names]), [c] unsure.

   Fixture (Sam, living-room fire 2026-10-27 21:40 GMT, inventory of 2026-10-23):

   > Across 1 room: 3 items on your list, 2 you never listed (Soundbar, Stand mixer), 1 unsure.

   Then, if anything was ticked: "[t] ticked items go into the claim. I'll look for their receipts next." The total counts objects shown, not ticks; ticks are reported separately.

### Fixture: living room (fire)

- 4 photos checked (cap 6 per room).
- On your list: 55in TV, Handheld games console, Electric guitar.
- Never listed: Soundbar (seen 2025-12-25 to 2026-07-19), Stand mixer (seen 2026-05-17), both "(brand not visible)".
- Unsure: 1.
- Left out: 1 photo taken away from home, 1 photo taken after the fire. 1 photo shows a person and was used only to date objects.
- Added without a tick: 0.

### No inventory

With no saved inventory nothing is "on your list", so the groups become **Seen in your photos +** and **Unsure ?**, and the total reads:

> Across [r] room[s]: [b] items seen in your photos, [c] unsure. Tick the ones you lost.

Ticked objects become named items and get the targeted proof search (Step 10), exactly as with an inventory. Their photos carry "found during this claim".

### Nothing added without a tick

- An object is added to the claim only when the user ticks its number. "All" ticks every object in the "+" group of that room, never the unsure ones.
- Matching an inventory item ✓ does not put it in the claim either: on a fire or flood the user ticks which listed items were lost too ("the guitar survived" is a normal answer).
- Unticked and unsure objects are never written anywhere, including the claim pack and the inventory.

### Unsure objects

- Shown with the photo date and its position in the picture ("small device on the shelf, 2026-05-17"), never a guessed type or brand.
- If the user says what it is ("that's my e-reader"), it becomes a named item in the user's words and is shown again for a tick; it is never matched to an inventory item on the user's word alone without the usual "check it is the same one".
- Otherwise it stays unsure and counts once in the total.

### Excluded photos

Before any image check, photos are dropped and counted, never described:

| Reason | Rule | Said as |
| --- | --- | --- |
| After the incident | taken at or after the incident start | "[k] taken after the [fire/flood]" |
| Away from home | place label "elsewhere" ([possession-timeline.md](possession-timeline.md)) | "[k] taken away from home" |
| Person visible ("use", default) | read once, used only to date objects, kept out of the pack | "[k] show a person and were used only for dates" |
| Person visible ("skip") | dropped after the image check reports a person; the next photo is taken, within the cap | "[k] skipped because they show a person" |

## Finding a room's photos (first delegation)

Every search reads page 1 with page-size 100 only.

1. `search-screen` with `category scene` and the room word as `keyword` (the catalog's own example is a scene keyword). The scene vocabulary is not documented.
2. If that returns nothing: `search-classify` with `category file-image-recognition` and the room word.
3. **Object fallback**, if both return nothing or return only categories rather than photos: `search-picture` with `ai-object-name` set to each everyday object for the room (table below), with `start-time` and `end-time`. A photo is kept only when it was returned for **at least 2** of the room's objects, so a close-up of one television does not count as the living room.
4. If that is empty too: error E9; the user may name a folder, searched with `search-picture` `dir` plus `start-time` and `end-time`. Nothing else widens the search.
5. `meta` on at most 100 results: EXIF capture date and GPS position if present.

The delegation (Step 10b), with every square-bracket description replaced by real values:

`delegate --target photo-agent --instruction 'Find photos of the [room word] taken from [incident start minus 12 months, YYYY-MM-DD] to [incident start, YYYY-MM-DD]. Run search-screen with category scene, keyword [room word], page 1 and page-size 100; if that is empty, run search-classify with category file-image-recognition, keyword [room word], page 1 and page-size 100. If both are empty or return only categories, run search-picture with ai-object-name set to each of [the everyday objects for this room from references/room-recall.md], the same start-time and end-time, page 1 and page-size 100, and keep photos returned for at least 2 of them. [If the user named a folder instead: run search-picture with dir set to that folder and the same start-time and end-time.] Run meta on at most 100 results and return path, EXIF capture date and GPS position if present, else place not recorded. Call no vision model. Change nothing. If there are no results, say so.'`

| Room (and common variants) | Everyday objects searched |
| --- | --- |
| living room, lounge, sitting room | sofa, television |
| kitchen | oven, fridge |
| bedroom | bed, wardrobe |
| study, home office | desk, monitor |
| any other room | ask the user for two objects that are always in it, or a folder |

The objects only find photos of the room; they are never listed as claim items unless the vision read lists them and the user asked for "everything".

Window: from 12 months before the incident start up to the start. Room words are the user's own ("living room", "kitchen", "study"), plus singular and common variants ("lounge" for living room) only if the first search is empty.

## Choosing photos (parent)

- Keep only photos taken before the incident start, and at home under [possession-timeline.md](possession-timeline.md) (a photo with "place not recorded" is kept and marked so; a photo "elsewhere" is never used).
- Group photos taken within 10 minutes; take the largest of each group.
- Pick at most **6 groups per room**, newest first, spreading across different months. The object fallback never raises this cap.
- Rooms: at most 5 per run. Finished rooms are kept if the run stops; Room Recall resumes at the next room.
- Cap line before any vision call: "up to 6 photos per room, so at most [6 × rooms] image checks".

## Reading the photos (second delegation)

The Room Recall object prompt, written out in full into the delegation:

> List every portable or insurable object you can see, including in the background, one per line as: item type, brand or model only if printed text or a logo is visible, position in the picture. Write unsure where you are not certain. Do not describe or identify any person; just say if a person is visible.

One `vision-vlm` call per kept photo (the action takes one `path`).

The delegation (Step 10b), after the parent has kept at most 6 photos taken at home before the incident, newest first across different months:

`delegate --target photo-agent --instruction 'For each of these photos: [up to 6 kept paths], call vision-vlm with the prompt: [the Room Recall object prompt from references/room-recall.md, written out]. Return per photo the object lines and whether a person is visible. Change nothing.'`

## Merging and matching (parent)

1. Normalise each object line to an item type using the object words in [inventory-record.md](inventory-record.md) (TV = television, soundbar, stand mixer, guitar...). Furniture and fittings are dropped unless the user asked for "everything".
2. Merge the same type across photos of one room into one object, with the first and last dates seen and the photos it appears in.
3. Match to the inventory:
   - **On your list ✓** (on your inventory): same type and, where the inventory has a brand or model and the vision line printed one, the same brand or model. If the inventory holds exactly one item of the type but nothing confirms it is the same object, add "check it is the same one".
   - **Seen in your photos, never listed +**: no inventory item of that type.
   - **Unsure ?**: the vision line says unsure, or the type is not clear. Shown, never added, never written.
4. Never add a brand, model or price that the photo does not print. An object not on the inventory reads "(brand not visible)" unless a logo or printed text was read.
5. "Best photo" for an object not on the inventory is the newest photo of it without a person.
6. In chat, each group is headed in words with its symbol after; item lines carry no leading symbol, so a screen reader hears the words first.

## Burglary: before and after

1. "Before": the room's photos as above. "After": photos from the incident start to today found with `search-picture` (or in a folder the user names) that the user confirms show the room; the same object prompt.
2. Objects seen in a before photo and not in any after photo become **candidates to confirm as stolen**. Objects in both are "still there".
3. The Skill never decides that something was stolen. Nothing is marked stolen without the user's tick.
4. No after photos: offer to compare once the user takes one, or to use the item picker instead.

## After the tick

- Each ticked object not on the inventory becomes a named item and runs through Step 10 (targeted proof search: photos, serial labels, receipts, statement lines).
- Ticked items go into the claim like any other item. Their source photos can be exhibits when they show no person.
- Unticked and unsure objects are never written anywhere.

## People and privacy

- "use" (default): photos marked as showing a person are used only to date objects and are kept out of the pack. The catalog has no crop or blur action, so they cannot be cleaned up.
- "skip": a photo is dropped as soon as the image check reports a person; its objects and dates are not used, and the next photo is taken instead, still within the 6-photo cap. The image check still sees that photo once, because without face recognition, which this Skill does not use, the NAS cannot tell beforehand which photos show people. This is said in the offer.
- No face recognition; no one is described or named.

## Limits

- Vision models can miss or invent objects. That is why every result is a candidate for the user to tick, not a finding.
- Scene search may not know a room word, and scene or classify search may return categories instead of photos; the object fallback, the folder and E9 cover this.
- This is pending NAS validation: scene search results for room words (probe check 3, [probe.md](probe.md)), the value format of `ai-object-name` (probe check 1), vision recall of background objects, and timing.
- The probe's `scene_search` result sets the search order: when it recorded `categories` or `empty`, the first delegation starts at classify search.
