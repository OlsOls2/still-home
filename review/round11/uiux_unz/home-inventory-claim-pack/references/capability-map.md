# Capability map

Every action below was checked against the official capability catalog (catalogVersion 2.0.0, `data/capability-catalog.json` in the Uliya Skill kit): CLI, owning agent, action name, parameter names and enum values, effect and approval type. The parent Skill only delegates; child experts choose and run the actions. 33 actions in 7 CLIs.

## Actions used

| CLI → agent | Action | Effect / approval | Parameters this Skill relies on | Steps |
| --- | --- | --- | --- | --- |
| ug-photo → photo-agent | health | read / none | domain photo | 1 |
| | object-albums | read / none | album-name, page, page-size | 1 |
| | search-classify | read / none | category file-image-recognition, keyword, page, page-size | 1, 10, 10b |
| | search-picture | read / none | ai-object-name, dir, ocr-contains (repeatable), start-time, end-time, page, page-size | 1, 2b, 3, 10, 10b, 12b |
| | search-screen | read / none | category screen, ocr, scene; keyword, page, page-size | 3, 10b, 12b |
| | meta | read / none | path (repeatable) | 1, 2b, 3, 10, 10b, 12b |
| | vision-vlm | read / none | path, prompt | 2, 2b, 4, 10, 10b |
| | vision-ocr | read / none | path | 2, 4, 10 |
| | albums | read / none | keyword, album-type condition | 8 |
| | album-detail | read / none | album-uuid, get-type full | 3 (refresh) |
| | create-album | state-change / workflow | album-name, add-item (repeatable) | 8 |
| | create-album-condition | state-change / workflow | album-name, ocr-contains | 8 (optional) |
| file-workflow → file-agent | get-user-dir | read / none | none | 0, 9 |
| ug-filesystem → file-agent | ls | read / none | path | 0 |
| | find | read / none | path, pattern, type (documents, image), max-depth, limit | 0, 1 (fallback), 3, 9 (and policy files), 10, 12b |
| | stat | read / none | path | 0, 3, 7, 11, 12b |
| | the `cat` action | read / none | path, offset, length | 0, 9 |
| | sha256sum | read / none | path | 7, 8, 9, 11, 15 |
| | mkdir | state-change / gateway | path, parents true | 8, 15 (one per name clash, copies only) |
| | cpmv | state-change / gateway | src, dst, type copy, overwrite false | 15 (copies only, opt-in) |
| ug-filemgr → file-agent | tag-get-by-name | read / none | name | 8, 9 |
| | tag-add | state-change / gateway | tag-id (the catalog example passes the tag name) | 8 |
| | tag-add-file | state-change / conditional | path (repeatable), tag-id | 8 |
| | tag-filter | read / none | tag-id | 9 |
| ug-document → document-agent | extract | read / none | query, file, schema receipt, max-files (catalog 1..500; this Skill uses 100) | 4, 10, 12b |
| | reconcile | read / none | query, file (repeatable), max-files (catalog 1..200) | 4, 5b |
| | qa | read / none | query, file, intent extraction, answer-mode list or table | 4, 5, 5b (fallback) |
| | writing | mixed / gateway | task draft, style formal, query or content | 14 |
| ug-knowledge → knowledge-agent | save-text | state-change / workflow | path, content, filename-hint; returns verified, outputFile, contentBytes | 8, 15 |
| | audio-transcription | read / none | path | optional voice note |
| ug-surveillance → security-monitor-agent | cameras | read / none | status 0..3, include-deleted true | 12a |
| | event-timeline | read / none | start-time, end-time, timezone, camera-id (repeatable), limit | 12a |
| | event-evidence | read / none | event-id (repeatable), evidence-type snapshot, purpose export_request, max-items, ttl-sec | 12a |

## Conditional capabilities and fallbacks

Used only in the way the catalog documents. Where behaviour is not documented, the Skill does not assume it; each row is pending NAS validation.

| Need | What the catalog says | How the Skill handles it |
| --- | --- | --- |
| Object-typed search values | In search-picture, `ai-object-name`, `ocr-contains`, `dir` (and `location`, `file-name-contains`) are typed `object`, and no catalog example shows their value format | Plain words and paths are passed as given (for example ai-object-name laptop). **Test-day check #1**, before anything else: one ai-object-name search and one ocr-contains search on known photos. If both come back empty while search-classify finds the same photos, the format is wrong: Steps 1, 2b, 3, 10, 10b and 12b fall back to search-classify (category file-image-recognition) and search-screen (category ocr) by keyword, then to the find-and-meta delegations below. Never reported as "no photos" until this check has passed. |
| Where a photo was taken | meta returns EXIF data; the names of GPS fields are not documented. search-picture has a `location` object and search-screen has category location with location-level, but neither object format nor result shape is documented | The child returns a GPS position only if meta returns one. The parent rounds it, asks the user once to confirm home, records only at home, elsewhere or place not recorded, and discards positions. The `location` parameter and location search are not used. No position at all: date-only timeline, E10. |
| Room photos by scene | search-screen category scene with keyword exists (catalog example is a scene keyword); the room-word vocabulary is not documented, and search-screen and search-classify may return categories rather than photos | Scene search, then search-classify, each page 1 of page-size 100; if both are empty or return only categories, search-picture by the room's everyday objects (living room: sofa, television; kitchen: oven, fridge; bedroom: bed, wardrobe; study: desk, monitor), keeping photos found for at least 2 of them; then a folder the user names (dir with start-time and end-time), then E9. meta on at most 100 results. Never another room's photos. |
| Item photo history and result size | search-picture, search-screen and search-classify take page and page-size; sort-by values, total-judge and whether the time filters use capture or upload date are not documented | No sort-by or total-judge. Timeline: at most 3 pages of 100. Every other search: page 1 of page-size 100 only, and meta on at most 100 results. Every photo is re-dated from meta before it is counted. |
| Month grouping | timeline has group-by month but is state-change with workflow approval | Not used. The parent buckets months from the search results. |
| Smart receipts album | create-album-condition exists with ocr-contains; albums lists album-type condition. Whether new photos are added automatically, and how several ocr-contains values combine, are not documented. In the catalog, create-album-condition's `ocr-contains` carries the enum image, video, folder, oexe, which looks like file types rather than text | One keyword (TOTAL), created only on a yes (one prompt). If the NAS rejects TOTAL, the optional Receipts to file album is skipped and said so in one line ("The receipts album isn't available on this NAS; your receipts are still found by their text"); the prompt count drops by one and the Step 3 text searches still run. A refresh reads an existing album with album-detail and still runs every Step 3 text search, so nothing depends on the album. **Test-day check**: create the album once with TOTAL. |
| Comparing two policies | reconcile takes file (repeatable) and query; its output shape is not documented | If reconcile returns no quote per term for each file, qa runs on each file and the parent compares. |
| Camera snapshots stored in the pack | event-evidence offers purpose export_request and ttl-sec; the return is described only as events and evidence, not as a saved NAS file | If a NAS file path is returned, it is copied and fingerprinted. Otherwise the reference and expiry are recorded, the letter says footage is preserved and available on request, and the user is told the links expire. |
| PDF or DOCX claim letter | writing returns output_file; the format is not documented | Text is saved with save-text. A writing output_file is listed with the format the result states, never called PDF or DOCX otherwise. |
| Copy several files in one call | cpmv src is not repeatable; file-workflow batch-move documents actionType without its values | The Quick pack copies nothing: exhibits point at original paths, fingerprints re-checked on the originals (4 approvals: 1 folder + 3 documents). Copies are opt-in: one cpmv copy per file, one prompt each, announced in the sum. batch-move is not used. Pending NAS validation. |
| Exhibit-numbered copy names and name clashes | cpmv dst is a single string; whether it may be a full file path is not documented; overwrite false refuses an existing name | Copies keep their original names; the evidence index maps exhibits to files. Only with copies: when two evidence files share a name (two IMG_0412.jpg from different phones, two receipt.pdf), the later one goes into evidence/[exhibit number], made with mkdir: one extra prompt per clash, counted in the announcement. Without copies a shared name costs nothing. Renaming copies is a test-day check. |
| Approval granularity for document writes | save-text is state-change with workflow approval; whether UGOS asks once per save-text call or once per batch is not documented | Counted as one approval per document (Quick pack: 1 folder + 3 documents = 4). If the NAS asks less often, say the lower total; if more, say so with the new total before continuing. First-hour test-day check #4 ([validation.md](validation.md)). |
| Tag many files in one call | tag-add-file path is repeatable | One call with every path. |
| Receipts found by their text | search-picture ocr-contains and search-screen category ocr exist; matching rules for several values are not documented | One search per keyword, results combined and de-duplicated. |
| Bank or card statement lines | extract has no statement schema | qa with intent extraction and answer-mode table, limited to named payee words. |
| Very large saved text | save-text accepts content or content-ref; how to obtain a content-ref is not documented | content is passed inline. Inventories over 150 rows are saved in parts with -part2 and so on. |
| Files changed since a date | find has date parameters whose basis (date-type) is not documented | find without dates, then filter by stat modification time. |
| Camera status values | cameras status is 0..3 with default 1; the meaning of each value is not documented | One call per value 0 to 3, with include-deleted true. |
| Event count | event-timeline limit default is 10 with no stated maximum and no paging | limit 200 as this Skill's own cap; the window is split when a query returns 200. |
| NAS timezone | no catalog action returns it | The timezone reported by the assistant runtime; otherwise ask once. |
| Album items | create-album add-item format is not documented | Identifiers are passed exactly as the photo search returned them. |
| Album visibility on a family NAS | not documented | Not claimed either way (pending NAS validation). Before saving, the user is told the album and tag may be visible to others who can open their photos, and offered "file only" (folder and inventory file, no tag or album). |
| Photo search before indexing finishes | health reports indexing status; whether search works while indexing is not ready is not documented | The fallback delegations below: no index search. |
| A copy of the inventory off the NAS | No catalog action sends email or writes to a device outside the NAS; the UGREEN app's share and download menus are not in the catalog | The user saves or downloads a copy and emails it to themselves (steps in conversation.md; exact menu names pending NAS validation), or keeps a one-page printable summary saved with save-text (one prompt). |
| Reminders before renewal | No catalog action schedules anything | The Skill suggests the date; the user starts the refresh. |

## Fallback delegations (photo index not ready)

Used by Step 1 when health reports indexing is not ready or every search is empty:

`delegate --target file-agent --instruction 'Under [home folder path from Step 0, or the photo folder the user named], use find with type image, recursively, limit 300. Return real path, size and modification time from stat for each file, newest first. Change nothing. If there are no results, say so.'`

`delegate --target photo-agent --instruction 'Run meta on these paths only: [image paths from file-agent]. Return for each the EXIF capture date, camera model and GPS position if present, or not found. Do not search, call vision models or change anything.'`

The parent groups these photos by capture time and Step 2 identifies them; tell the user indexing may still be running.

## Deliberately not used

faces, face-detail, identity-resolve, vehicle-plates, vehicle-plate-detail and figure-albums (no identification of people or vehicles); event-timeline topic, identity-type and person-name; search-picture location and search-screen category location (formats not documented); timeline (state change); ug-filesystem del, rename, chtimes and cpmv type move; file-workflow batch-move and batch-del; tag-delete and tag-set; ug-knowledge answer-official (UGOS help only, no web or recall data).
