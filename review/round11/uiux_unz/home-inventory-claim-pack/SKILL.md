---
name: home-inventory-claim-pack
description: Private home inventory and insurance claim pack built from photos, receipts, bank statements, policy documents and camera events already on the NAS. Each item gets separate ownership and value proof, a dated verifiable integrity record, the months it was seen at home and a quote-only check against policy limits. After a fire, flood or burglary, Room Recall rebuilds a room's contents from everyday photos for the user to tick, and a short insurer-ready claim pack is assembled. Renewal Watch compares this year's policy with last year's. Use when the user says things like "make a list of my valuables for insurance", "am I underinsured", "update my home inventory", "compare my new policy with last year's", "we were burgled last night, help me with the claim", "we've been flooded and the insurer wants a list" or "the fire took the living room, what was in it".
---

# Goal

This Skill helps a household prove what they owned, what it cost and that it was still at home, from data already on their NAS.

1. **Inventory mode**: per item, photos, **ownership proof**, **value proof**, a **proof baseline** (evidence fingerprinted on the day it is saved), a **Possession Timeline** (months seen at home in the last 12), a **Proof Score** with the three cheapest fixes and a quote-only **limits check**. **Renewal Watch** compares two policy years.
2. **Incident mode**, with or without an inventory: **Room Recall** rebuilds a lost room from up to 6 home photos per room for the user to tick; a **theft** or **damage path** leads to a **Quick pack** (1 folder + 3 documents) whose exhibits point at the original files, re-checked against the baseline.

Scope:

- Only NAS files, photos, documents and camera events this user may read.
- Nothing is invented (item, brand, price, date, serial, place, policy term, replacement value); what is not found is left blank and said.
- No face, identity or plate recognition. Photo positions are used during the run only; just "at home", "elsewhere" or "place not recorded" is kept.
- No contact with insurers, no sharing, no advice: policy terms are quoted with their clause, comparisons are arithmetic, drafts are the user's to send.
- Originals are never moved, renamed or modified. Data flows: [references/disclosures.md](references/disclosures.md).

References (read the one a step names first): [conversation.md](references/conversation.md) (every user-facing message), [inventory-record.md](references/inventory-record.md), [possession-timeline.md](references/possession-timeline.md), [room-recall.md](references/room-recall.md), [policy-check.md](references/policy-check.md), [incident-paths.md](references/incident-paths.md), [claim-pack-layout.md](references/claim-pack-layout.md), [capability-map.md](references/capability-map.md) (actions, approvals, fallbacks), [edge-cases.md](references/edge-cases.md), [validation.md](references/validation.md) (tests T1 to T22) and [changelog.md](references/changelog.md).

# Required input

One question at a time, likely answer pre-filled; never ask what the user already said.

- Inventory: categories (default "Valuables"; "Renter", "Everything"), optional receipts and photo folders, the policy (offered after the draft), home place (Step 1).
- Incident: type and window (inferred, confirmed in one line), items, rooms, the details template and the Claims folder (default Claims in the home folder). Timezone from the assistant runtime, else ask once.
- Renewal Watch: two policy files (found by name) and the renewal date (from the quoted period).

Never ask for, or write, policy numbers, bank details, dates of birth, passwords or identity documents.

# Generation-time capability evidence

- `ug-photo` → `photo-agent`
- `ug-filesystem` → `file-agent`
- `ug-filemgr` → `file-agent`
- `file-workflow` → `file-agent`
- `ug-document` → `document-agent`
- `ug-knowledge` → `knowledge-agent`
- `ug-surveillance` → `security-monitor-agent`

Actions, parameters, approval types and fallbacks: [references/capability-map.md](references/capability-map.md) (catalog 2.0.0). Face, identity, plate, `timeline`, delete and move actions are not used.

# Orchestration

Rules for every step:

- Each step uses only real results from earlier steps. The parent replaces every square-bracket description with real values (paths, IDs, dates, confirmed rows, assembled text, prompts from a named reference), so the child needs no conversation context.
- No results: say so and follow [references/edge-cases.md](references/edge-cases.md). Never widen scope or window, or substitute data, without the user's yes.
- **Run budget**: 30 photos per category, 60 item descriptions, 40 label reads, 400 value-evidence files, 40 receipt images, extract batches of 100, reconcile 200; timeline 3 pages and 4 vision checks per item; Room Recall 6 photos per room, 5 rooms. Work beyond a cap is "not processed this run".
- **Resumable**: a run stopped before Step 8 can be saved as home-inventory-draft-[YYYY-MM-DD] (one approval) and resumed from Step 0; Room Recall resumes at the next room.
- **Progress**: one line of real counts per read step; status words before symbols. **Approvals**: before any write batch, the sum ("1 folder + 3 documents = 4 approvals") and one line per prompt; before each prompt "Approval [i] of [k] · [what]"; if the NAS asks for more, say so with the new total ([references/conversation.md](references/conversation.md)).
- Inventories live in [home folder]/HomeInventory.

## Inventory mode

### Step 0. Home folder and previous inventory

`delegate --target file-agent --instruction 'Resolve the user home folder with get-user-dir and return its path and fileId. Use ls on HomeInventory under it; if it exists, use find in it with pattern home-inventory-* and max-depth 1, else under the home folder with max-depth 3. Return each match with path and stat modification time, newest first. Read the newest full inventory and newest draft whole with the cat action, paging with offset and length. Report whether HomeInventory exists. Change nothing. If there are no results, say so.'`

Keep the previous inventory, baseline, home place and album ID for a refresh.

### Step 1. Find item photos and label photos (search only)

`delegate --target photo-agent --instruction 'Run health for the photo domain and report whether AI indexing is ready. For each of these object words: [object words for the confirmed categories, from references/inventory-record.md], run search-classify with category file-image-recognition and the word as keyword, and search-picture with ai-object-name set to the word; also check object-albums for albums with those names. [If the user named a photo folder: use only search-picture with dir set to that folder.] If indexing is not ready or every search is empty, return that status and stop. Keep at most 30 photos per category (page-size 100) and report truncated categories. Run search-picture with ocr-contains set to each of S/N, Serial, IMEI and Model, at most 40 photos, as label photos. For every photo run meta and return real ID, path, category or label, file size, EXIF capture date, camera model and GPS position if returned, else place not recorded. Call no vision model. Change nothing. If there are no results, say so.'`

The parent groups same-category photos taken within 10 minutes, attaches label photos to the nearest group and marks the largest as primary; groups Step 2 shows to be one object on different dates are one item, the extras only dated sightings ([references/inventory-record.md](references/inventory-record.md)). **Home place**: ask once whether the 3-decimal cell shared by most item photos is home, naming a photo, never a position ([references/possession-timeline.md](references/possession-timeline.md)); no positions, count by date. Index not ready: fallbacks in [references/capability-map.md](references/capability-map.md). No item photos: E1, stop.

### Step 2. Identify items and read labels

Once per category, with that category's groups only:

`delegate --target photo-agent --instruction 'For each group: [category name, groups with photo IDs and paths, and attached label photos from Step 1], call vision-vlm on the primary photo only with the prompt: Describe the main object in one line as item type, brand, model, colour. Give brand or model only if a logo or printed text is visible, else not visible. Say if it shows two different items, and if a person is visible; do not describe or identify them. Call vision-ocr only on the label photos and return the text next to S/N, Serial, IMEI or Model. Return per group its photo IDs, description, any serial, model or IMEI with its photo ID, and the two-items and person flags. Mark missing fields not found; never guess from context.'`

Serials are shown "read from photo, please check"; an IMEI needs 15 digits and a valid Luhn check.

### Step 2b. Possession Timeline (read-only)

`delegate --target photo-agent --instruction 'For each item: [up to 12 items, each with its description and object word], run search-picture with ai-object-name set to the object word, start-time [first day of the month 11 months before this month, YYYY-MM-DD], end-time [today, YYYY-MM-DD], page-size 100, at most 3 pages. Run meta on every photo and return its path, EXIF capture date and GPS position if present, else place not recorded. Call vision-vlm on the oldest and newest photo with the prompt: Does this photo show the same object as this description: [item description]? Answer yes, no or unsure, then the object colour. If not yes, try the next photo inward, at most 2 extra calls per item. Return per item every path with date and position, and the answers. Change nothing. If an item has no results, say so.'`

The parent labels each photo at home, elsewhere or place not recorded, builds the month strip, last photo and place cells and the re-photograph list, then discards positions ([references/possession-timeline.md](references/possession-timeline.md)). Two items of one type split only by brand or colour, with a caveat.

### Step 3. Find value evidence by content, not by file name

`delegate --target file-agent --instruction 'Search [receipts folder named by the user, or the home folder path from Step 0] recursively with find, type documents and then type image; from a named receipts folder return every file whatever its name. Also return any document under the home folder whose name contains statement, invoice, receipt, order, valuation, policy, insurance or schedule. Return real path, type, size and stat modification time, newest first, at most 300 files. Change nothing. If there are no results, say so.'`

`delegate --target photo-agent --instruction 'Find photographed receipts and order confirmations whatever their file names. Run search-picture once for each ocr-contains value: TOTAL, VAT, Receipt, Invoice, Order, Subtotal. Run search-screen with category ocr and keyword receipt, then keyword order, and search-screen with category screen and keyword order. [On a refresh with a saved smart album ID: also run album-detail with album-uuid set to that ID and get-type full, and include its photos.] Return each real photo ID and path once, with the search that found it and its EXIF capture date from meta, at most 100 images. Change nothing. If there are no results, say so.'`

The parent unions both lists (at most 400 files) and sets aside statements and any policy (offered, never read without a yes).

### Step 4. Extract purchase details

`delegate --target document-agent --instruction 'Run extract with schema receipt, query purchase details, max-files [number in this batch, at most 100], on these files: [receipt document paths from Step 3]. Return per file merchant, purchase date as YYYY-MM-DD, each line item, quantity, unit price, total, currency, order number and any printed serial or IMEI, from document text only, leaving missing fields empty. List unreadable files. Then run reconcile on the same files in batches of at most 200 to flag one purchase appearing in several files.'`

For receipt images, screenshots and unreadable files (at most 40 per run):

`delegate --target photo-agent --instruction 'For each image: [image paths from Step 3 and unreadable files from Step 4], call vision-ocr and return the raw text. If it lacks a legible date or total, call vision-vlm on the image with the prompt: Read merchant, purchase date, each line item with price and currency, and order number exactly as printed; write not legible for anything you cannot read. Return the values per image and say which were legible.'`

For items still without a receipt, when statements were found, run the statement delegation in [references/inventory-record.md](references/inventory-record.md); a statement line stays Check ? until confirmed.

### Step 5. Policy check (optional, quote-only)

`delegate --target document-agent --instruction 'Answer from this policy document only: [policy path]. Use qa with answer-mode list. Quote word for word, each with its clause or page, or write not stated: [the 18 policy questions from references/policy-check.md, written out]. Do not interpret or advise.'`

Apply [references/policy-check.md](references/policy-check.md); after the draft, offer the specified-items list (saved in Step 8 on a yes; never sent).

### Step 5b. Renewal Watch (when asked, or offered when two policy years are found)

Run the delegation and comparison in [references/policy-check.md](references/policy-check.md); saving is one Step 8 approval.

### Step 6. Match, score and present the draft

Show exceptions first ("all ok" accepts), then summary and policy lines; on a refresh add "not seen this run", "bought since last time" and "Since last inventory". waiting_user until confirmed.

### Step 7. Proof baseline (read-only)

`delegate --target file-agent --instruction 'For each of these confirmed evidence files: [confirmed photo, receipt, screenshot and statement paths], run stat and sha256sum. Return path, size, modification time and SHA-256 for each, and list any file that could not be read. Change nothing.'`

The baseline date is today (YYYY-MM-DD).

### Step 8. Save (requires approval)

Say first who on the NAS may see the album and tag (pending NAS validation) and offer "file only" (folder and inventory file; run only the mkdir part below and no album). Announce one line per prompt: up to 6 on a first run, 2 or 3 on a refresh.

`delegate --target file-agent --instruction 'If HomeInventory does not exist under [home folder path], create it with mkdir and parents true. Look up the tag insured-item with tag-get-by-name; if missing, create it with tag-add using tag-id insured-item and look it up again for its tag id. Add the tag with one tag-add-file call listing only these paths as repeated path values: [confirmed evidence paths]. Report the folder path, tag id, each path tagged and each failure.'`

`delegate --target photo-agent --instruction 'Run albums with keyword [Home Inventory, or Home Inventory YYYY when the user chose a dated album on a refresh]. If no album has exactly that name, call create-album with that album-name and one add-item per confirmed photo: [confirmed photo IDs], and return its real album_uuid and status. If one exists, change nothing and return its album_uuid.'`

Only if the user accepted the Receipts to file album: run its delegation from [references/inventory-record.md](references/inventory-record.md).

`delegate --target knowledge-agent --instruction 'Save this text as Markdown with save-text, path [HomeInventory folder path], filename-hint [home-inventory-YYYY-MM-DD, with -2 if that date exists; or specified-items-request-YYYY-MM-DD; or renewal-check-YYYY-MM-DD; or home-inventory-summary-YYYY-MM-DD]: [complete text assembled by the parent]. Return the real outputFile, contentBytes and verified=true.'`

`delegate --target file-agent --instruction 'Run sha256sum on [inventory outputFile from knowledge-agent] and return the value. Change nothing.'`

Finish with the inventory-saved template.

## Incident mode

### Step 9. Confirm the incident and load the inventory

Confirm the inferred type and window in one line, then:

`delegate --target file-agent --instruction 'Resolve the home folder with get-user-dir. Use find in its HomeInventory folder with pattern home-inventory-* and max-depth 1, or under the home folder with max-depth 3 if that folder does not exist. Read the newest full inventory by stat modification time whole with the cat action, paging with offset and length; return its path, text and SHA-256 from sha256sum. If none exists, look up the tag insured-item with tag-get-by-name and list its files with tag-filter. Also run find under the home folder with type documents, max-depth 4 and limit 20 for each pattern *policy*, *insurance* and *schedule*; return path and modification time. If there are no results, say so.'`

Send this path's first-hours checklist (policy deadline as a date when quoted), "To block now" for any confirmed IMEI, the item picker and the details template. With an inventory, show the first and last 8 characters of its fingerprint and ask once whether it matches the emailed copy; without one, E3 then Step 10. Offer a found policy by name (Step 5 on a yes).

### Step 10. Targeted proof search (no inventory, or items not in it)

For up to 10 named items per batch:

`delegate --target photo-agent --instruction 'For each item: [item names with object words, brand names mapped to words such as headphones or tablet], run search-classify with category file-image-recognition and the object word as keyword, and search-picture with ai-object-name set to it, end-time [incident start as YYYY-MM-DD], page 1 and page-size 100. Keep at most 10 photos per item with EXIF capture date and GPS position if present from meta. Call vision-vlm only on the newest photo per item with the prompt: Does this photo show [item]? Answer yes, no or unsure, then item type, brand and model if printed. Say if a person is visible; do not describe or identify them. Run search-picture with ocr-contains set to S/N, Serial and IMEI and call vision-ocr on hits within 10 minutes of an item photo. Run search-picture with ocr-contains set to each item word and to TOTAL and keep receipt-like images. Return per item photo IDs, paths, dates, positions, the answer, serials and receipt paths. If an item has no results, say so.'`

`delegate --target file-agent --instruction 'Under [home folder path], use find with type documents and patterns containing each of these words: [item, brand and shop words], plus every document whose name contains receipt, invoice, order or statement, at most 100 files. Return real path, size and modification time. Change nothing. If there are no results, say so.'`

Drop photos taken after the incident start, run the Step 4 delegations and match ([references/inventory-record.md](references/inventory-record.md)). Then run Step 2b for these items with end-time the incident start, so each claimed item gets its seen-at-home line.

### Step 10b. Room Recall (offered after a fire, flood or burglary; read-only)

Ask which rooms, state the cap and ask whether to use or skip photos with people. Per room, run the two Room Recall delegations in [references/room-recall.md](references/room-recall.md): find the room's photos from the 12 months before the incident, keep at most 6 at home, then read their objects.

Burglary: the same two delegations read the "after" photos the user confirms. The parent shows ✓ on your inventory, + not on your inventory, ? unsure, or "was there before, not in your after photo"; only ticked items go on through Step 10. Photos with a person only date items and stay out of the pack; on "skip" they are dropped.

### Step 11. Re-verify against the proof baseline (read-only)

`delegate --target file-agent --instruction 'For each of these evidence files: [evidence paths for the affected items], run stat and sha256sum and return path, size, modification time and SHA-256. Report any file that no longer exists. Change nothing.'`

Same SHA-256 as the baseline is "unchanged since [baseline date]", different is "changed since inventory" (kept, flagged), no baseline is "found during this claim". For inventory items also run Step 2b with end-time the incident start.

### Step 12a. Theft path: camera timeline

`delegate --target security-monitor-agent --instruction 'Run cameras once for each status value 0, 1, 2 and 3 with include-deleted true. Return each camera_id, name and status. If there are no cameras, say so.'`

No cameras: say so once (E4a). Otherwise ask "all cameras, or choose?", then:

`delegate --target security-monitor-agent --instruction 'Run event-timeline with start-time [confirmed start with offset], end-time [confirmed end with offset], timezone [confirmed timezone], limit 200, [camera-id repeated for each chosen camera, or no camera filter if the user chose all], with no topic, identity-type or person-name. If the window crosses a daylight saving change, run one query per side; if a query returns 200 events, say there may be more. Return per event its ID, time with timezone, camera, event type and a short summary with any person name or face label replaced by the word person. Do not fetch evidence. If there are no results, say so.'`

For the events the user picks:

`delegate --target security-monitor-agent --instruction 'Call event-evidence once with event-id repeated for each of these events: [chosen event IDs], evidence-type snapshot, purpose export_request, max-items 2, ttl-sec 86400. For each event return a NAS file path if one was saved, otherwise the evidence reference and its expiry time. Do not identify people, faces or vehicle plates.'`

Saved snapshot files are fingerprinted with the Step 11 delegation and listed as exhibits at their NAS paths; with references only, the letter says footage is preserved and available on request, and the user is told links expire.

### Step 12b. Damage path: damage photos, before gallery, extra costs

`delegate --target photo-agent --instruction 'Run search-picture with start-time [incident start as YYYY-MM-DD], end-time [today as YYYY-MM-DD], page 1 and page-size 100, at most 60 photos, as candidate damage photos. Run search-picture with ocr-contains TOTAL, the same start-time, page 1 and page-size 100, as candidate receipt photos. Run search-screen with category scene, page 1, page-size 100 and each room word as keyword: [rooms affected], keeping at most 10 photos per room taken before [incident start], as the before gallery. For at most 100 photos return real ID, path and EXIF capture date from meta. Call no vision model. Change nothing. If there are no results, say so.'`

`delegate --target file-agent --instruction 'Under [receipts folder or home folder path], use find with type documents and then type image, keeping only files whose stat modification time is on or after [incident start]. Return real path, size and modification time, at most 50 files. Change nothing. If there are no results, say so.'`

The parent groups damage candidates into sessions (a 30-minute gap starts one) for the user to pick, runs Step 4 on receipt candidates and keeps lines dated on or after the start as emergency costs. Voice notes: [references/incident-paths.md](references/incident-paths.md).

### Step 13. Confirm the claim contents

Build the schedule of loss and item blocks ([references/claim-pack-layout.md](references/claim-pack-layout.md)). Show decisions first (proof checks, a whole bank statement, possible matches), then the cover summary. Exhibits are slim (primary photo and one value-proof file per item) unless the user says "all files"; nothing is copied unless asked in Step 15.

### Step 14. Draft the letter

Say first that the NAS may ask once to save a draft; count it if it does.

`delegate --target document-agent --instruction 'Use writing with task draft and style formal to draft an insurance claim letter in [conversation language], in the first person as the policyholder, using only these confirmed facts: [cover summary, schedule of loss, circumstances or damage record with not given for unanswered fields, item blocks with user-confirmed serials only, exhibits with their NAS paths, camera summary or the words footage preserved and available on request, extra costs]. Order: summary box; schedule of loss; name, address and policy number marked you add; incident details; circumstances or damage record; item blocks; extra costs; evidence by exhibit; a sentence that the evidence index records a verifiable fingerprint of every file; signature space. Add no facts, estimates or conclusions about cause or liability. Return the draft text and, if a file was saved, its real output_file path and format.'`

Show only the free-text paragraph for review ("ok"). On waiting_approval: approving saves a draft file, declining keeps text only. Say PDF or DOCX only if the result does.

### Step 15. Build the Claim Pack (requires approval)

**Quick pack** (default; pending NAS validation): 1 folder + 3 documents = 4 approvals, 5 if the letter draft prompts. Nothing is copied: each exhibit points at its original NAS path, fingerprint re-checked in Step 11 ([references/claim-pack-layout.md](references/claim-pack-layout.md)). Announce with the Step 15 template in [references/conversation.md](references/conversation.md); it offers copies (folder Claim-[date]/evidence, still 1 approval; +1 per file, +1 per name clash). Copies asked for later: 1 folder + N + 05-copy-record.

`delegate --target file-agent --instruction 'Create [Claims folder path]/Claim-[incident start YYYY-MM-DD, or that path followed by /evidence if the user chose copies] with mkdir and parents true. Return the real folder path. Change nothing else.'`

With copies only:

`delegate --target file-agent --instruction 'Copy, never move, each of these files into [evidence folder path] with cpmv type copy and overwrite false, one file per call: [original paths in exhibit order]. For each exhibit marked name clash: [exhibit numbers], first create [evidence folder path]/[exhibit number] with mkdir and copy that file into it. Run sha256sum on each copy. Return per file exhibit number, new path, original path, copy SHA-256 and whether it equals the original SHA-256 from this list: [Step 11 values]. Report a failed copy or mismatch as a failed row and continue.'`

`delegate --target knowledge-agent --instruction 'In [Claim folder path] save these Markdown files with save-text, one call each, with these filename-hints: 01-claim-letter with [cover summary, schedule of loss and approved letter]; 02-evidence-index with [index assembled by the parent from Step 11 and any copy results]; 03-incident-record with [chosen camera events without names, then confirmed serials for the police] or 03-damage-record with [damage record, damage photos, before gallery, fitted items and extra costs]; [only for copies made after saving: 05-copy-record with the copy results]. Return each real outputFile and verified=true.'`

`delegate --target file-agent --instruction 'Run sha256sum on [02-evidence-index outputFile] and return the value.'`

Finish with the claim-pack-ready template.

# Completion and failure

- **completed**: use only the returned result; show it when it changes what happens next.
- **waiting_user**: ask one question (home place, window, items, ticks, matches, albums, sessions); pause dependent steps.
- **waiting_approval**: say what will change and wait; never retry a write until the outcome is known.
- **cancelled**: stop dependent steps, report what was done, keep earlier results.
- **failed**: give the reason in plain words. Retry reads once; never retry a write automatically; say which items succeeded.

Partial results are reported as partial ("2 of 3 rooms recalled"). Complete means a verified saved inventory with its baseline, a Renewal Watch comparison, or a Claim folder with letter, evidence index and incident or damage record, every original re-checked against its fingerprint and, if copies were chosen, every copy matching. Saved paths and SHA-256 values come only from completed results.

# Setup, removal and version

- **Setup**: needs UGOS photo AI indexing and the document agent; cameras and photo places optional.
- **Removal**: delete the Skill, optionally the insured-item tag and albums; saved files stay.
- **Version 2.3.0**: the claim pack is now a Quick pack of 1 folder + 3 documents (4 approvals); files stay where they are, listed with fingerprints, and copies are opt-in. History: [references/changelog.md](references/changelog.md).
