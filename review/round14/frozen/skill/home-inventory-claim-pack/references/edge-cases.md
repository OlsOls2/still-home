# Empty, partial and ambiguous results

User-facing wording for the common cases is in [conversation.md](conversation.md) (E1 to E10).

## Probe (first run)

Details in [probe.md](probe.md).

- **A probe call fails or times out**: record that check as not known, use its fallback for this run and try the check again on the next run. The user still sees only the one line.
- **Probe word has no photos** (check 1 empty in every form): not a failure; repeat the check with the first object word of Step 1 and record the result then.
- **Saved capabilities later prove wrong** (for example a plain search that worked now returns nothing while classify finds photos): re-run that one check, use the new result and update the `capabilities` section at the next save.
- **UGOS shows a different number of save prompts than announced**: say so with the new total before continuing; record `save_prompts` (check 4).
- **User asks what was checked**: one plain line per check; never positions or file contents.

## First proof, Tonight Check and Proof Check

Details in [tonight-check.md](tonight-check.md).

- **The one item is not found**: say so, ask once for a folder or another word, then offer the full sweep anyway.
- **The one item has no receipt**: "none found on your NAS yet" and one alternative value proof; never a price.
- **No policy found, or the user says "not now"**: no limit line in the first proof and no over-limit line in the Tonight Check.
- **No item has value proof**: the Tonight Check says how many items the user can show they own and that none has value proof yet, then the actions; it never shows "£0.00 for 0 of [n]".
- **Fewer than three actions**: list what there is; none is "Nothing to fix this weekend."
- **Several currencies**: one provable value per currency in the Tonight Check; never converted.
- **Proof Check with no previous inventory**: it is a first sweep; say so and run the inventory.
- **Proof Check finds nothing new**: "Nothing new since [date]. Proof Score [p]%." and no save offered.
- **Scheduling not available** (catalog 2.0.0 has no scheduling action): never promise a monthly run; suggest the user asks next month.

## Homes

Details in [homes.md](homes.md).

- **Only one home**: no label is ever asked for.
- **Two inventories found and the incident message does not say which home**: one question, pre-filled with the home used last.
- **Label contains `/` or other unsafe characters**: replaced with a hyphen in the folder name only.
- **A photo taken at the user's other home**: "elsewhere" for this home; it never counts as at home here.
- **User asks for a move-in or move-out condition record**: not in this version (deferred); offer Room Recall or an inventory.

## Photos

- **Photo index not ready or searches empty**: photo-agent returns that status and stops; file-agent lists images (find type image, at most 300) in the named photo folder or the home folder, and photo-agent reads meta on those paths only. No index search is used as the fallback. Say indexing may still be running.
- **More photos than the cap**: at most 30 per category; report which categories were truncated and offer the rest next run.
- **Serial close-up or label photo**: attach it to its group; never a new item.
- **The same object photographed in many sessions** (a laptop on the desk every month): one item; the extra sessions are timeline sightings, not proof files, and are not fingerprinted. If the descriptions could be two objects, ask under "May be two items".
- **A group may hold two items**: show it under "May be two items" and let the user split it.
- **No item photos**: stop Inventory mode (E1). Never use stock or other users' photos.
- **Photo too unclear to identify**: keep it with item type only and ask the user to name it.
- **No EXIF date**: leave Last photo date (camera) blank, or use the file date only when labelled "file date".
- **No GPS position** (a camera without GPS, stripped metadata, a scanned print): the photo is "place not recorded"; the place is never guessed from the folder name, the scene or the background. If no photo has a position, the timeline counts by date only (E10).
- **User says the busiest place is not home**: ask which photo was taken at home and use its cell; "I'd rather not use places" makes every photo "place not recorded".
- **Newest photo taken elsewhere** (holiday, a friend's house): Place reads "elsewhere; last at home [date]"; the re-photograph rule uses the last at-home date.
- **Two items of one type** (two bikes, two watches): photos are split only by brand or colour from the vision answers, with a caveat; a photo that cannot be told apart counts for neither.
- **Item photographed only once**: "1 of 12" is still shown honestly; the summary suggests a new photo when it is over 12 months old.
- **Photo not owned by the user** (a guest's phone, a shop display): the user removes the row in the draft.

## Room Recall

- **Scene search empty, or only categories returned**: classify search with the room word, then the object fallback (photos found for at least 2 of the room's everyday objects), then ask for a folder (E9). Never borrow another room's photos.
- **User chose to skip photos with people**: drop a photo as soon as the image check reports a person and take the next one, within the 6-photo cap; say how many were skipped.
- **Room photos only from away**: holiday or other-house photos are never used; say how many were left out.
- **Fewer than 6 usable photos**: use what there is and say the number.
- **Object the vision model is unsure of**: listed under "Unsure", never added or written.
- **Inventory has one item of the type but nothing confirms it is the same object**: ✓ with "check it is the same one".
- **Photo shows a person**: used only to date objects; kept out of the pack; nobody described.
- **Burglary with no after photo**: offer to compare after the user takes one, or use the item picker.
- **Run stops between rooms**: finished rooms are kept; the next run resumes at the next room, and the total line counts every finished room.
- **User says "done" before any room is finished**: no total line; say nothing was added.
- **More than 5 rooms**: after the fifth, give the total so far and offer the rest next run.
- **User ticks an unsure object**: ask what it is first; it becomes a named item and is shown again for a tick.
- **User ticks "all"**: ticks the "never listed" group of that room only, never the unsure objects.
- **No inventory**: groups are "Seen in your photos" and "Unsure"; the total has no "on your list" part.
- **Ticked item with no receipt**: it joins the claim with ownership proof only; value is "value needed", never estimated.
- **Claimed item with no photo at home in the last 12 months**: the letter says "0 of the 12 months before the loss" with the last date at home; chat names it as the weakest proof (the costliest item, when it is) and suggests a statement, an earlier photo or a valuation. Never left out or softened.

## Receipts, statements and value

- **No value evidence at all**: save the inventory with ownership proof only (E2); list the alternative value proofs in [policy-check.md](policy-check.md) and remind the user that emailed receipts must be saved to the NAS as PDFs.
- **Value proof is a whole bank statement**: the user decides at Step 13 whether to include it or send one page themselves.
- **Receipt unreadable**: one vision read; if date and total are still not legible, any match stays Check ?; if nothing is legible, list it as unreadable.
- **Photographed receipt outside the receipts folder**: found by text search; treated like any other receipt.
- **Non-item receipt** (groceries, pharmacy, care plan, warranty, service, delivery): excluded and only counted. In Incident mode, emergency costs after the incident start are kept as extra costs.
- **Two receipts fit one item**: both shown as Check ?; the user chooses.
- **Duplicate purchase across files**: counted once (reconcile).
- **Statement line only**: Check ? until confirmed; never Matched ✓ automatically.
- **Foreign currency**: kept as printed; totals per currency; never converted.
- **More than 400 value files**: process the newest 400 and say how many were left.

## Policy

- **Policy unreadable or a term not stated**: no flag for that check (E6). Never use typical market limits.
- **Currency differs from the policy**: no comparison for those items; say why.
- **Only one policy year on the NAS** (Renewal Watch): say so; run the normal policy check on the one file.
- **No period of insurance stated**: ask for the renewal date once; never guess it.
- **reconcile gives no per-term quotes**: qa on each file, compared by the parent.
- **Outbuilding or away-from-home limit stated but the item's location unknown**: shown as a summary quote only; never applied to an item.
- **Smart album missing, emptied or not updating**: Step 3 text searches cover receipts as before.

## Saving and baseline

- **HomeInventory folder missing**: created with mkdir parents true as part of Step 8.
- **Inventory already saved today**: new file gets -2.
- **Over 150 items**: save in parts (-part2 and so on); each part repeats the header.
- **Evidence file unreadable when fingerprinting**: listed in the baseline without a SHA-256.
- **Run budget reached or run interrupted**: offer to save a draft (E8); resume next run.
- **Album already exists**: never modified; offer "Home Inventory [YYYY]" or no album.
- **NAS stolen or destroyed with the house**: the Skill cannot help then; the off-NAS copy (USB, cloud, an email to themselves) or its printed summary is what survives. Every save ends with the reminder to keep one. A NAS kept in a basement or a room that could flood gets a one-time warning at save time that the off-NAS copy matters most.
- **User cannot email the file**: offer the one-page printable summary (one approval); never ask them to copy a 64-character code.

## Incident

- **No saved inventory**: targeted proof search for the named items (E3). Never a dead end.
- **Inventory over 12 months old**: say its date; search for affected items not in it.
- **File changed since baseline**: kept, flagged "changed since inventory"; never shown as unchanged.
- **Inventory fingerprint the user kept differs from the saved inventory**: "Your copy doesn't match this inventory. I'll still build the pack and note 'inventory not checked' on the cover." The claim continues.
- **Baseline date on or after the incident start** (clock or file error): stop before writing the pack and report the contradiction.
- **Photo shows a person**: left out of the pack unless the user adds it; never described or identified.
- **File missing since baseline**: listed as missing in the evidence index; the inventory row still stands.
- **No cameras set up** (theft): E4a, no question, no Camera line.
- **Cameras offline or no events**: continue without a timeline (E4b) and offer a wider window. Cameras are queried for every status value and with include-deleted; what each value means is checked on testing day.
- **Damage path**: no camera step and no footage line unless the user asks.
- **Window crosses a daylight saving change**: one query per side.
- **Event count reaches 200**: split the window (E7).
- **Person names or face labels in event summaries**: replaced with "person" before showing or saving.
- **Household events in the window**: the user can leave them out; they are never saved.
- **Camera evidence is a link, not a file**: recorded with expiry; letter says footage is available on request.
- **No damage photos after the incident start**: say so; suggest photographing the damage now, then search again.
- **Everyday photos mixed with damage photos**: sessions by a 30-minute gap; the user picks sessions.
- **More than 10 named items**: searched in batches of 10, all of them, with the batching said up front.
- **Unanswered theft or damage details**: written as "not given"; never a bracketed placeholder.
- **Letter draft saved as a file by writing**: list its path and format as returned.

## Burglary fast lane

Details in [incident-paths.md](incident-paths.md).

- **First message says what and when**: it is reply 1; nothing is asked.
- **User corrects the window or the items in reply 2**: apply the correction and confirm it in the next message; that is one extra reply, and the tests count it honestly.
- **User gives circumstances unprompted**: used in the circumstances block; nothing else asked.
- **Reply 4 is not a yes** ("wait", a question): answer it; nothing is written until a yes.
- **Fingerprint check during the save finds a changed file**: the save continues; the file is flagged "changed since inventory" in the index and named in chat after the pack.
- **User wants the letter changed after the pack**: a new file `01-claim-letter-2`; the saved letter is not edited.
- **Cameras, Room Recall or policy accepted after the pack**: new files only (`04-camera-events`, `06-additional-items`); a policy check is read-only and saves nothing unless asked.

## Writes

- **Quick pack (default)**: no file is copied; each exhibit points at its original NAS path with its fingerprint re-checked on the original (pending NAS validation). 4 approvals (1 folder + 3 documents), 5 if the letter draft asks.
- **User wants copies**: chosen before building, the folder becomes Claim-[date]/evidence (still 1 approval) and each copy adds 1; asked for after saving, it is 1 folder + N copies + 05-copy-record. 02-evidence-index is not rewritten.
- **Two evidence files share a name** (two IMG_0412.jpg from different phones, two receipt.pdf): without copies nothing happens, since each exhibit has its full original path. With copies the later one is copied into evidence/[exhibit number], made with mkdir (one extra approval, counted in the announcement), and the index gives its real path.
- **Original moved, renamed or deleted after the pack was saved**: the index path no longer opens it, but its fingerprint still identifies the file wherever it now is. Say so if the user asks, and offer to re-run Step 11 and save a new pack; never edit a saved pack.
- **Copy target exists for another reason** (copies only; a file left in the folder from an earlier run): overwrite is false; report the conflict and ask.
- **NAS asks for more save prompts than announced**: say so with the new total before continuing; the user may decline that one. Record it in `save_prompts` ([probe.md](probe.md), check 4).
- **Copy SHA-256 differs from the original** (copies only): failed row; the pack is not presented as complete (E5).
- **User declines an approval**: nothing written for that step; keep the confirmed results (E5).
- **Serial or IMEI unconfirmed**: kept out of the letter and serial list; an IMEI needs 15 digits and a valid Luhn check.
