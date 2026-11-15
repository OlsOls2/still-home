---
name: home-inventory-claim-pack
description: Still Home answers "if your home burned tonight, what could you prove?" from photos, receipts, statements, policies and camera events already on the NAS. Tonight Check gives the provable value, items over the single-item limit, three things to do this weekend and a Proof Score, with ownership and value proof, months seen at home and a file fingerprint per proof file. Room Recall walks through a lost room from everyday photos, no inventory needed. A Quick claim pack is the safety net after a burglary, fire or flood; Proof Check reports what changed; policy limits and Renewal Watch are quote-only. Owners and renters, UK and US. Use when the user says things like "if my home burned tonight, what could I prove", "make a list of my valuables for insurance", "am I underinsured", "what changed since my last check", "we were burgled last night", "we've been flooded and the insurer wants a list" or "the fire took the living room, what was in it".
---

# Goal

**Still Home** helps owners and renters, UK or US, prove what they own, what it cost and that it was at home, from data already on their NAS:

1. **Tonight Check** (day one, no disaster needed): provable value, items over the single-item limit and not specified, three things to do this weekend, the **Proof Score**. A **first proof** of one item comes before any save.
2. **Room Recall** (after fire, flood or burglary; no inventory needed): a room-by-room walk-through of everyday photos; only ticked items are added.
3. **Claim pack** (safety net): a **burglary fast lane** of 4 replies and 4 save prompts (5 if the letter draft asks) to a Quick pack.

Supporting: **Proof Check** (monthly deltas), quote-only **policy limits** and **Renewal Watch**, **home labels**.

Scope:

- Only NAS files, photos, documents and camera events this user may read.
- Nothing is invented; what is not found is left blank and said.
- No face, identity or plate recognition. Photo positions are never kept; only "at home", "elsewhere" or "place not recorded".
- No contact with insurers, no sharing, no advice: terms are quoted with their clause; drafts are the user's to send.
- Originals are never moved, renamed or changed. A file fingerprint (SHA-256) shows a file has not changed since the inventory date; alone it proves nothing to an insurer. Data flows: [references/disclosures.md](references/disclosures.md).

Every user-facing message is worded from [references/conversation.md](references/conversation.md). Tests and test-day checks: [references/validation.md](references/validation.md).

# Required input

One question at a time, likely answer pre-filled; never ask what the user already said.

- Tonight Check: first "What's the one thing you'd hate most to lose?"; then categories (default "Valuables"; "Renter", "Everything"), optional folders, home place (Step 1), the policy (offered later).
- Incident: what happened and when, the items, a crime reference or "later". Timezone from the assistant runtime, else ask once.
- Home label only if the user mentions another home ([references/homes.md](references/homes.md)).
- Renewal Watch: two policy files and the renewal date, both found and confirmed.
- UK wording by default; US terms for a US user, policy or currency ([references/conversation.md](references/conversation.md)).

Never ask for, or write, policy numbers, bank details, dates of birth, passwords or identity documents.

# Generation-time capability evidence

- `ug-photo` → `photo-agent`
- `ug-filesystem` → `file-agent`
- `ug-filemgr` → `file-agent`
- `file-workflow` → `file-agent`
- `ug-document` → `document-agent`
- `ug-knowledge` → `knowledge-agent`
- `ug-surveillance` → `security-monitor-agent`

Actions, approvals and fallbacks: [references/capability-map.md](references/capability-map.md) (catalog 2.0.0). No face, identity, plate, `timeline`, delete or move actions.

# Orchestration

Rules for every step:

- Each step uses only real results from earlier steps; the parent fills every square bracket with real values, so the child needs no conversation context.
- No results: say so and follow [references/edge-cases.md](references/edge-cases.md); never widen scope or substitute data without the user's yes.
- **Run budget**: 30 photos per category, 60 descriptions, 40 label reads, 400 value files, 40 receipt images; timeline 3 pages and 4 vision checks per item; Room Recall 6 photos per room, 5 rooms. Beyond a cap is "not processed this run".
- **Resumable**: an unfinished run can be saved as a draft (one save prompt); Room Recall resumes at the next room.
- **Save prompts** (the user-facing word for approvals): announce the sum and one line per prompt; before each, "Save prompt [i] of [k] · [what]"; if the NAS asks for more, say the new total.
- **Off-NAS copy**: after every save, remind the user once to keep a copy off the NAS (USB or cloud) so it survives a fire.
- Inventory folder: [home folder]/HomeInventory, or [home folder]/Still Home/[label] for a labelled home ([references/homes.md](references/homes.md)); claims go in its Claims subfolder (default [home folder]/HomeInventory/Claims), as that reference sets out.

## Probe (first run, reads only, pending NAS validation)

`delegate --target photo-agent --instruction 'Run these read-only checks with page 1 and page-size 10 and report each result. 0: health for the photo domain. 1: search-picture with ai-object-name [probe word: sofa, or the object word of an item the user named] as plain text; if empty, search-classify with category file-image-recognition and the same keyword, and if that finds photos, search-picture again with the value as an object; report each count. 2: meta on up to 3 photos from check 1; return the field names only, and which hold a position. 3: search-screen with category scene and keyword living room; report photos, only categories or nothing. 5: search-picture with ocr-contains TOTAL in the form check 1 found; report the count. Call no vision model. Change nothing. If a check has no results, say so.'`

Apply [references/probe.md](references/probe.md): a fallback per result; check 4, save-prompt granularity, is inferred from the first write, and create-album-condition `ocr-contains` is tested only if the user accepts the receipts album. Results go in the inventory record's `capabilities` section; a saved one skips the probe. The user sees one line: "Checked what this NAS supports (5 checks)."

## Step 0. Inventory, home and policy files

`delegate --target file-agent --instruction 'Resolve the user home folder with get-user-dir and return its path. Use ls on HomeInventory and Still Home under it; in each that exists use find with pattern home-inventory-* and max-depth 2, else under the home folder with max-depth 3. Return matches with path and modification time, newest first. Read the newest inventory and draft whole with the cat action, paging with offset and length; run sha256sum on that inventory. Run find under the home folder with type documents, max-depth 4 and limit 20 for each pattern *policy*, *insurance* and *schedule*. Change nothing. If there are no results, say so.'`

Keep the previous inventory, baseline, capabilities, home place and album ID; several homes: ask which.

## First proof (one item, no writes)

Ask "What's the one thing you'd hate most to lose?" Run Step 2b for that item, with the user's words as its description, then:

`delegate --target file-agent --instruction 'Under [home folder path], use find with type documents and then type image for names containing any of: [object word and brand words], receipt, invoice, order; at most 40 files. Return real path, size and modification time. Change nothing. If there are no results, say so.'`

`delegate --target document-agent --instruction 'Run extract with schema receipt, query [item description] purchase, max-files 20, on: [paths found]. Return merchant, purchase date, the matching line, price and currency, from document text only. [If Step 0 found a policy and the user did not say skip policy: run qa with answer-mode list on [policy path] and quote word for word, with clause, the single-item limit and whether [item description] is named as a specified item, else not stated.] If there are no results, say so.'`

Show seen at home, the receipt and the limit line ([references/tonight-check.md](references/tonight-check.md)), then offer the full sweep. Nothing is saved.

## Steps 1 to 4. The sweep (reads only)

### Step 1. Item photos and label photos

`delegate --target photo-agent --instruction 'For each object word: [object words for the confirmed categories], run [the photo search form the Probe recorded] with page-size 100, and check object-albums for those names. [If the user named a folder: only search-picture with dir set to it.] If every search is empty, say so and stop. Keep at most 30 photos per category; report truncated ones. Run search-picture with ocr-contains set to each of S/N, Serial, IMEI and Model, at most 40, as label photos. For every photo run meta and return real ID, path, category or label, size, EXIF capture date and GPS position if returned. Call no vision model. Change nothing.'`

Group photos ([references/inventory-record.md](references/inventory-record.md)); ask once if the place most photos share is home, naming a photo ([references/possession-timeline.md](references/possession-timeline.md)). Index not ready: fallbacks in [references/capability-map.md](references/capability-map.md). No item photos: E1, stop.

### Step 2. Identify items and read labels

Once per category:

`delegate --target photo-agent --instruction 'For each group: [category, groups with photo IDs and paths, attached label photos], call vision-vlm on the primary photo only with the prompt: Describe the main object in one line as item type, brand, model, colour. Give brand or model only if a logo or printed text is visible, else not visible. Say if it shows two items, and if a person is visible; do not describe or identify them. Call vision-ocr on the label photos only and return the text next to S/N, Serial, IMEI or Model. Return per group its photo IDs, description, serials with photo ID, and both flags; never guess.'`

Serials are "read from photo, please check"; an IMEI needs 15 digits and a valid Luhn check.

### Step 2b. Possession Timeline

`delegate --target photo-agent --instruction 'For each item: [up to 12 items with description and object word], run search-picture with ai-object-name set to the object word, start-time [first day of the month 11 months before this month], end-time [today or the incident start], page-size 100, at most 3 pages. Run meta on every photo and return path, EXIF capture date and GPS position if present. Call vision-vlm on the oldest and newest photo with the prompt: Does this photo show the same object as this description: [item description]? Answer yes, no or unsure, then the object colour. If not yes, try the next photo inward, at most 2 extra calls. Change nothing. If an item has no results, say so.'`

Build months seen at home and the re-photograph list; discard positions ([references/possession-timeline.md](references/possession-timeline.md)).

### Step 3. Value evidence by content

`delegate --target file-agent --instruction 'Search [receipts folder named by the user, or the home folder path] recursively with find, type documents and then type image. Also return documents under the home folder named with statement, invoice, receipt, order or valuation. Return real path, type, size and modification time, newest first, at most 300. Change nothing. If there are no results, say so.'`

Then the receipt-photo text search in [references/capability-map.md](references/capability-map.md); union both (at most 400), statements set aside.

### Step 4. Purchase details

`delegate --target document-agent --instruction 'Run extract with schema receipt, query purchase details, max-files [batch size, at most 100], on: [receipt document paths]. Return per file merchant, purchase date as YYYY-MM-DD, each line item with price, total, currency, order number and any printed serial or IMEI, from document text only; leave missing fields empty. List unreadable files. Then run reconcile on the same files in batches of at most 200 to flag one purchase in several files.'`

Receipt images and unreadable files: the receipt-image read in [references/capability-map.md](references/capability-map.md). No receipt: the statement delegation in [references/inventory-record.md](references/inventory-record.md); a statement line stays Check ? until confirmed.

## Step 5. Policy limits (supporting, quote-only)

On a yes, the policy delegation in [references/capability-map.md](references/capability-map.md) asks the 18 questions of [references/policy-check.md](references/policy-check.md), quote-only, with UK or US terms. **Renewal Watch** (5b), when asked or two policy years are found: the same reference; saving is one Step 8 prompt.

## Step 6. Tonight Check (headline)

Lead with the Tonight Check message ([references/tonight-check.md](references/tonight-check.md)): provable value, over-limit items not specified, three things to do this weekend, Proof Score (how much proof there is, not a payout). Then the draft, exceptions first; "all ok" accepts.

## Step 7. Proof baseline (reads only)

`delegate --target file-agent --instruction 'For each confirmed evidence file: [confirmed photo, receipt, screenshot and statement paths], run stat and sha256sum. Return path, size, modification time and SHA-256, and list any file that could not be read. Change nothing.'`

## Step 8. Save (save prompts)

Say who may see the album and tag (pending NAS validation); offer "file only". Up to 6 prompts on a first run, 2 or 3 on a Proof Check.

From [references/capability-map.md](references/capability-map.md): the folder-and-tag delegation, then, unless "file only", the album delegation and the Receipts to file album only on a yes.

`delegate --target knowledge-agent --instruction 'Save this text as Markdown with save-text, path [inventory folder path], filename-hint [home-inventory-YYYY-MM-DD, with -2 if taken, or the summary, specified-items or renewal-check name]: [complete text assembled by the parent, including the capabilities section]. Return the real outputFile, contentBytes and verified=true.'`

`delegate --target file-agent --instruction 'Run sha256sum on [inventory outputFile] and return the value. Change nothing.'`

Finish with the inventory-saved template and the off-NAS copy reminder.

## Proof Check (monthly)

"What changed since my last check?" re-runs Steps 1 to 4, 2b and 11 and reports only the deltas ([references/tonight-check.md](references/tonight-check.md)): new purchases to photograph, items now 12 months without a photo at home, the Proof Score change. Saving is the Step 8 refresh. A monthly run is offered only if UGOS can schedule a Skill (pending NAS validation).

## Incident mode

### Step 9. Confirm and load (burglary fast lane)

Run Step 0. Fast lane ([references/incident-paths.md](references/incident-paths.md)): reply 1 what happened and when (often the first message); 2 confirm items and window, shown with the first-hours checklist and "To block now" for a confirmed IMEI; 3 crime reference or "later", shown after each item's proof line; 4 "yes, save", shown with the Quick pack sum, the copies offer and the optional inventory fingerprint match. No letter review, details template, camera, policy or Room Recall question before the pack; these are offered after it. Fire or flood: damage path, with Room Recall first if the user cannot list the room.

### Step 10. Targeted proof search (no inventory, or items not in it)

Up to 10 named items per batch: the targeted photo search and the document search by item words in [references/capability-map.md](references/capability-map.md), then Step 4 and Step 2b ending at the incident start, so each item gets its seen-at-home line. Photos taken after the start are dropped.

### Step 10b. Room Recall walk-through (reads only)

After a fire or flood, or offered after a burglary pack. State the cap, ask once to use or skip photos with people, then go room by room with the delegations in [references/room-recall.md](references/room-recall.md), asking "Next room?" and ending with the total. No inventory needed. Nothing is added without a tick; ticked items go through Step 10 (after a pack: 06-additional-items, one prompt).

### Step 11. Re-check fingerprints (reads only, during the save)

`delegate --target file-agent --instruction 'For each evidence file: [evidence paths for the affected items], run stat and sha256sum and return path, size, modification time and SHA-256. Report any file that no longer exists. Change nothing.'`

Same SHA-256: "unchanged since [date]"; different: "changed since inventory" (kept, flagged); no baseline: "found during this claim".

### Step 12. Cameras and damage

- **Cameras** (offered after a burglary pack): the camera delegations in [references/capability-map.md](references/capability-map.md), every status listed; chosen events are saved as 04-camera-events with no names (one prompt). No cameras: E4a.
- **Damage path** (fire, flood): the damage-photo, before-gallery and emergency-receipt delegations in the same reference; sessions and costs per [references/incident-paths.md](references/incident-paths.md).

### Step 13. Claim contents

Build the schedule of loss and item blocks ([references/claim-pack-layout.md](references/claim-pack-layout.md)). A decision (a whole bank statement) is asked only when one applies, adding one reply.

### Step 14. Draft the letter

After reply 3, the letter delegation in [references/capability-map.md](references/capability-map.md), confirmed facts only; circumstances come from the user's own words, "not given" where unsaid. If the NAS asks to save the draft, that is save prompt 5. Say PDF or DOCX only if the result does.

### Step 15. Quick pack (save prompts)

1 folder + 3 documents = 4 save prompts, 5 if the letter draft asks (pending NAS validation). Exhibits point at original paths; copies are offered after the pack ([references/capability-map.md](references/capability-map.md)).

`delegate --target file-agent --instruction 'Create [Claims folder path]/Claim-[incident start YYYY-MM-DD] with mkdir and parents true. Return the real folder path. Change nothing else.'`

`delegate --target knowledge-agent --instruction 'In [Claim folder path] save these Markdown files with save-text, one call each, with these filename-hints: 01-claim-letter with [cover summary, schedule of loss and letter]; 02-evidence-index with [index from Step 11]; 03-incident-record with [the line Camera events: not reviewed in this pack, then confirmed serials for the police] or 03-damage-record with [damage record, damage photos, before gallery, fitted items and extra costs]. Return each real outputFile and verified=true.'`

`delegate --target file-agent --instruction 'Run sha256sum on [02-evidence-index outputFile] and return the value.'`

Finish with the claim-pack-ready message and the after-pack offers.

# Completion and failure

- **completed**: use only the returned result.
- **waiting_user**: ask one question; pause dependent steps.
- **waiting_approval**: a save prompt is open; wait; never retry a write until the outcome is known.
- **cancelled**: stop dependent steps; report and keep what was done.
- **failed**: the reason in plain words. Retry reads once, never a write; say which items succeeded.

Partial results are said as partial ("2 of 3 rooms recalled"). Complete means a verified saved inventory with its baseline, a Proof Check, a Renewal Watch comparison, or a Claim folder with its three documents and every original re-checked. Paths and SHA-256 values come only from completed results.

# Setup, removal and version

- **Setup**: photo AI indexing and the document agent; cameras optional. **Model**: uses the NAS assistant's selected model; a local model keeps photos on the NAS.
- **Removal**: delete the Skill, optionally the tag and albums; saved files stay.
- **Version 3.0.0**: Tonight Check first, Probe, Room Recall walk-through, burglary fast lane, Proof Check, home labels; all pending NAS validation. History: [references/changelog.md](references/changelog.md).
