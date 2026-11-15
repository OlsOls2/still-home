# Capability map

Every action below was checked against the official capability catalog (catalogVersion 2.0.0, `data/capability-catalog.json` in the Uliya Skill kit): CLI, owning agent, action name, parameter names and enum values, effect and approval type. The parent Skill only delegates; child experts choose and run the actions. 33 actions in 7 CLIs. Version 3.0.0 adds no new action: the Probe, the first proof, the Room Recall walk-through, the burglary fast lane, Proof Check and home labels reuse actions already listed. Step names: **P** Probe, **F** first proof, **PC** Proof Check; numbers are the SKILL.md steps (12 covers cameras and the damage path).

## Actions used

| CLI → agent | Action | Effect / approval | Parameters this Skill relies on | Steps |
| --- | --- | --- | --- | --- |
| ug-photo → photo-agent | health | read / none | domain photo | P |
| | object-albums | read / none | album-name, page, page-size | 1 |
| | search-classify | read / none | category file-image-recognition, keyword, page, page-size | P, F, 1, 10, 10b, PC |
| | search-picture | read / none | ai-object-name, dir, ocr-contains (repeatable), start-time, end-time, page, page-size | P, F, 1, 2b, 3, 10, 10b, 12, PC |
| | search-screen | read / none | category screen, ocr, scene; keyword, page, page-size | P, 3, 10b, 12, PC |
| | meta | read / none | path (repeatable) | P, F, 1, 2b, 3, 10, 10b, 12, PC |
| | vision-vlm | read / none | path, prompt | F, 2, 2b, 4, 10, 10b, PC |
| | vision-ocr | read / none | path | 2, 4, 10 |
| | albums | read / none | keyword, album-type condition | 8 |
| | album-detail | read / none | album-uuid, get-type full | 3 (refresh) |
| | create-album | state-change / workflow | album-name, add-item (repeatable) | 8 |
| | create-album-condition | state-change / workflow | album-name, ocr-contains | 8 (optional) |
| file-workflow → file-agent | get-user-dir | read / none | none | 0 (also run by 9) |
| ug-filesystem → file-agent | ls | read / none | path (HomeInventory and Still Home) | 0 |
| | find | read / none | path, pattern, type (documents, image), max-depth, limit | 0 (inventories in HomeInventory and Still Home/[label], policy files), F, 1 (fallback), 3, 10, 12, PC |
| | stat | read / none | path | 0, 3, 7, 11, 12, PC |
| | the `cat` action | read / none | path, offset, length | 0, 9 |
| | sha256sum | read / none | path | 0, 7, 8, 11, 15, PC |
| | mkdir | state-change / gateway | path, parents true | 8 (HomeInventory, or Still Home/[label] for a labelled home), 15 (one per name clash, copies only) |
| | cpmv | state-change / gateway | src, dst, type copy, overwrite false | 15 (copies only, opt-in) |
| ug-filemgr → file-agent | tag-get-by-name | read / none | name | 8, 9 |
| | tag-add | state-change / gateway | tag-id (the catalog example passes the tag name) | 8 |
| | tag-add-file | state-change / conditional | path (repeatable), tag-id | 8 |
| | tag-filter | read / none | tag-id | 9 |
| ug-document → document-agent | extract | read / none | query, file, schema receipt, max-files (catalog 1..500; this Skill uses 100, first proof 20) | F, 4, 10, 12, PC |
| | reconcile | read / none | query, file (repeatable), max-files (catalog 1..200) | 4, 5b |
| | qa | read / none | query, file, intent extraction, answer-mode list or table | F (single-item limit and specified items, on a yes), 4, 5, 5b (fallback) |
| | writing | mixed / gateway | task draft, style formal, query or content | 14 |
| ug-knowledge → knowledge-agent | save-text | state-change / workflow | path, content, filename-hint; returns verified, outputFile, contentBytes | 8, 15, after-pack offers (04-camera-events, 05-copy-record, 06-additional-items) |
| | audio-transcription | read / none | path | optional voice note |
| ug-surveillance → security-monitor-agent | cameras | read / none | status 0..3, include-deleted true | 12 (after the pack, on a yes) |
| | event-timeline | read / none | start-time, end-time, timezone, camera-id (repeatable), limit | 12 |
| | event-evidence | read / none | event-id (repeatable), evidence-type snapshot, purpose export_request, max-items, ttl-sec | 12 |

## Conditional capabilities and fallbacks

Used only in the way the catalog documents. Where behaviour is not documented, the Skill does not assume it; each row is pending NAS validation.

| Need | What the catalog says | How the Skill handles it |
| --- | --- | --- |
| Object-typed search values | In search-picture, `ai-object-name`, `ocr-contains`, `dir` (and `location`, `file-name-contains`) are typed `object`, and no catalog example shows their value format | Plain words and paths are passed as given (for example ai-object-name laptop). **Probe check 1** ([probe.md](probe.md)) tests this on every first run, before anything else: plain, then search-classify, then the object form; the result is recorded in `capabilities` and later searches use it. By hand on test day: one ai-object-name search and one ocr-contains search on known photos. If both come back empty while search-classify finds the same photos, the format is wrong: Steps 1, 2b, 3, 10, 10b and 12b fall back to search-classify (category file-image-recognition) and search-screen (category ocr) by keyword, then to the find-and-meta delegations below. Never reported as "no photos" until this check has passed. |
| Where a photo was taken | meta returns EXIF data; the names of GPS fields are not documented. search-picture has a `location` object and search-screen has category location with location-level, but neither object format nor result shape is documented | The child returns a GPS position only if meta returns one. The parent rounds it, asks the user once to confirm home, records only at home, elsewhere or place not recorded, and discards positions. The `location` parameter and location search are not used. No position at all: date-only timeline, E10. |
| Room photos by scene | search-screen category scene with keyword exists (catalog example is a scene keyword); the room-word vocabulary is not documented, and search-screen and search-classify may return categories rather than photos | Scene search, then search-classify, each page 1 of page-size 100; if both are empty or return only categories, search-picture by the room's everyday objects (living room: sofa, television; kitchen: oven, fridge; bedroom: bed, wardrobe; study: desk, monitor), keeping photos found for at least 2 of them; then a folder the user names (dir with start-time and end-time), then E9. meta on at most 100 results. Never another room's photos. |
| Item photo history and result size | search-picture, search-screen and search-classify take page and page-size; sort-by values, total-judge and whether the time filters use capture or upload date are not documented | No sort-by or total-judge. Timeline: at most 3 pages of 100. Every other search: page 1 of page-size 100 only, and meta on at most 100 results. Every photo is re-dated from meta before it is counted. |
| Month grouping | timeline has group-by month but is state-change with workflow approval | Not used. The parent buckets months from the search results. |
| Smart receipts album | create-album-condition exists with ocr-contains; albums lists album-type condition. Whether new photos are added automatically, and how several ocr-contains values combine, are not documented. In the catalog, create-album-condition's `ocr-contains` carries the enum image, video, folder, oexe, which looks like file types rather than text | One keyword (TOTAL), created only on a yes (one prompt). If the NAS rejects TOTAL, the optional Receipts to file album is skipped and said so in one line ("The receipts album isn't available on this NAS; your receipts are still found by their text"); the prompt count drops by one and the Step 3 text searches still run. A refresh reads an existing album with album-detail and still runs every Step 3 text search, so nothing depends on the album. Probe check 5 tests the read half; the write half is recorded when the user accepts the album. **Test-day check**: create the album once with TOTAL. |
| Comparing two policies | reconcile takes file (repeatable) and query; its output shape is not documented | If reconcile returns no quote per term for each file, qa runs on each file and the parent compares. |
| Camera snapshots stored in the pack | event-evidence offers purpose export_request and ttl-sec; the return is described only as events and evidence, not as a saved NAS file | If a NAS file path is returned, it is copied and fingerprinted. Otherwise the reference and expiry are recorded, the letter says footage is preserved and available on request, and the user is told the links expire. |
| PDF or DOCX claim letter | writing returns output_file; the format is not documented | Text is saved with save-text. A writing output_file is listed with the format the result states, never called PDF or DOCX otherwise. |
| Copy several files in one call | cpmv src is not repeatable; file-workflow batch-move documents actionType without its values | The Quick pack copies nothing: exhibits point at original paths, fingerprints re-checked on the originals (4 approvals: 1 folder + 3 documents). Copies are opt-in: one cpmv copy per file, one prompt each, announced in the sum. batch-move is not used. Pending NAS validation. |
| Exhibit-numbered copy names and name clashes | cpmv dst is a single string; whether it may be a full file path is not documented; overwrite false refuses an existing name | Copies keep their original names; the evidence index maps exhibits to files. Only with copies: when two evidence files share a name (two IMG_0412.jpg from different phones, two receipt.pdf), the later one goes into evidence/[exhibit number], made with mkdir: one extra prompt per clash, counted in the announcement. Without copies a shared name costs nothing. Renaming copies is a test-day check. |
| Approval granularity for document writes | save-text is state-change with workflow approval; whether UGOS asks once per save-text call or once per batch is not documented | Counted as one approval per document (Quick pack: 1 folder + 3 documents = 4). If the NAS asks less often, say the lower total; if more, say so with the new total before continuing. Probe check 4 records what the first approved write shows ([probe.md](probe.md)); by hand on test day: [validation.md](validation.md). User-facing copy calls each approval a "save prompt". |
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
| Probe on first run (3.0.0) | The five behaviours above (value format, GPS field names, scene search, save-prompt granularity, ocr-contains on create-album-condition) are undocumented | One read-only photo-agent delegation, about 5 calls (at most 8), page-size 10, no vision model ([probe.md](probe.md)). Checks 4 and 5 are inferred from writes the user approves anyway; the probe itself writes nothing. Results are saved in the inventory record's `capabilities` section and reused. Pending NAS validation. |
| First proof before any save (3.0.0) | No catalog action reports timing; "about 60 seconds" is a design target | Reads only: Step 2b for one item, one find, one extract, and qa on the policy only on a yes ([tonight-check.md](tonight-check.md)). Said as "first proof before any save", never as a time. Pending NAS validation. |
| Monthly Proof Check (3.0.0) | No catalog action schedules a Skill | Offered only if UGOS itself can schedule a Skill (pending NAS validation); otherwise the user asks "What changed since my last check?" and the Summary records the suggested date. |
| Several homes on one NAS (3.0.0) | find, ls and mkdir take any path; nothing is home-specific | Unlabelled home: HomeInventory, as before. Labelled home: Still Home/[label], made with mkdir parents true at its first save and counted in the save prompts ([homes.md](homes.md)). Nothing is moved. |
| Burglary fast lane counts (3.0.0) | save-text and mkdir approval behaviour as above | 4 replies + 4 save prompts (5 if the letter draft asks). Cameras, the policy check, Room Recall and copies run only after the pack, each as its own offer with its own prompt count. Pending NAS validation. |

## Delegations referenced from SKILL.md

SKILL.md names these by step to stay short. Every square bracket is replaced with real values from earlier results before the delegation is sent.

**Step 3, receipt photos by their text:**

`delegate --target photo-agent --instruction 'Find photographed receipts and order confirmations whatever their file names. Run search-picture once for each ocr-contains value: TOTAL, VAT, Receipt, Invoice, Order, Subtotal. Run search-screen with category ocr and keyword receipt, then keyword order, and search-screen with category screen and keyword order. [With a saved receipts album ID: also run album-detail with that album-uuid and get-type full.] Return each real photo ID and path once, with the search that found it and its EXIF capture date from meta, at most 100 images. Change nothing. If there are no results, say so.'`

**Step 4, receipt images and unreadable files** (at most 40 per run):

`delegate --target photo-agent --instruction 'For each image: [receipt images and unreadable files], call vision-ocr and return the raw text. If it lacks a legible date or total, call vision-vlm with the prompt: Read merchant, purchase date, each line item with price and currency, and order number exactly as printed; write not legible for anything you cannot read. Return the values per image and say which were legible.'`

**Step 5, policy limits** (quote-only, on a yes):

`delegate --target document-agent --instruction 'Answer from this policy document only: [policy path]. Use qa with answer-mode list. Quote word for word, each with its clause or page, or write not stated: [the 18 policy questions from policy-check.md, written out]. Do not interpret or advise.'`

**Step 8, folder and tag:**

`delegate --target file-agent --instruction 'If [inventory folder path] does not exist, create it with mkdir and parents true. Look up the tag insured-item with tag-get-by-name; if missing, create it with tag-add using tag-id insured-item and look it up again. Add the tag with one tag-add-file call listing these paths as repeated path values: [confirmed evidence paths]. Report the folder path, tag id, each path tagged and each failure.'`

**Step 8, album** (not with "file only"):

`delegate --target photo-agent --instruction 'Run albums with keyword [Home Inventory, Home Inventory YYYY, or Home Inventory followed by the home label]. If no album has exactly that name, call create-album with that album-name and one add-item per confirmed photo: [confirmed photo IDs], and return its real album_uuid and status. If one exists, change nothing and return its album_uuid.'`

The Receipts to file album, only on a yes, uses the delegation in [inventory-record.md](inventory-record.md).

**Step 10, targeted photo search** (up to 10 named items per batch):

`delegate --target photo-agent --instruction 'For each item: [item names with object words], run search-classify with category file-image-recognition and the object word, and search-picture with ai-object-name set to it, end-time [incident start], page 1, page-size 100. Keep at most 10 photos per item with EXIF capture date and GPS position if present from meta. Call vision-vlm on the newest photo per item with the prompt: Does this photo show [item]? Answer yes, no or unsure, then item type, brand and model if printed. Say if a person is visible; do not describe or identify them. Run search-picture with ocr-contains set to S/N, Serial and IMEI and call vision-ocr on hits within 10 minutes of an item photo. Run search-picture with ocr-contains set to each item word and to TOTAL and keep receipt-like images. Return per item photo IDs, paths, dates, positions, the answer, serials and receipt paths. If an item has no results, say so.'`

**Step 10, documents by item words:**

`delegate --target file-agent --instruction 'Under [home folder path], use find with type documents and patterns containing each of: [item, brand and shop words], plus every document whose name contains receipt, invoice, order or statement, at most 100 files. Return real path, size and modification time. Change nothing. If there are no results, say so.'`

**Step 12, cameras** (after a burglary pack, on a yes):

`delegate --target security-monitor-agent --instruction 'Run cameras once for each status value 0, 1, 2 and 3 with include-deleted true. Return each camera_id, name and status. If there are no cameras, say so.'`

`delegate --target security-monitor-agent --instruction 'Run event-timeline with start-time [confirmed start with offset], end-time [confirmed end with offset], timezone [confirmed timezone], limit 200, [camera-id repeated for each chosen camera, or no camera filter for all], with no topic, identity-type or person-name. If the window crosses a daylight saving change, run one query per side; if a query returns 200 events, say there may be more. Return per event its ID, time with timezone, camera, event type and a short summary with any person name or face label replaced by the word person. Do not fetch evidence. If there are no results, say so.'`

`delegate --target security-monitor-agent --instruction 'Call event-evidence once with event-id repeated for each of: [chosen event IDs], evidence-type snapshot, purpose export_request, max-items 2, ttl-sec 86400. For each event return a NAS file path if one was saved, otherwise the evidence reference and its expiry time. Do not identify people, faces or vehicle plates.'`

Saved snapshots are fingerprinted with the Step 11 delegation. With references only, 04-camera-events says footage is preserved and available on request, and the user is told the links expire.

**Step 12, damage photos, before gallery and emergency receipts** (fire, flood):

`delegate --target photo-agent --instruction 'Run search-picture with start-time [incident start as YYYY-MM-DD], end-time [today as YYYY-MM-DD], page 1, page-size 100, at most 60 photos, as damage candidates. Run search-picture with ocr-contains TOTAL and the same start-time, page 1, page-size 100, as receipt candidates. Run search-screen with category scene, page 1, page-size 100 and each room word as keyword: [rooms affected], keeping at most 10 photos per room taken before [incident start], as the before gallery. For at most 100 photos return real ID, path and EXIF capture date from meta. Call no vision model. Change nothing. If there are no results, say so.'`

`delegate --target file-agent --instruction 'Under [receipts folder or home folder path], use find with type documents and then type image, keeping only files whose stat modification time is on or after [incident start]. Return real path, size and modification time, at most 50 files. Change nothing. If there are no results, say so.'`

**Step 14, claim letter:**

`delegate --target document-agent --instruction 'Use writing with task draft and style formal to draft an insurance claim letter in [conversation language, UK or US terms], first person as the policyholder, using only these confirmed facts: [cover summary, schedule of loss, circumstances from the user words with not given for unanswered fields, item blocks with confirmed serials only, exhibits with NAS paths, the line Camera events: not reviewed in this pack or the damage record, extra costs]. Order: summary box; schedule of loss; name, address and policy number marked you add; incident details; circumstances or damage record; item blocks; extra costs; evidence by exhibit; a sentence that the evidence index lists a file fingerprint for every file; signature space. Add no facts, estimates or conclusions about cause or liability. Return the draft text and any real output_file path and format.'`

**Copies** (only when the user asks, after the pack: 1 folder + 1 prompt per file, +1 per name clash, then 05-copy-record):

`delegate --target file-agent --instruction 'Create [Claim folder path]/evidence with mkdir and parents true. Copy, never move, each file into it with cpmv type copy and overwrite false, one file per call: [original paths in exhibit order]. For each exhibit marked name clash: [exhibit numbers], first create evidence/[exhibit number] with mkdir and copy that file into it. Run sha256sum on each copy. Return per file exhibit number, new path, original path, copy SHA-256 and whether it equals the original from: [Step 11 values]. Report a failed copy or mismatch as a failed row and continue.'`

## Fallback delegations (photo index not ready)

Used by Step 1 when health reports indexing is not ready or every search is empty:

`delegate --target file-agent --instruction 'Under [home folder path from Step 0, or the photo folder the user named], use find with type image, recursively, limit 300. Return real path, size and modification time from stat for each file, newest first. Change nothing. If there are no results, say so.'`

`delegate --target photo-agent --instruction 'Run meta on these paths only: [image paths from file-agent]. Return for each the EXIF capture date, camera model and GPS position if present, or not found. Do not search, call vision models or change anything.'`

The parent groups these photos by capture time and Step 2 identifies them; tell the user indexing may still be running.

## Deliberately not used

faces, face-detail, identity-resolve, vehicle-plates, vehicle-plate-detail and figure-albums (no identification of people or vehicles); event-timeline topic, identity-type and person-name; search-picture location and search-screen category location (formats not documented); timeline (state change); ug-filesystem del, rename, chtimes and cpmv type move; file-workflow batch-move and batch-del; tag-delete and tag-set; ug-knowledge answer-official (UGOS help only, no web or recall data).
