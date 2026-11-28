# Possession Timeline and "photographed at home"

Insurers ask three things: did you own it, what did it cost, and was it still there. Receipts answer the first two. The Possession Timeline answers the third from photos the user already took: for each item, the months in the last 12 in which it was photographed **at home**.

## Home place (asked once, before the first proof)

1. **Step H** runs before anything is labelled "at home": before the first proof, and on the no-inventory incident path before reply 2. Its photo-agent task searches the named item's photos, reads `meta`, rounds each position to 3 decimal places (a cell of roughly 100 m) and returns only counts and the newest photo of the busiest cell: never a position.
2. The parent asks once, with the home-place template in [conversation.md](conversation.md), naming that photo and its camera date, never a position or street. A yes makes it the **home reference photo**. "No" lets the user pick a photo taken at home; "I'd rather not use places" sets every photo to "place not recorded".
3. Skipped when a home place is already saved, or the probe recorded `gps_fields: none` (no positions at all): every photo is then "place not recorded", the user sees E10 once, and the first proof says "photographed in [k] of 12 months (place not recorded)" instead of "seen at home". A ? month never counts as at home.
4. The answer is kept in the saved inventory as "home place confirmed [date] from [photo path]" (a path, never the position) and reused on a refresh.
5. **Positions never leave the photo expert's task.** Each photo delegation (Steps 1, 2, 10, 10b and the image-file fallback) is given the home reference photo's path, reads its position itself and returns only the label below. The parent never receives, writes, shows or passes on a position. The `search-picture` `location` parameter is not used, because its object format is not documented.

Every photo is then labelled:

| Label | When |
| --- | --- |
| at home | its rounded position is the confirmed home cell or a neighbouring cell |
| at home (session-anchored) | it has no GPS position, but its EXIF timestamp falls within 15 minutes of a confirmed home-cell photo (camera-clock heuristic, zero coordinates leave photo-agent; degrades to place not recorded if none) |
| elsewhere | it has a position outside those cells |
| place not recorded | it has no readable position (and no 15-minute home session anchor), no home reference photo was confirmed, or the user chose not to use places |

## The month strip

- Window: the 12 calendar months ending with the current month (in Incident mode, ending with the month of the incident start).
- Step 2 item-check searches the item's object word over the window (`search-picture` with `ai-object-name`, `start-time`, `end-time`, `page-size` 100, at most 3 pages). It reads `meta` on at most 5 photos per calendar month, newest first (at most 60 per item), and returns **counts per month** (at home, at home session-anchored, elsewhere, place not recorded) plus the newest photo at home and the newest photo overall, each with date and label. Photos count only when their EXIF capture date falls in the window, because the catalog does not say whether the time filters use capture or upload date. `total-judge` is not used.
- One mark per month: **■** at least one photo at home (including `at home (session-anchored)`, kept explicit in text); **○** photos only elsewhere; **?** photos only with place not recorded; **–** no photo.
- "Seen at home (last 12 months)" is the number of ■ months, written "k of 12". A ? month never counts as at home.
- Below the table, each item gets one line: the facts in words first ("seen at home in [k] of the last 12 months · first seen [YYYY-MM-DD] · last at home [YYYY-MM-DD]"), with "not seen in [month YYYY]" when 1 to 3 months are missing, then the strip. In chat the words come alone, with human dates ("Seen at home in [k] of 12 months; not seen in [month]; last at home [Sun 18 Oct]"); the strip is shown only when the user asks for it.
- `ug-photo timeline` is not used: the catalog marks it as a state change that needs workflow approval. The child returns month counts; the parent only reads them.

## Everyday photos are sightings, not proof files

The timeline search finds every photo of the item in the window, including everyday photos taken months apart (a laptop on the same desk each month). They date the item and give "Last photo date (camera)", but they are not proof files: Step 7 fingerprints only the item's evidence group (and its receipt), and Step 15 copies only exhibits. The proof-file and approval counts therefore do not grow with everyday photos.

## Is it the same item?

Object search works on item types, so a search for "watch" can return any watch. The parent therefore:

1. Has vision (Step 2 item check) check whether the oldest and the newest photos in the window show the same object as the item's description, with its colour. If the answer is not yes, it moves one photo inward, at most 2 extra checks per item.
2. Counts months only between the first and last photos that passed (the child returns only those months).
3. When the inventory holds two or more items of one type (two bikes), assigns a photo to an item only when the brand or colour in the vision answer tells them apart. A photo that cannot be told apart is counted for neither, and the inventory says: "Two items of one type ([type]): photos were split by [brand / colour]. Check the split." Months are never assigned silently.

## Fields written

| Field | Rule |
| --- | --- |
| Last photo date (camera) | the newest EXIF capture date among the item's photos, YYYY-MM-DD; blank if no photo has an EXIF date, never the file date unless labelled "file date" |
| Place | "at home", "at home (session-anchored)", "elsewhere" or "place not recorded" for that newest photo. If it is not at home, add "; last at home [date]" and, when one exists, "; last photo elsewhere [date]" |
| Seen at home (last 12 months) | "k of 12" |

The claim letter's item block and schedule of loss use "Last photo date (camera): [date] · [place]". Nothing in the pack says "photographed at home" unless the place label is "at home".

## Re-photograph list

- An item whose last photo **at home** is more than 12 months old goes under "Re-photograph" with that date, even if a newer photo was taken elsewhere.
- An item with photos only marked place not recorded uses its newest photo date, labelled "place not recorded".
- Items with no EXIF date at all are listed as "date unknown".

## Incident mode

- The item block shows "Last photo date (camera)" and place for the newest photo taken **before** the incident start, and a "Seen at home" line for the 12 months ending with the incident month ([claim-pack-layout.md](claim-pack-layout.md)). With an inventory, Step 11 re-runs the Step 2 item-check search for the claimed items so the count ends at the loss.
- A claimed item with **0 of 12** is said plainly in chat as the weakest proof (and as the costliest item when it is), with other proof to look for ([conversation.md](conversation.md)).
- Step 10 (no inventory, or items not in it) runs Step H if needed, then the Step 2 item check for each claimed item with the window ending in the incident month, so the seen-at-home line exists with or without a saved inventory.

## Budget

v3.2.0: one item per item-check delegation (SKILL.md, Step 2), at most 25 tool calls each: 3 result pages, meta on at most 60 photos in as few calls as possible, and per item at most 7 vision calls: 4 same-object checks, 1 description and up to 2 label reads. The run cap is 60 vision calls; items beyond a cap are "not processed this run" and the partial Tonight Check is shown.
