---
name: home-inventory-claim-pack
description: Private home inventory and insurance claim pack built from the photos, receipts, bank statements, policy documents and camera events already stored on the NAS. Each item gets separate proof of ownership and proof of value, a dated verifiable integrity record made before any loss, a last-photographed date and a quote-only check against the policy's limits; after a burglary, flood or fire it assembles an insurer-ready pack. Use when the user says things like "make a list of my valuables for insurance", "what proof do I have that I owned my laptop", "am I underinsured", "am I covered for my bike", "update my home inventory", "we were burgled last night, help me with the claim" or "we've been flooded and the insurer wants a list of everything".
---

# Goal

Burgled or flooded? Your proof is already on your NAS. This Skill helps a household prove what they owned, what it cost and that it was still at home, using only data already on their NAS, and keeps that proof ready before it is needed.

1. **Inventory mode** builds or refreshes a Home Inventory. Each item gets its photos, last-photographed date, **ownership proof** (photos, serial label, box) and **value proof** (receipt, order confirmation, or a statement line the user confirms). Every evidence file is fingerprinted the day the inventory is saved (the **proof baseline**). The summary gives a **Proof Score** with the three cheapest actions to raise it, a burglary-drill line, items to re-photograph and, with the user's policy, a quote-only **limits check** (sum insured, single-item, valuables, specified items).
2. **Incident mode** works with or without a saved inventory. A **theft path** (crime reference, circumstances, first-hours checklist, camera timeline and snapshots) or a **damage path** (damage photos, "before" gallery, emergency-cost receipts, no camera section) leads to an insurer-ready Claim Pack. Each evidence file is re-checked against its baseline ("unchanged since [date]").

Scope:

- Only files, photos, documents and camera events this user may read on the NAS are used. Emailed receipts must first be saved to a NAS folder; the Skill does not read mailboxes.
- Nothing is invented: no item, price, date, serial, policy term or replacement value. Anything not found in a real file or event is reported as not found and left blank.
- No face, person or number-plate recognition. Camera events only show that something happened and when; snapshots are kept as recorded and the user chooses them.
- No contact with insurers, no claim submission, no sharing, no insurance advice. Policy terms are quoted with their clause; comparisons are arithmetic on quoted figures.
- Originals are never moved, renamed or modified. The Skill uploads nothing; model data flows are in [references/disclosures.md](references/disclosures.md).

References:

- [references/conversation.md](references/conversation.md): exact wording for every user-facing message. Word every message from it.
- [references/inventory-record.md](references/inventory-record.md): category words, fields, saved tables, matching, Proof Score, drill, last-seen rule, refresh.
- [references/policy-check.md](references/policy-check.md): policy questions, quote-only comparisons, underinsurance wording.
- [references/incident-paths.md](references/incident-paths.md): incident windows, theft and damage paths, checklists, no-inventory search.
- [references/claim-pack-layout.md](references/claim-pack-layout.md): pack files, cover summary, item blocks, evidence index, serial list, slim and full packs.
- [references/capability-map.md](references/capability-map.md): every action and parameter used, approval types, conditionals and fallbacks.
- [references/edge-cases.md](references/edge-cases.md): empty, partial and ambiguous results.
- [references/validation.md](references/validation.md): synthetic tests and pass criteria.
- [references/changelog.md](references/changelog.md): version history.

# Required input

Ask one question at a time with defaults pre-filled, and never ask what the user's message already answered.

Inventory mode, one opening question:

- Categories. Default preset "Valuables": electronics, jewellery and watches, bicycles, musical instruments, cameras and lenses, large appliances. "Renter" and "Everything" presets are offered, not asked.
- A receipts folder if the user knows one; default is the home folder. Optional: a photo folder to use instead of the whole library.
- The policy PDF is offered after the draft, or found by name in Step 3, unless the user already gave it.

Incident mode:

- Type and window are inferred from the first message and confirmed in one line ([references/incident-paths.md](references/incident-paths.md)). Use the NAS timezone reported by the assistant runtime; if none, ask once.
- Affected items: picked by number from the saved inventory, or named by the user.
- Theft only: the crime reference number, optional, asked once.
- The Claims folder; default Claims in the home folder.

Never ask for policy numbers, bank details, dates of birth, passwords or identity documents. If volunteered, do not write them into any file.

# Generation-time capability evidence

- `ug-photo` → `photo-agent`
- `ug-filesystem` → `file-agent`
- `ug-filemgr` → `file-agent`
- `file-workflow` → `file-agent`
- `ug-document` → `document-agent`
- `ug-knowledge` → `knowledge-agent`
- `ug-surveillance` → `security-monitor-agent`

Actions used (catalog 2.0.0; parameters, approval types and conditionals in [references/capability-map.md](references/capability-map.md)):

- `ug-photo`: health, object-albums, search-classify, search-picture (ai-object-name, dir, ocr-contains, start-time, end-time), search-screen (screen, ocr, scene), meta, vision-vlm, vision-ocr, albums, create-album.
- `file-workflow`: get-user-dir. `ug-filesystem`: find, ls, stat, the `cat` action, sha256sum, mkdir (parents), cpmv (type copy, overwrite false).
- `ug-filemgr`: tag-get-by-name, tag-add, tag-add-file (repeatable path), tag-filter.
- `ug-document`: extract (schema receipt), reconcile, qa, writing (task draft).
- `ug-knowledge`: save-text, audio-transcription (optional).
- `ug-surveillance`: cameras (status, include-deleted), event-timeline, event-evidence (purpose export_request, snapshot, ttl-sec). Face, identity and plate actions are not used.

# Orchestration

Rules for every step:

- Each step uses only the real result returned by the step before it. The parent writes real upstream values (paths, IDs, dates, confirmed rows, assembled text) into the instruction in place of the square-bracket descriptions, so the child expert needs no conversation context and never needs to read this Skill's references.
- When a step returns no results, say so plainly and follow [references/edge-cases.md](references/edge-cases.md). Never widen the scope, change the window or substitute similar data without the user's yes.
- **Run budget** per run: 30 candidate photos per category, 60 item descriptions (one per group), 40 label reads, 400 value-evidence files, 40 receipt images, extract batches of 100 files, reconcile batches of 200. One category per Step 2 call. Work beyond a cap is listed as "not processed this run".
- **Resumable**: the parent tracks finished categories. If a run stops before Step 8, offer to save the partial draft as home-inventory-draft-[YYYY-MM-DD] in HomeInventory (one approval); Step 0 offers to resume it.
- **Progress**: one line with real counts after each completed read step. No percentages or time estimates.
- **Approvals**: before any write, state what changes and how many prompts to expect; keep a running tally.
- **Fixed location**: inventories are saved in [home folder]/HomeInventory.
- **Routing**: PDF and office documents go to document-agent extract; images (JPG, PNG, HEIC) go to the photo-agent image read.

## Inventory mode

### Step 0. Home folder and previous inventory

`delegate --target file-agent --instruction 'Resolve the current user real home folder with get-user-dir and return its path and fileId. Use ls on the HomeInventory folder directly under it; if it exists, use find in it with pattern home-inventory-* and max-depth 1; if not, use find under the home folder with pattern home-inventory-* and max-depth 3 to locate inventories saved by older versions. Return each match with path and modification time from stat, newest first. Read the newest full inventory and the newest draft, if any, with the cat action, paging with offset and length until each whole file is returned. Report whether HomeInventory exists. Change nothing. If there are no results, say so.'`

Keep the previous inventory and its baseline for the refresh diff. If only a draft exists, offer to resume it.

### Step 1. Find item photos and label photos (search only)

`delegate --target photo-agent --instruction 'Run health for the photo domain and report whether AI indexing is ready. For each of these object words: [object words for the confirmed categories, from the category list in references/inventory-record.md], run search-classify with category file-image-recognition and the word as keyword, and search-picture with ai-object-name set to the word; also check object-albums for albums with those names. [If the user named a photo folder: use only search-picture with dir set to that folder.] If indexing is not ready or every search is empty, use search-picture with dir [home folder path from Step 0]. Keep at most 30 photos per category, paging with page-size 100, and report truncated categories. Separately run search-picture with ocr-contains set to each of S/N, Serial, IMEI and Model, at most 40 photos, as label photos. For every photo return real ID, real path, category or label, file size, and the EXIF capture date and camera model from meta. Do not call vision-vlm or vision-ocr. Do not create albums or change any file. If there are no results, return an empty list and say so.'`

The parent groups photos of the same category taken within 10 minutes of each other, attaches each label photo to the group nearest in capture time (within 10 minutes, else it stays unattached and is shown to the user), and marks the largest file in each group as primary. If no item photos are found, use error E1 and stop.

### Step 2. Identify items and read labels

Once per category, with that category's groups only:

`delegate --target photo-agent --instruction 'For each group: [category name, groups with photo IDs and paths, and attached label photos from Step 1], call vision-vlm on the primary photo only with the prompt: Describe the main object in one line as item type, brand, model, colour. Give brand or model only if a logo or printed text is visible, otherwise write not visible. Say if the photo shows two different items. Call vision-ocr only on the attached label photos and return the text next to S/N, Serial, IMEI or Model. Return one record per group with all its photo IDs, the description, any serial, model number or IMEI with its photo ID, and whether it may show two items. Mark missing fields not found. Do not guess brands or serials from context.'`

Serials are shown "read from photo, please check". An IMEI needs 15 digits and a valid Luhn check.

### Step 3. Find value evidence by content, not by file name

`delegate --target file-agent --instruction 'Search [receipts folder named by the user, or the home folder path from Step 0] recursively with find, type documents and then type image. If the user named a receipts folder, return every document and image in it whatever its name. Also return any document under the home folder whose name contains statement, invoice, receipt, order, valuation or policy. For each file return real path, type, size and modification time from stat, newest first, at most 300 files. Change nothing. If there are no results, return an empty list and say so.'`

`delegate --target photo-agent --instruction 'Find photographed receipts and order confirmations whatever their file names. Run search-picture once for each ocr-contains value: TOTAL, VAT, Receipt, Invoice, Order, Subtotal. Run search-screen with category ocr and keyword receipt, then keyword order, and search-screen with category screen and keyword order. Return each real photo ID and path once, with which search found it and its EXIF capture date from meta, at most 100 images. Change nothing. If there are no results, return an empty list and say so.'`

The parent unions both lists, removes duplicate paths, keeps at most 400 files, and separates statements and any policy document (by name) from receipts. A policy found here is offered to the user, never read without their yes.

### Step 4. Extract purchase details

`delegate --target document-agent --instruction 'Run extract with schema receipt, query purchase details, max-files [number in this batch, at most 100], on these files: [receipt document paths from Step 3]. For each file return merchant, purchase date as YYYY-MM-DD, each line item, quantity, unit price, total, currency, order number and any serial number or IMEI printed on it, from document text only, leaving missing fields empty. List files that could not be read. Then run reconcile on the same files in batches of at most 200 to flag the same purchase appearing in more than one file.'`

For receipt images, screenshots and unreadable files (at most 40 per run):

`delegate --target photo-agent --instruction 'For each image: [image paths from Step 3 and unreadable files from Step 4], call vision-ocr and return the raw text. If it lacks a legible date or total, call vision-vlm on the image with the prompt: Read merchant, purchase date, each line item with price and currency, and order number exactly as printed; write not legible for anything you cannot read. Return the values per image and say which were legible.'`

For items still without a receipt, when statements were found:

`delegate --target document-agent --instruction 'Answer from these statement documents only: [statement paths from Step 3]. Use qa with intent extraction and answer-mode table. List every card or account payment dated on or before [first photo date of each item without value proof] whose payee contains any of these words: [item type, brand and shop words for those items]. Return date as YYYY-MM-DD, payee as printed, amount, currency, file and page. List nothing else. If none match, say no results.'`

A statement line is a possible value proof (? Check) until the user confirms it.

### Step 5. Policy check (optional, quote-only)

When the user gives or accepts a policy document:

`delegate --target document-agent --instruction 'Answer from this policy document only: [policy path]. Use qa with answer-mode list. Quote word for word, each with its clause or page: contents sum insured; single article or single item limit; total limit for valuables or high-risk items and what counts as valuables; the rule for specified items and every specified item in the schedule with its amount; any bicycle, outbuilding or away-from-home limit; basis of settlement such as new for old or indemnity; the underinsurance or average condition; contents excess; time limit for notifying a claim; theft conditions such as a crime reference number or forced entry; proof of ownership requirements. If a term is not stated, write not stated. Do not interpret or advise.'`

### Step 6. Match, score and present the draft

Apply [references/inventory-record.md](references/inventory-record.md) (exclusions, matching, Proof Score, drill, last seen) and [references/policy-check.md](references/policy-check.md). Present exceptions first with the draft-review template: proof to confirm, serials to check, possible double items, items without value proof. Then the summary and policy lines; full table on request. On a refresh, mark missing items "not seen this run" and list in-category receipts without a photo as new purchases to photograph. waiting_user until the user confirms, corrects or removes rows; unresolved ? Check rows may be saved as they are.

### Step 7. Proof baseline (read-only)

`delegate --target file-agent --instruction 'For each of these confirmed evidence files: [confirmed photo, receipt, screenshot and statement paths], run stat and sha256sum. Return path, size, modification time and SHA-256 for each, and list any file that could not be read. Change nothing.'`

The baseline date is today (YYYY-MM-DD).

### Step 8. Save (requires approval)

Announce the changes and the prompt count (up to 5 on a first run).

`delegate --target file-agent --instruction 'If HomeInventory does not exist under [home folder path], create it with mkdir and parents true. Look up the tag insured-item with tag-get-by-name. If it does not exist, create it with tag-add using tag-id insured-item, then run tag-get-by-name insured-item again and use the tag id it returns. Add the tag with one tag-add-file call listing each of these confirmed paths as a repeated path value, and no other paths: [confirmed evidence paths]. Report the folder path, tag id, each path tagged and each failure.'`

`delegate --target photo-agent --instruction 'Run albums with keyword Home Inventory. If no album has exactly that name, call create-album with album-name Home Inventory and one add-item for each of these confirmed photos: [confirmed photo IDs], and return its real album_uuid and status. If one exists, do not change it; return its album_uuid and say it exists.'`

If the album exists, ask whether to create "Home Inventory [YYYY-MM-DD]" instead.

`delegate --target knowledge-agent --instruction 'Save this Home Inventory as Markdown with save-text, path [HomeInventory folder path], filename-hint home-inventory-[YYYY-MM-DD, with -2 if Step 0 found one with that date]: [complete inventory text assembled by the parent: items table, integrity baseline table and summary]. Return the real outputFile, contentBytes and verified=true.'`

Finish with the inventory-saved template, including the reminder to keep a copy away from home.

## Incident mode

### Step 9. Confirm the incident and load the inventory

Infer type and window, confirm both in one line, and send the first-hours checklist ([references/incident-paths.md](references/incident-paths.md)). Then:

`delegate --target file-agent --instruction 'Resolve the home folder with get-user-dir. Use find in its HomeInventory folder with pattern home-inventory-* and max-depth 1, or if that folder does not exist, under the home folder with max-depth 3. Pick the newest full inventory by stat modification time and read it whole with the cat action, paging with offset and length. Return its path and full text. If none exists, look up the tag insured-item with tag-get-by-name and list its files with tag-filter using the returned tag id. If there are no results, say so.'`

With an inventory, show the numbered item picker. Without one, use error E3 and go to Step 10.

### Step 10. Targeted proof search (no inventory, or items not in it)

For at most 10 named items:

`delegate --target photo-agent --instruction 'For each item: [item names and type words], run search-classify with category file-image-recognition and the item word as keyword, and search-picture with ai-object-name set to the item word and end-time [incident start as YYYY-MM-DD]. Keep at most 10 photos per item with their EXIF capture dates from meta. Call vision-vlm only on the newest photo per item with the prompt: Does this photo show [item]? Answer yes, no or unsure, then item type, brand and model if printed. Run search-picture with ocr-contains set to S/N, Serial and IMEI and call vision-ocr on hits taken within 10 minutes of an item photo. Run search-picture with ocr-contains set to each item word and to TOTAL, and return images that look like receipts. Return per item: photo IDs, paths, capture dates, the answer, serials and receipt image paths. If there are no results for an item, say so.'`

`delegate --target file-agent --instruction 'Under [home folder path], use find with type documents and patterns containing each of these words: [item, brand and shop words], plus every document whose name contains receipt, invoice, order or statement, at most 100 files. Return real path, size and modification time. Change nothing. If there are no results, say so.'`

Drop photos whose capture date is after the incident start. Run the Step 4 delegations on these files only and match with [references/inventory-record.md](references/inventory-record.md).

### Step 11. Re-verify against the proof baseline (read-only)

`delegate --target file-agent --instruction 'For each of these evidence files: [evidence paths for the affected items], run stat and sha256sum and return path, size, modification time and SHA-256. Report any file that no longer exists. Change nothing.'`

Same SHA-256 as the baseline is "unchanged since [baseline date]"; different is "changed since inventory"; no baseline is "found during this claim". A changed file is kept but flagged, never shown as unchanged.

### Step 12a. Theft path: camera timeline

`delegate --target security-monitor-agent --instruction 'Run cameras once for each status value 0, 1, 2 and 3 with include-deleted true, so offline, unplugged and removed cameras are included. Return each camera_id, name and status. If there are no cameras, say so.'`

Ask "all cameras, or choose?" so the user can leave out indoor cameras. Then:

`delegate --target security-monitor-agent --instruction 'Run event-timeline with start-time [confirmed start with offset], end-time [confirmed end with offset], timezone [confirmed timezone], limit 200, [camera-id repeated for each chosen camera, or no camera filter if the user chose all], with no topic, identity-type or person-name. If the window crosses a daylight saving change, run one query per side. If a query returns 200 events, say there may be more. For each event return event ID, time with timezone, camera, event type and a short summary, replacing any person name or face label with the word person. Do not fetch evidence yet. If there are no results, say so and return an empty list.'`

If a query returns 200, split the window. Strip any remaining names. The user picks events to include and household comings and goings to leave out. For those:

`delegate --target security-monitor-agent --instruction 'Call event-evidence once with event-id repeated for each of these events: [chosen event IDs], evidence-type snapshot, purpose export_request, max-items 2, ttl-sec 86400. For each event return a NAS file path if one was saved, otherwise the evidence reference and its expiry time. Do not identify people, faces or vehicle plates.'`

Returned NAS files are copied into the pack in Step 15. With references only, the letter says footage is preserved and available on request, and the user is told the links expire. Clips only if the user asks.

### Step 12b. Damage path: damage photos, before gallery, extra costs

No camera step unless the user asks.

`delegate --target photo-agent --instruction 'Run search-picture with start-time [incident start as YYYY-MM-DD] and end-time [today as YYYY-MM-DD], at most 60 photos, as candidate damage photos. Run search-picture with ocr-contains TOTAL and the same start-time, as candidate receipt photos. Run search-screen with category scene and each room word as keyword: [rooms affected], keeping at most 10 photos per room taken before [incident start], as the before gallery. For every photo return real ID, path and EXIF capture date from meta. Do not call vision models. Change nothing. If there are no results, say so.'`

`delegate --target file-agent --instruction 'Under [receipts folder or home folder path], use find with type documents and then type image, keeping only files whose stat modification time is on or after [incident start]. Return real path, size and modification time, at most 50 files. Change nothing. If there are no results, say so.'`

The user confirms the damage and before photos. Run the Step 4 delegations on the receipt candidates and keep lines dated on or after the incident start as emergency costs (drying, repairs, hire, temporary accommodation, essentials); here they are exempt from the services exclusion.

Optional, either path, when the user gives a voice note: `delegate --target knowledge-agent --instruction 'Transcribe this voice note with audio-transcription: [voice note path]. Return the transcript text only. If it cannot be read, say so.'` Use only the words the user approves.

### Step 13. Confirm the claim contents

Build each item block ([references/claim-pack-layout.md](references/claim-pack-layout.md)): ownership and value proof, purchase price from the receipt, blank replacement cost, age, last photographed before the loss, baseline status, specified-item status. Show decisions first, then the cover summary. Ask: slim pack (one photo and one value proof per item) or full? waiting_user.

### Step 14. Draft the letter

`delegate --target document-agent --instruction 'Use writing with task draft and style formal to draft an insurance claim letter in [conversation language], using only these confirmed facts: [cover summary, theft circumstances or damage record, item blocks with user-confirmed serials only, exhibit list, camera summary or the words footage preserved and available on request, extra costs]. Order: claim summary box; blank lines for policyholder name, address and policy number; incident details; [circumstances or damage record]; item blocks; extra costs if any; enclosed evidence by exhibit number; a sentence that a verifiable integrity record of every file is enclosed; closing and signature space. Leave unknown fields blank. Add no facts, estimates or conclusions about cause or liability. Return the draft text and, if a file was saved, its real output_file path and format.'`

If writing returns waiting_approval, explain that approving saves a draft file and declining keeps text only. Apply the user's edits. Never call a returned file PDF or DOCX unless the result says so.

### Step 15. Build the Claim Pack (requires approval)

Announce: one folder, N copies, S saved files, so N + S + 1 prompts. Originals stay where they are.

`delegate --target file-agent --instruction 'Create [Claims folder path]/Claim-[incident date YYYY-MM-DD]/evidence with mkdir and parents true. Copy, never move, each of these files into that evidence folder with cpmv type copy and overwrite false, one file per call: [evidence paths in exhibit order, plus camera snapshot paths from Step 12a]. After each copy run sha256sum on the copy. Return for every file its exhibit number, new path, original path, size, original modification time, original SHA-256 from this list [SHA-256 values from Step 11], copy SHA-256 and whether they match. Report a failed copy or mismatch as a failed row and continue.'`

`delegate --target knowledge-agent --instruction 'In [Claim folder path] save these Markdown files with save-text, one call each, using these filename-hints: 01-claim-letter with [cover summary and approved letter]; 02-evidence-index with [reader index and integrity record assembled by the parent from the file-agent results]; 03-incident-timeline with [chosen camera events without names] or 03-damage-record with [damage photos, before gallery and extra costs]; and for theft only 04-police-serial-list with [confirmed serials]. Return each real outputFile and verified=true.'`

`delegate --target file-agent --instruction 'Run sha256sum on [02-evidence-index outputFile] and return the value.'`

Finish with the claim-pack-ready template: folder, items and totals, copies verified, blanks to fill, the evidence fingerprint to keep away from the NAS, footage status, and that nothing was sent.

# Completion and failure

- **completed**: use only the returned business result, show it when it changes what happens next, and pass it on.
- **waiting_user**: a decision is needed (window, items, possible match, statement line, existing album, slim or full). Ask one specific question and pause dependent steps.
- **waiting_approval**: a folder, tag, album, copy, draft or save awaits the platform prompt. Say what will change and wait. Never retry a write until the outcome is known.
- **cancelled**: stop dependent steps, report what was done, leave earlier results untouched.
- **failed**: report the expert's reason in plain words. Retry read steps once. Never retry a write automatically; report which items succeeded and which did not.

Partial results are kept and reported ("10 of 12 items have value proof, 1 receipt unreadable") and never presented as complete.

Complete means a verified saved inventory with its baseline (Inventory mode), or a Claim folder with copied evidence, letter, evidence index and timeline or damage record (Incident mode). Saved paths and SHA-256 values come only from completed knowledge-agent or file-agent results.

# Setup, removal and version

- **Setup**: nothing to install. Needs UGOS photo AI indexing and the document agent; cameras are optional.
- **Removal**: delete the Skill; optionally the insured-item tag and the Home Inventory album. Saved inventories and Claim folders are the user's files and stay.
- **Version 2.0.0**: proof baseline and re-verify, ownership and value split, Proof Score and drill, policy limits check, last-seen list, no-inventory search, theft and damage paths, insurer-ready pack, text-based receipt search, run budget, conversation templates. History in [references/changelog.md](references/changelog.md); components, data flows and AI tools in [references/disclosures.md](references/disclosures.md).
