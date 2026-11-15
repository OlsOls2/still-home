---
name: home-inventory-claim-pack
description: Private home inventory and insurance claim pack built from the photos, receipts, bank statements, policy documents and camera events already stored on the NAS. Each item gets separate proof of ownership and proof of value, a dated verifiable integrity record, a month-by-month record of when it was photographed at home, and a quote-only check against the policy's limits. After a fire, flood or burglary, Room Recall rebuilds a room's contents from everyday home photos for the user to tick, and an insurer-ready pack is assembled. Renewal Watch compares this year's policy with last year's. Use when the user says things like "make a list of my valuables for insurance", "am I underinsured", "update my home inventory", "compare my new policy with last year's", "we were burgled last night, help me with the claim", "we've been flooded and the insurer wants a list" or "the fire took the living room, what was in it".
---

# Goal

This Skill helps a household prove what they owned, what it cost and that it was still at home, from data already on their NAS, before it is needed.

1. **Inventory mode**: per item, photos, **ownership proof**, **value proof**, a **proof baseline** (evidence fingerprinted on the day it is saved), a **Possession Timeline** (months seen at home in the last 12), a **Proof Score** with the three cheapest fixes and a quote-only **limits check**. **Renewal Watch** compares two policy years.
2. **Incident mode**, with or without an inventory: **Room Recall** rebuilds a lost room's contents from up to 6 ordinary home photos per room from the year before for the user to tick; a **theft** or **damage path** leads to an insurer-ready Claim Pack re-checked against the baseline.

Scope:

- Only files, photos, documents and camera events this user may read on the NAS.
- Nothing is invented: no item, brand, price, date, serial, place, policy term or replacement value. What is not found is reported and left blank.
- No face, identity or number-plate recognition. Photo positions are compared during the run and never saved or shown; only "at home", "elsewhere" or "place not recorded" is recorded.
- No contact with insurers, no sharing, no insurance advice. Policy terms are quoted with their clause; comparisons are arithmetic. Drafts for the insurer are the user's to send.
- Originals are never moved, renamed or modified. Data flows: [references/disclosures.md](references/disclosures.md).

References (read the one a step names before running it): [conversation.md](references/conversation.md) (every user-facing message), [inventory-record.md](references/inventory-record.md), [possession-timeline.md](references/possession-timeline.md), [room-recall.md](references/room-recall.md), [policy-check.md](references/policy-check.md), [incident-paths.md](references/incident-paths.md), [claim-pack-layout.md](references/claim-pack-layout.md), [capability-map.md](references/capability-map.md) (actions, approvals, fallbacks), [edge-cases.md](references/edge-cases.md), [validation.md](references/validation.md) (tests T1 to T22) and [changelog.md](references/changelog.md).

# Required input

Ask one question at a time with the likely answer pre-filled; never ask what the user already said.

- Inventory mode: categories (default "Valuables"; "Renter" and "Everything" offered), optional receipts and photo folders, the policy PDF (offered after the draft), and home place (confirmed once in Step 1).
- Incident mode: type and window (inferred, confirmed in one line), affected items, rooms, the theft or damage details template and the Claims folder (default Claims in the home folder). Use the NAS timezone from the assistant runtime; if none, ask once.
- Renewal Watch: two policy files (found by name, confirmed) and the renewal date (pre-filled from the quoted period).

Never ask for policy numbers, bank details, dates of birth, passwords or identity documents, and never write them into a file if volunteered.

# Generation-time capability evidence

- `ug-photo` → `photo-agent`
- `ug-filesystem` → `file-agent`
- `ug-filemgr` → `file-agent`
- `file-workflow` → `file-agent`
- `ug-document` → `document-agent`
- `ug-knowledge` → `knowledge-agent`
- `ug-surveillance` → `security-monitor-agent`

All 33 actions, parameters, approval types and the fallback for each undocumented behaviour are in [references/capability-map.md](references/capability-map.md) (catalog 2.0.0). Face, identity, plate, `timeline`, delete and move actions are not used.

# Orchestration

Rules for every step:

- Each step uses only the real result returned by the step before it. The parent writes real upstream values (paths, IDs, dates, confirmed rows, assembled text, fixed prompts from a named reference) into the instruction in place of the square-bracket descriptions, so the child expert needs no conversation context.
- When a step returns no results, say so and follow [references/edge-cases.md](references/edge-cases.md). Never widen the scope or window or substitute similar data without the user's yes.
- **Run budget**: 30 candidate photos per category, 60 item descriptions, 40 label reads, 400 value-evidence files, 40 receipt images, extract batches of 100, reconcile batches of 200; timeline 3 result pages and 4 vision checks per item; Room Recall 6 photos per room, 5 rooms. Work beyond a cap is listed as "not processed this run".
- **Resumable**: finished categories and rooms are tracked; a run stopped before Step 8 can be saved as home-inventory-draft-[YYYY-MM-DD] (one approval) and resumed from Step 0. Room Recall resumes at the next room.
- **Progress**: one line with real counts per read step. Statuses are words first, symbols after. **Approvals**: before any write batch, the sum ("1 folder + 7 copies + 4 documents = 12 taps") and one line per prompt; before each prompt "Approval [i] of [k] · [what]"; if the NAS asks for more, say so with the new total ([references/conversation.md](references/conversation.md)).
- Inventories live in [home folder]/HomeInventory. Documents go to document-agent extract; images to the photo-agent image read.

## Inventory mode

### Step 0. Home folder and previous inventory

`delegate --target file-agent --instruction 'Resolve the current user real home folder with get-user-dir and return its path and fileId. Use ls on the HomeInventory folder directly under it; if it exists, use find in it with pattern home-inventory-* and max-depth 1; if not, use find under the home folder with pattern home-inventory-* and max-depth 3. Return each match with path and modification time from stat, newest first. Read the newest full inventory and the newest draft, if any, with the cat action, paging with offset and length until each whole file is returned. Report whether HomeInventory exists. Change nothing. If there are no results, say so.'`

Keep the previous inventory, baseline, home-place answer and smart-album ID for a refresh.

### Step 1. Find item photos and label photos (search only)

`delegate --target photo-agent --instruction 'Run health for the photo domain and report whether AI indexing is ready. For each of these object words: [object words for the confirmed categories, from references/inventory-record.md], run search-classify with category file-image-recognition and the word as keyword, and search-picture with ai-object-name set to the word; also check object-albums for albums with those names. [If the user named a photo folder: use only search-picture with dir set to that folder.] If indexing is not ready or every search is empty, return that status and stop. Keep at most 30 photos per category, paging with page-size 100, and report truncated categories. Separately run search-picture with ocr-contains set to each of S/N, Serial, IMEI and Model, at most 40 photos, as label photos. For every photo run meta and return real ID, real path, category or label, file size, the EXIF capture date, camera model and GPS position if meta returns one, else the words place not recorded. Do not call vision-vlm or vision-ocr. Do not create albums or change any file. If there are no results, return an empty list and say so.'`

The parent groups photos of one category taken within 10 minutes, attaches label photos to the nearest group and marks the largest file as primary. Groups that Step 2 shows to be the same object on different dates become one item; the extra groups are dated sightings for the timeline, not proof files ([references/inventory-record.md](references/inventory-record.md)). **Home place**: round positions to 3 decimal places and ask once whether the cell shared by most item photos is home, naming a photo, never a position ([references/possession-timeline.md](references/possession-timeline.md)). Without positions the timeline counts by date. Index not ready: fallback delegations in [references/capability-map.md](references/capability-map.md). No item photos: error E1, stop.

### Step 2. Identify items and read labels

Once per category, with that category's groups only:

`delegate --target photo-agent --instruction 'For each group: [category name, groups with photo IDs and paths, and attached label photos from Step 1], call vision-vlm on the primary photo only with the prompt: Describe the main object in one line as item type, brand, model, colour. Give brand or model only if a logo or printed text is visible, otherwise write not visible. Say if the photo shows two different items. Say if a person is visible; do not describe or identify them. Call vision-ocr only on the attached label photos and return the text next to S/N, Serial, IMEI or Model. Return one record per group with all its photo IDs, the description, any serial, model number or IMEI with its photo ID, whether it may show two items and whether a person is visible. Mark missing fields not found. Do not guess brands or serials from context.'`

Serials are shown "read from photo, please check". An IMEI needs 15 digits and a valid Luhn check.

### Step 2b. Possession Timeline (read-only)

`delegate --target photo-agent --instruction 'For each item: [up to 12 items, each with its description and object word], run search-picture with ai-object-name set to the object word, start-time [first day of the month 11 months before this month, YYYY-MM-DD], end-time [today, YYYY-MM-DD], page-size 100, at most 3 pages. Run meta on every photo returned and return its real path, EXIF capture date and GPS position if present, else place not recorded. Call vision-vlm on the oldest and the newest photo with the prompt: Does this photo show the same object as this description: [item description]? Answer yes, no or unsure, then the object colour. If the answer is not yes, try the next photo inward, at most 2 extra calls per item. Return per item every path with date and position, and the answers. Change nothing. If there are no results for an item, say so.'`

The parent labels each photo at home, elsewhere or place not recorded, builds the month strip, the "Last photo date (camera)" and place cells and the re-photograph list, then discards the positions ([references/possession-timeline.md](references/possession-timeline.md)). Two items of one type are split only by brand or colour, with a caveat.

### Step 3. Find value evidence by content, not by file name

`delegate --target file-agent --instruction 'Search [receipts folder named by the user, or the home folder path from Step 0] recursively with find, type documents and then type image. If the user named a receipts folder, return every document and image in it whatever its name. Also return any document under the home folder whose name contains statement, invoice, receipt, order, valuation, policy, insurance or schedule. For each file return real path, type, size and modification time from stat, newest first, at most 300 files. Change nothing. If there are no results, return an empty list and say so.'`

`delegate --target photo-agent --instruction 'Find photographed receipts and order confirmations whatever their file names. Run search-picture once for each ocr-contains value: TOTAL, VAT, Receipt, Invoice, Order, Subtotal. Run search-screen with category ocr and keyword receipt, then keyword order, and search-screen with category screen and keyword order. [On a refresh with a saved smart album ID: also run album-detail with album-uuid set to that ID and get-type full, and include its photos.] Return each real photo ID and path once, with which search found it and its EXIF capture date from meta, at most 100 images. Change nothing. If there are no results, return an empty list and say so.'`

The parent unions both lists (at most 400 files) and separates statements and any policy (offered, never read without a yes). The text searches always run, so nothing depends on the smart album.

### Step 4. Extract purchase details

`delegate --target document-agent --instruction 'Run extract with schema receipt, query purchase details, max-files [number in this batch, at most 100], on these files: [receipt document paths from Step 3]. For each file return merchant, purchase date as YYYY-MM-DD, each line item, quantity, unit price, total, currency, order number and any serial number or IMEI printed on it, from document text only, leaving missing fields empty. List files that could not be read. Then run reconcile on the same files in batches of at most 200 to flag the same purchase appearing in more than one file.'`

For receipt images, screenshots and unreadable files (at most 40 per run):

`delegate --target photo-agent --instruction 'For each image: [image paths from Step 3 and unreadable files from Step 4], call vision-ocr and return the raw text. If it lacks a legible date or total, call vision-vlm on the image with the prompt: Read merchant, purchase date, each line item with price and currency, and order number exactly as printed; write not legible for anything you cannot read. Return the values per image and say which were legible.'`

For items still without a receipt, when statements were found:

`delegate --target document-agent --instruction 'Answer from these statement documents only: [statement paths from Step 3]. Use qa with intent extraction and answer-mode table. List every card or account payment dated on or before [first photo date of each item without value proof] whose payee contains any of these words: [item type, brand and shop words for those items]. Return date as YYYY-MM-DD, payee as printed, amount, currency, file and page. List nothing else. If none match, say no results.'`

A statement line stays Check ? until the user confirms it.

### Step 5. Policy check (optional, quote-only)

`delegate --target document-agent --instruction 'Answer from this policy document only: [policy path]. Use qa with answer-mode list. Quote word for word, each with its clause or page, or write not stated: [the 18 policy questions from references/policy-check.md, written out]. Do not interpret or advise.'`

Apply [references/policy-check.md](references/policy-check.md). After the draft, offer the specified-items list for the insurer (saved in Step 8 on a yes; never sent).

### Step 5b. Renewal Watch (when asked, or offered when two policy years are found)

`delegate --target document-agent --instruction 'Run reconcile with file [last year policy path] and file [this year policy path] and this query: For each of these terms quote the wording from each file with its clause, or write not stated: [the 18 policy questions from references/policy-check.md, written out]. Do not interpret or advise.'`

No per-term quotes: run Step 5 on each file and compare in the parent. Re-run the limits check against the inventory, confirm the renewal date and suggest a refresh the week before ([references/policy-check.md](references/policy-check.md)). Saving is one Step 8 approval.

### Step 6. Match, score and present the draft

Apply the record, timeline and policy rules. Show exceptions first ("all ok" accepts the draft), then the summary and policy lines; on a refresh add "not seen this run", "bought since last time" and "Since last inventory". waiting_user until confirmed.

### Step 7. Proof baseline (read-only)

`delegate --target file-agent --instruction 'For each of these confirmed evidence files: [confirmed photo, receipt, screenshot and statement paths], run stat and sha256sum. Return path, size, modification time and SHA-256 for each, and list any file that could not be read. Change nothing.'`

The baseline date is today (YYYY-MM-DD).

### Step 8. Save (requires approval)

Say first who on the NAS may see the album and tag (pending NAS validation) and offer "file only": the folder and the inventory file, no tag or album. Announce one line per prompt: up to 6 on a first run, 2 or 3 on a refresh. On "file only", run only the mkdir part of the next delegation and no album delegation.

`delegate --target file-agent --instruction 'If HomeInventory does not exist under [home folder path], create it with mkdir and parents true. Look up the tag insured-item with tag-get-by-name. If it does not exist, create it with tag-add using tag-id insured-item, then run tag-get-by-name insured-item again and use the tag id it returns. Add the tag with one tag-add-file call listing each of these confirmed paths as a repeated path value, and no other paths: [confirmed evidence paths]. Report the folder path, tag id, each path tagged and each failure.'`

`delegate --target photo-agent --instruction 'Run albums with keyword [Home Inventory, or Home Inventory YYYY when the user chose a dated album on a refresh]. If no album has exactly that name, call create-album with that album-name and one add-item for each of these confirmed photos: [confirmed photo IDs], and return its real album_uuid and status. If one exists, do not change it; return its album_uuid and say it exists.'`

Only if the user accepted the receipts album:

`delegate --target photo-agent --instruction 'Run albums with keyword Receipts to file and album-type condition. If no album has exactly that name, call create-album-condition with album-name Receipts to file and ocr-contains TOTAL, and return its real album_uuid and status. If one exists, change nothing and return its album_uuid.'`

`delegate --target knowledge-agent --instruction 'Save this text as Markdown with save-text, path [HomeInventory folder path], filename-hint [home-inventory-YYYY-MM-DD, with -2 if that date exists; or specified-items-request-YYYY-MM-DD; or renewal-check-YYYY-MM-DD; or home-inventory-summary-YYYY-MM-DD]: [complete text assembled by the parent]. Return the real outputFile, contentBytes and verified=true.'`

`delegate --target file-agent --instruction 'Run sha256sum on [inventory outputFile from knowledge-agent] and return the value. Change nothing.'`

Finish with the inventory-saved template: the steps to email the inventory file to yourself, or a one-page printable summary (one more approval, on a yes), and the renewal nudge. The Skill cannot send email or write outside the NAS.

## Incident mode

### Step 9. Confirm the incident and load the inventory

Infer type and window and confirm both in one line; the loss type picks the opening message. Then:

`delegate --target file-agent --instruction 'Resolve the home folder with get-user-dir. Use find in its HomeInventory folder with pattern home-inventory-* and max-depth 1, or if that folder does not exist, under the home folder with max-depth 3. Pick the newest full inventory by stat modification time and read it whole with the cat action, paging with offset and length. Return its path, its full text and its SHA-256 from sha256sum. If no inventory exists, look up the tag insured-item with tag-get-by-name and list its files with tag-filter using the returned tag id. Also run find under the home folder with type documents, max-depth 4 and limit 20 for each pattern *policy*, *insurance* and *schedule*, and return path and modification time. If there are no results, say so.'`

Send this path's first-hours checklist (with the policy deadline as a date when quoted), "To block now" for any confirmed IMEI, the item picker by category and the details template. With an inventory, show the first and last 8 characters of its fingerprint and ask once whether it matches the user's emailed copy. Without one: error E3, then Step 10. A found policy is offered by name (Step 5 on a yes); never ask for a file name first.

### Step 10. Targeted proof search (no inventory, or items not in it)

For up to 10 named items per batch:

`delegate --target photo-agent --instruction 'For each item: [item names and object words, with brand or product names mapped to object words such as headphones or tablet], run search-classify with category file-image-recognition and the object word as keyword, and search-picture with ai-object-name set to the object word, end-time [incident start as YYYY-MM-DD], page 1 and page-size 100. Keep at most 10 photos per item with EXIF capture date and GPS position if present from meta. Call vision-vlm only on the newest photo per item with the prompt: Does this photo show [item]? Answer yes, no or unsure, then item type, brand and model if printed. Say if a person is visible; do not describe or identify them. Run search-picture with ocr-contains set to S/N, Serial and IMEI and call vision-ocr on hits taken within 10 minutes of an item photo. Run search-picture with ocr-contains set to each item word and to TOTAL, and return images that look like receipts. Return per item: photo IDs, paths, capture dates, positions, the answer, serials and receipt image paths. If there are no results for an item, say so.'`

`delegate --target file-agent --instruction 'Under [home folder path], use find with type documents and patterns containing each of these words: [item, brand and shop words], plus every document whose name contains receipt, invoice, order or statement, at most 100 files. Return real path, size and modification time. Change nothing. If there are no results, say so.'`

Drop photos taken after the incident start. Run the Step 4 delegations on these files and match with [references/inventory-record.md](references/inventory-record.md). Then run the Step 2b delegation for these items with the window ending in the incident month and end-time the incident start, so every claimed item gets its seen-at-home line, with or without an inventory.

### Step 10b. Room Recall (offered after a fire, flood or burglary; read-only)

Ask which rooms (default: those already named), state the cap and ask whether to use or skip photos with people, then per room ([references/room-recall.md](references/room-recall.md)):

`delegate --target photo-agent --instruction 'Find photos of the [room word] taken from [incident start minus 12 months, YYYY-MM-DD] to [incident start, YYYY-MM-DD]. Run search-screen with category scene, keyword [room word], page 1 and page-size 100; if that is empty, run search-classify with category file-image-recognition, keyword [room word], page 1 and page-size 100. If both are empty or return only categories, run search-picture with ai-object-name set to each of [the everyday objects for this room from references/room-recall.md], the same start-time and end-time, page 1 and page-size 100, and keep photos returned for at least 2 of them. [If the user named a folder instead: run search-picture with dir set to that folder and the same start-time and end-time.] Run meta on at most 100 results and return real path, EXIF capture date and GPS position if present, else place not recorded. Do not call vision models. Change nothing. If there are no results, say so.'`

The parent keeps at most 6 photos taken at home before the incident, newest first across different months, then:

`delegate --target photo-agent --instruction 'For each of these photos: [up to 6 kept paths], call vision-vlm with the prompt: [the Room Recall object prompt from references/room-recall.md, written out]. Return per photo the object lines and whether a person is visible. Change nothing.'`

Burglary: the same two delegations read the "after" photos (from the incident start to today, those the user confirms). The parent merges and matches objects and shows ✓ on your inventory, + not on your inventory, ? unsure, or "was there before, not in your after photo". Only ticked items go on, through Step 10; nothing unticked is written. Photos showing a person only date items and stay out of the pack; on "skip" they are dropped as soon as the image check reports a person.

### Step 11. Re-verify against the proof baseline (read-only)

`delegate --target file-agent --instruction 'For each of these evidence files: [evidence paths for the affected items], run stat and sha256sum and return path, size, modification time and SHA-256. Report any file that no longer exists. Change nothing.'`

Same SHA-256 as the baseline is "unchanged since [baseline date]", different is "changed since inventory" (kept, flagged), none is "found during this claim". For claimed items from the inventory, also run the Step 2b delegation with the window ending in the incident month and end-time the incident start, so the seen-at-home line covers the 12 months before the loss.

### Step 12a. Theft path: camera timeline

`delegate --target security-monitor-agent --instruction 'Run cameras once for each status value 0, 1, 2 and 3 with include-deleted true. Return each camera_id, name and status. If there are no cameras, say so.'`

No cameras set up: say so once (E4a) and leave footage out. Otherwise ask "all cameras, or choose?", then:

`delegate --target security-monitor-agent --instruction 'Run event-timeline with start-time [confirmed start with offset], end-time [confirmed end with offset], timezone [confirmed timezone], limit 200, [camera-id repeated for each chosen camera, or no camera filter if the user chose all], with no topic, identity-type or person-name. If the window crosses a daylight saving change, run one query per side. If a query returns 200 events, say there may be more. For each event return event ID, time with timezone, camera, event type and a short summary, replacing any person name or face label with the word person. Do not fetch evidence yet. If there are no results, say so and return an empty list.'`

Split the window if a query returns 200. For the events the user picks:

`delegate --target security-monitor-agent --instruction 'Call event-evidence once with event-id repeated for each of these events: [chosen event IDs], evidence-type snapshot, purpose export_request, max-items 2, ttl-sec 86400. For each event return a NAS file path if one was saved, otherwise the evidence reference and its expiry time. Do not identify people, faces or vehicle plates.'`

NAS files are copied in Step 15; with references only, the letter says footage is preserved and available on request, and the user is told the links expire.

### Step 12b. Damage path: damage photos, before gallery, extra costs

`delegate --target photo-agent --instruction 'Run search-picture with start-time [incident start as YYYY-MM-DD], end-time [today as YYYY-MM-DD], page 1 and page-size 100, at most 60 photos, as candidate damage photos. Run search-picture with ocr-contains TOTAL, the same start-time, page 1 and page-size 100, as candidate receipt photos. Run search-screen with category scene, page 1, page-size 100 and each room word as keyword: [rooms affected], keeping at most 10 photos per room taken before [incident start], as the before gallery. For every photo, at most 100, return real ID, path and EXIF capture date from meta. Do not call vision models. Change nothing. If there are no results, say so.'`

`delegate --target file-agent --instruction 'Under [receipts folder or home folder path], use find with type documents and then type image, keeping only files whose stat modification time is on or after [incident start]. Return real path, size and modification time, at most 50 files. Change nothing. If there are no results, say so.'`

The parent groups damage candidates into sessions (a 30-minute gap starts a new one) for the user to pick by number, runs the Step 4 delegations on receipt candidates and keeps lines dated on or after the start as emergency costs. Voice notes: the optional transcription delegation is in [references/incident-paths.md](references/incident-paths.md).

### Step 13. Confirm the claim contents

Build the schedule of loss and item blocks ([references/claim-pack-layout.md](references/claim-pack-layout.md)). Show decisions first (proof checks, a whole bank statement as evidence, possible matches), then the cover summary. The pack defaults to slim; Step 15 offers full.

### Step 14. Draft the letter

Say first: "Your NAS may ask once to save a draft of the letter." Count it if it appears.

`delegate --target document-agent --instruction 'Use writing with task draft and style formal to draft an insurance claim letter in [conversation language], in the first person as the policyholder, using only these confirmed facts: [cover summary, schedule of loss, circumstances or damage record with not given for unanswered fields, item blocks with user-confirmed serials only, exhibits with file names, camera summary or the words footage preserved and available on request, extra costs]. Order: summary box; schedule of loss; name, address and policy number marked you add; incident details; circumstances or damage record; item blocks; extra costs; enclosed evidence by exhibit; a sentence that a verifiable integrity record of every file is enclosed; signature space. Add no facts, estimates or conclusions about cause or liability. Return the draft text and, if a file was saved, its real output_file path and format.'`

Show only the free-text paragraph for a one-word review ("ok"). On waiting_approval, explain that approving saves a draft file and declining keeps text only. Name a file PDF or DOCX only if the result says so.

### Step 15. Build the Claim Pack (requires approval)

Announce the sum: 1 folder + N copies + S documents, plus 1 per name clash (two evidence files with the same name), and about how long it takes; the full-pack count is the alternative. Before each prompt: "Approval [i] of [k] · [what]". Originals stay where they are.

`delegate --target file-agent --instruction 'Create [Claims folder path]/Claim-[incident start date YYYY-MM-DD]/evidence with mkdir and parents true. Copy, never move, each of these files into that evidence folder with cpmv type copy and overwrite false, one file per call: [evidence paths in exhibit order, plus camera snapshot paths from Step 12a]. For each file marked name clash: [exhibit numbers whose file name repeats an earlier one], first create evidence/[exhibit number] with mkdir and copy that file into it instead. After each copy run sha256sum on the copy. Return for every file its exhibit number, new path, original path, size, original modification time, original SHA-256 from this list [SHA-256 values from Step 11], copy SHA-256 and whether they match. Report a failed copy or mismatch as a failed row and continue.'`

`delegate --target knowledge-agent --instruction 'In [Claim folder path] save these Markdown files with save-text, one call each, using these filename-hints: 01-claim-letter with [cover summary, schedule of loss and approved letter]; 02-evidence-index with [reader index and integrity record assembled by the parent from the file-agent results]; 03-incident-timeline with [chosen camera events without names] or 03-damage-record with [damage record, damage photos, before gallery, fitted items and extra costs]; and for theft only 04-police-serial-list with [confirmed serials]. Return each real outputFile and verified=true.'`

`delegate --target file-agent --instruction 'Run sha256sum on [02-evidence-index outputFile] and return the value.'`

Finish with the claim-pack-ready template: folder, totals, copies verified, the insurer's required documents ticked against the pack, blanks to fill, the notification date, footage status, and that nothing was sent to anyone.

# Completion and failure

- **completed**: use only the returned business result, show it when it changes what happens next, and pass it on.
- **waiting_user**: a decision is needed (home place, window, items, ticks, matches, albums, sessions). Ask one question; pause dependent steps.
- **waiting_approval**: a folder, tag, album, copy, draft or save awaits the platform prompt. Say what will change and wait; never retry a write until the outcome is known.
- **cancelled**: stop dependent steps, report what was done, leave earlier results untouched.
- **failed**: report the expert's reason in plain words. Retry read steps once. Never retry a write automatically; report which items succeeded and which did not.

Partial results are kept and reported ("2 of 3 rooms recalled"), never presented as complete. Complete means a verified saved inventory with its baseline, a Renewal Watch comparison, or a Claim folder with copied evidence, letter, index and timeline or damage record. Saved paths and SHA-256 values come only from completed results.

# Setup, removal and version

- **Setup**: nothing to install; needs UGOS photo AI indexing and the document agent. Cameras and photo place data are optional.
- **Removal**: delete the Skill; optionally the insured-item tag and the two albums. Saved inventories and Claim folders stay.
- **Version 2.2.2**: the T14 study test photos now agree with the T9 burglary, and status words come before symbols in the matching rules; no step changed. 2.2.1: seen-at-home line in every claimed item, the weakest proof said plainly, repeat photos of one object kept as one item, a fallback if the receipts album keyword is rejected; 2.2.0 added name clashes, search caps, words before symbols and the approval tally ([references/changelog.md](references/changelog.md)).
