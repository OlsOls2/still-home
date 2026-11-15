# Possession Timeline and "photographed at home"

Insurers ask three things: did you own it, what did it cost, and was it still there. Receipts answer the first two. The Possession Timeline answers the third from photos the user already took: for each item, the months in the last 12 in which it was photographed **at home**.

## Home place (asked once)

1. Step 1 returns, for each item photo, the GPS position if `meta` returns one. The catalog documents that `meta` returns EXIF data but not the names of its GPS fields, so a photo with no readable position is "place not recorded".
2. The parent rounds each position to 3 decimal places (a cell of roughly 100 m) and counts item photos per cell.
3. It asks once, with the home-place template in [conversation.md](conversation.md), whether the busiest cell is home, naming an example photo and its camera date, never a position or street. "No" lets the user pick a photo taken at home; "I'd rather not use places" sets every photo to "place not recorded".
4. The answer is kept in the saved inventory as "home place confirmed [date] from [photo path]" (a path, never the position) and reused on a refresh: the parent reads that photo's position again with `meta` and compares new photos against its cell.
5. Positions are compared during the run and then discarded. They are never written to a file, shown in chat or passed to another step. The `search-picture` `location` parameter is not used, because its object format is not documented.

Every photo is then labelled:

| Label | When |
| --- | --- |
| at home | its rounded position is the confirmed home cell or a neighbouring cell |
| elsewhere | it has a position outside those cells |
| place not recorded | it has no readable position, or the user chose not to use places |

## The month strip

- Window: the 12 calendar months ending with the current month (in Incident mode, ending with the month of the incident start).
- Step 2b searches the item's object word over the window (`search-picture` with `ai-object-name`, `start-time`, `end-time`, `page-size` 100, at most 3 pages). Photos are kept only when their EXIF capture date from `meta` falls in the window, because the catalog does not say whether the time filters use capture or upload date. `total-judge` is not used; counts come from the pages read.
- One mark per month: **■** at least one photo at home; **○** photos only elsewhere; **?** photos only with place not recorded; **–** no photo.
- "Seen at home (last 12 months)" is the number of ■ months, written "k of 12". A ? month never counts as at home.
- Below the table, each item gets one line: the facts in words first ("seen at home in 8 of the last 12 months · first seen 2025-11-08 · last at home 2026-07-18"), with "not seen in [month YYYY]" when 1 to 3 months are missing, then the strip. In chat the words come alone ("Seen at home in 11 of 12 months; not seen in March"); the strip is shown only when the user asks for it.
- `ug-photo timeline` is not used: the catalog marks it as a state change that needs workflow approval. Months are bucketed by the parent.

## Everyday photos are sightings, not proof files

The timeline search finds every photo of the item in the window, including everyday photos taken months apart (a laptop on the same desk each month). They date the item and give "Last photo date (camera)", but they are not proof files: Step 7 fingerprints only the item's evidence group (and its receipt), and Step 15 copies only exhibits. The proof-file and approval counts therefore do not grow with everyday photos.

## Is it the same item?

Object search works on item types, so a search for "watch" can return any watch. The parent therefore:

1. Asks vision (Step 2b) whether the oldest and the newest photos in the window show the same object as the item's description, with its colour. If the answer is not yes, it moves one photo inward, at most 2 extra checks per item.
2. Counts months only between the first and last photos that passed.
3. When the inventory holds two or more items of one type (two bikes), assigns a photo to an item only when the brand or colour in the vision answer tells them apart. A photo that cannot be told apart is counted for neither, and the inventory says: "Two items of one type ([type]): photos were split by [brand / colour]. Check the split." Months are never assigned silently.

## Fields written

| Field | Rule |
| --- | --- |
| Last photo date (camera) | the newest EXIF capture date among the item's photos, YYYY-MM-DD; blank if no photo has an EXIF date, never the file date unless labelled "file date" |
| Place | "at home", "elsewhere" or "place not recorded" for that newest photo. If it is not at home, add "; last at home [date]" and, when one exists, "; last photo elsewhere [date]" |
| Seen at home (last 12 months) | "k of 12" |

The claim letter's item block and schedule of loss use "Last photo date (camera): [date] · [place]". Nothing in the pack says "photographed at home" unless the place label is "at home".

## Re-photograph list

- An item whose last photo **at home** is more than 12 months old goes under "Re-photograph" with that date, even if a newer photo was taken elsewhere.
- An item with photos only marked place not recorded uses its newest photo date, labelled "place not recorded".
- Items with no EXIF date at all are listed as "date unknown".

## Incident mode

- The item block shows "Last photo date (camera)" and place for the newest photo taken **before** the incident start, and a "Seen at home" line for the 12 months ending with the incident month ([claim-pack-layout.md](claim-pack-layout.md)). With an inventory, Step 11 re-runs the Step 2b search for the claimed items so the count ends at the loss.
- A claimed item with **0 of 12** is said plainly in chat as the weakest proof (and as the costliest item when it is), with other proof to look for; see the progress lines in [conversation.md](conversation.md).
- Step 10 (no inventory, or items not in it) runs the Step 2b search for each claimed item with the window ending in the incident month, so the seen-at-home line ("seen at home in [k] of the 12 months before the loss, last at home [date]") is built with or without a saved inventory, and the same labels apply to the newest photo before the incident. It is shown in chat with the search results and drives the place label in the item block.

## Budget

At most 12 items per Step 2b call, 3 result pages and 4 vision checks per item. On the Valuables preset that is at most 36 searches, one `meta` batch per item and 48 vision checks. Items beyond the cap get "not processed this run".
