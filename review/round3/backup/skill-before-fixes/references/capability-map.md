# Capability map

Every action below was checked against the official capability catalog (catalogVersion 2.0.0, `data/capability-catalog.json` in the Uliya Skill kit): CLI, owning agent, action name, parameter names and enum values, effect and approval type. The parent Skill only delegates; child experts choose and run the actions.

## Actions used

| CLI → agent | Action | Effect / approval | Parameters this Skill relies on | Steps |
| --- | --- | --- | --- | --- |
| ug-photo → photo-agent | health | read / none | domain photo | 1 |
| | object-albums | read / none | album-name, page, page-size | 1 |
| | search-classify | read / none | category file-image-recognition, keyword | 1, 10 |
| | search-picture | read / none | ai-object-name, dir, ocr-contains (repeatable), start-time, end-time, page-size | 1, 2, 3, 10, 12b |
| | search-screen | read / none | category screen, ocr, scene; keyword | 3, 12b |
| | meta | read / none | path (repeatable) | 1, 3, 10, 12b |
| | vision-vlm | read / none | path, prompt | 2, 4, 10 |
| | vision-ocr | read / none | path | 2, 4, 10 |
| | albums | read / none | keyword | 8 |
| | create-album | state-change / workflow | album-name, add-item (repeatable) | 8 |
| file-workflow → file-agent | get-user-dir | read / none | none | 0, 9 |
| ug-filesystem → file-agent | ls | read / none | path | 0 |
| | find | read / none | path, pattern, type (documents, image), max-depth, limit | 0, 3, 9, 10, 12b |
| | stat | read / none | path | 0, 3, 7, 11, 12b |
| | the `cat` action | read / none | path, offset, length | 0, 9 |
| | sha256sum | read / none | path | 7, 11, 15 |
| | mkdir | state-change / gateway | path, parents true | 8, 15 |
| | cpmv | state-change / gateway | src, dst, type copy, overwrite false | 15 |
| ug-filemgr → file-agent | tag-get-by-name | read / none | name | 8, 9 |
| | tag-add | state-change / gateway | tag-id (the catalog example passes the tag name) | 8 |
| | tag-add-file | state-change / conditional | path (repeatable), tag-id | 8 |
| | tag-filter | read / none | tag-id | 9 |
| ug-document → document-agent | extract | read / none | query, file, schema receipt, max-files (catalog 1..500; this Skill uses 100) | 4, 10, 12b |
| | reconcile | read / none | file, max-files (catalog 1..200) | 4 |
| | qa | read / none | query, file, intent extraction, answer-mode list or table | 4, 5 |
| | writing | mixed / gateway | task draft, style formal, query or content | 14 |
| ug-knowledge → knowledge-agent | save-text | state-change / workflow | path, content, filename-hint; returns verified, outputFile, contentBytes | 8, 15 |
| | audio-transcription | read / none | path | 12 (optional) |
| ug-surveillance → security-monitor-agent | cameras | read / none | status 0..3, include-deleted true | 12a |
| | event-timeline | read / none | start-time, end-time, timezone, camera-id (repeatable), limit | 12a |
| | event-evidence | read / none | event-id (repeatable), evidence-type snapshot, purpose export_request, max-items, ttl-sec | 12a |

## Conditional capabilities and fallbacks

These are used only in the way the catalog documents. Where behaviour is not documented, the Skill does not assume it.

| Need | What the catalog says | How the Skill handles it |
| --- | --- | --- |
| Camera snapshots stored in the pack | event-evidence offers purpose export_request and ttl-sec; the return is described only as events and evidence, not as a saved NAS file | If a NAS file path is returned, it is copied and fingerprinted. Otherwise the reference and expiry are recorded, the letter says footage is preserved and available on request, and the user is told the links expire. |
| PDF or DOCX claim letter | writing returns output_file; the format is not documented | Text is saved with save-text. A writing output_file is listed with the format the result states. The user is told how to print or export to PDF. Never claimed as PDF otherwise. |
| Copy several files in one call | cpmv src is not repeatable; file-workflow batch-move documents actionType without its values | One cpmv copy per file, one prompt each. The exact count is announced and the slim pack offered. batch-move is not used. |
| Tag many files in one call | tag-add-file path is repeatable | One call with every path. |
| Receipts found by their text | search-picture ocr-contains and search-screen category ocr exist; matching rules for several values are not documented | One search per keyword, results combined and de-duplicated. |
| Photos by date range | search-picture start-time and end-time exist; whether they use capture or upload date is not documented | Results are checked against the EXIF capture date from meta before use. |
| Bank or card statement lines | extract has no statement schema | qa with intent extraction and answer-mode table, limited to named payee words. |
| Very large saved text | save-text accepts content or content-ref; how to obtain a content-ref is not documented | content is passed inline. Inventories over 150 rows are saved in parts with -part2 and so on. |
| Files changed since a date | find has date parameters whose basis (date-type) is not documented | find without dates, then filter by stat modification time. |
| Camera status values | cameras status is 0..3 with default 1; the meaning of each value is not documented | One call per value 0 to 3, with include-deleted true. |
| Event count | event-timeline limit default is 10 with no stated maximum and no paging | This Skill sets limit 200 as its own cap and splits the window when a query returns 200. |
| NAS timezone | no catalog action returns it | The timezone reported by the assistant runtime; otherwise ask once. |
| Room "before" photos | search-screen category scene with keyword exists; results for room words are not documented | If empty, the before gallery uses the affected items' inventory photos only. |
| Album items | create-album add-item format is not documented | Identifiers are passed exactly as the photo search returned them. |

## Deliberately not used

faces, face-detail, identity-resolve, vehicle-plates, vehicle-plate-detail and figure-albums (no identification of people or vehicles); event-timeline topic, identity-type and person-name; ug-filesystem del, rename, chtimes and cpmv type move; file-workflow batch-move and batch-del; tag-delete and tag-set.
