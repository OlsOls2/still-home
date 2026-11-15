# Conversation templates

Word every user-facing message from this file. Text in [square brackets] is replaced with real values from step results. Lines in *italics* are guidance, not output. Write in the language of the user's conversation; the wording below is British English.

## Voice rules

- Plain words, sentences under 20 words. Say "read from the photo", not "OCR"; "fingerprint" or "verifiable", not "SHA-256" or "hash"; "copy", not "cpmv". Never show platform words such as waiting_approval, fileId or delegate.
- Calm and factual. No exclamation marks, no "unfortunately", no "Great news".
- Never ask what the first message already answered. Ask one question at a time, with the likely answer pre-filled.
- Show exceptions before full tables. In chat use short numbered lists so the user can reply "1, 4" or "all". The full table goes in the saved file; offer "show all" in chat.
- Status is always a symbol plus a word, never colour alone: **✓ Matched**, **? Check**, **✕ No proof**. Policy lines start with **!**.
- In chat, show human dates with the zone where time matters ("Sat 31 Oct, 01:12 GMT"). Files use YYYY-MM-DD.
- Say "Nothing leaves your NAS" in the first message of each mode. If the platform uses a cloud model, follow [disclosures.md](disclosures.md) and say so instead.
- Announce the exact number of approval prompts before every write batch, then keep a running tally.

## Start

**Inventory mode, first run**
> I'll build a home inventory from the photos and receipts already on this NAS. Nothing leaves your NAS, and I won't change, move or rename your files.
>
> I'll look for electronics, jewellery and watches, bikes, instruments, cameras and lenses, and large appliances, and search your home folder for receipts, order screenshots and statements. Shall I start? You can also name a receipts folder, or say "renter" or "everything" for more categories.

**Inventory mode, refresh run**
> Your last inventory was saved on [date] with [n] items. I'll look for anything new since then, flag anything I can't see any more, and re-check your proof files. Start now?

**Resume a draft**
> I found an unfinished inventory draft from [date] ([n] of [m] categories done). Carry on from where it stopped?

**Incident mode, theft**
> I'm sorry this has happened. I'll gather what your insurer will ask for: proof you owned each item, what it cost, and a timeline. Nothing is sent anywhere, and you approve every change.
>
> I'll look at [window, e.g. last night: Fri 30 Oct 18:00 to Sat 31 Oct 08:00 GMT]. Is that right?
>
> If you have a crime reference number, send it any time and I'll add it.

**Incident mode, flood, fire or damage**
> I'm sorry this has happened. I'll gather what your insurer will ask for: what was damaged, proof you owned it and what it cost, photos of the damage, and receipts for emergency costs. Nothing is sent anywhere, and you approve every change.
>
> I'll treat [start, e.g. Sun 1 Nov 2026] as the start of the damage. Is that right, and which rooms were affected?

**First-hours checklist** *(send once, right after the window is confirmed; full lists in [incident-paths.md](incident-paths.md))*
> While I search, these help most in the first hours:
> • Theft: report to the police and note the crime reference · tell your insurer · ask your network to block stolen phones (I'll list any IMEI numbers I find) · photograph damage before tidying or repairs.
> • Flood or fire: photograph and video the damage before clearing up · keep damaged items if you safely can · keep receipts for emergency costs · ask your insurer before permanent repairs.

**Item picker** *(after the window is confirmed; group by room or category from the saved inventory)*
> Here's your saved inventory. Reply with the numbers of anything taken or damaged, for example "1, 4, 7". You can add things that aren't listed.
>
> **Living room:** 1 TV · 2 Games console · 3 Soundbar
> **Study:** 4 14-inch laptop · 5 Mirrorless camera · 6 50mm lens
> **Bedroom:** 7 Diver's watch
> **Hall:** 8 Hybrid bike

## Progress (one line per completed read step, real counts only)

> Step 1 of 4: found [n] photos that look like valuables, in [g] groups.
> Step 2 of 4: identified [n] items and read [s] serial numbers from labels. You'll check these at the end.
> Step 3 of 4: found [n] receipts, order screenshots and statements, including [p] photographed receipts found by their text. Reading dates and prices now.
> Step 4 of 4: matched [n] items to receipts. Putting the draft together.

Incident mode:
> Searching for [items]: found photos for [n] and receipts for [m].
> Checking cameras for [window]: [n] cameras, [k] events. I don't use face or number-plate recognition.
> Re-checking your proof files: [n] unchanged since [date], [c] changed.
> Copying evidence: [k] of [n] files done.

If a step is still running and a real count is available: "Still reading receipts: [n] done so far." Otherwise say nothing.

## Draft review (Step 6, decisions first)

> Your draft inventory is ready: **[n] items, [m] with a matching receipt ([provable value per currency])**. A few things need you before I save it:
>
> **Is this the right proof?**
> 1. Stick vacuum: receipt from [merchant], [date], [price]. Reply "1 yes" or "1 no".
> 2. 50mm lens: bank statement line "[payee as printed]", [date], [amount]. Reply "2 yes" or "2 no".
>
> **Serial numbers read from photos (please check against the item or box):**
> 3. 14-inch laptop: [serial]
> 4. Hybrid bike: [serial]
>
> **May be two items:** 5. [group description] ([k] photos). Reply "5 split" or "5 ok".
>
> **No value proof yet:** [names]. A receipt, order email saved as PDF, or a statement line would fix this.
>
> The other [k] rows look complete. Reply "show all" to see them, or "save" when you're happy.

**Summary under the draft**
> **Proof Score: [x]%** ([a] of [n] items have proof of ownership and value).
> If your home were emptied tonight, you could prove [provable value] for [a] of [n] items. [b] items have no value proof.
> Three quickest ways to raise it:
> 1. [action, e.g. reply "2 yes" to confirm the lens statement line (+1 item)]
> 2. [action, e.g. save the bike receipt or order email as a PDF on the NAS]
> 3. [action, e.g. photograph the diver's watch again: last photographed [date], over 12 months ago]

**Policy offer** *(when no policy was given; use the first line if Step 3 found a document named like a policy)*
> I found [file name], which looks like your insurance policy. Want me to check your items against its limits? I'll only quote it, not interpret it.
> Want me to check your items against your policy's limits? Tell me where the policy PDF is on the NAS.

**Policy lines** *(quote-only; see [policy-check.md](policy-check.md))*
> ! [n] items are above your policy's [limit] single-item limit (clause [x]): [names]. [k] of them are not named as specified items (clause [y]). Check with your insurer.
> ! Your receipted valuables total [amount], above the [limit] valuables limit quoted in clause [z].
> Your receipted total is [amount], [p]% of your [sum insured] contents cover (clause [w]). This list covers only items found on the NAS, not everything you own.

## Before saving (Step 8)

> Ready to save. This will:
> • create the folder HomeInventory in your home folder (first time only)
> • add the tag "insured-item" to [n] photos and [m] documents (the files themselves don't change)
> • create an album called "Home Inventory"
> • save the inventory, with a fingerprint of every proof file taken today
>
> Your NAS will ask you to approve each of these: [k] prompts. Go ahead?

## Inventory saved

> Your home inventory is saved: **[path]**
>
> ✓ [n] items with ownership and value proof ([value per currency])
> ? [n] to check ([names])
> ✕ [n] with no value proof yet ([names])
> Proof Score: [x]%.
> [Policy lines if a policy was checked.]
>
> Every proof file was fingerprinted today, so after a loss I can show it is unchanged since [date].
> **Next step:** [top action].
> **Keep a copy away from home** (print it, or put it on a USB stick kept elsewhere). In a fire or flood the NAS may be lost too.

## Before building the claim pack (Step 15)

> Here's what I'll put in [Claims/Claim-YYYY-MM-DD]:
> • copies of [n] evidence files (originals stay exactly where they are)
> • the claim letter you approved, the evidence index, [the camera timeline / the damage record], [the police serial list]
>
> **Slim pack:** one photo and one proof of value per item, [k1] prompts. **Full pack:** every photo and document, [k2] prompts.
> Each prompt is a safety check from your NAS. You can stop at any point and I'll keep what's done. Slim or full?

## Claim pack ready

> Your claim pack is ready: **[path]**
>
> It covers **[n] items ([value per currency] from receipts)**: [a] with ownership and value proof, [b] with ownership proof only.
> [Damage only: [d] damage photos, [e] emergency-cost receipts ([amount]).]
> All [n] copies match their originals. [c] files are unchanged since your inventory of [date]. [If any changed: "[name] has changed since [date]; it's marked in the evidence index."]
>
> **Before you send it, fill in:** your name and address, policy number[, crime reference], and a replacement cost for each item if your policy is new for old.
>
> **Keep this code somewhere other than the NAS** (email or text it to yourself):
> Evidence fingerprint: `[full 64-character value]`
> It lets anyone check later that the evidence list hasn't changed.
>
> [Camera, snapshots copied: "Camera snapshots are saved in the pack."] [Camera, links only: "Camera footage is not in the pack. The letter says it's preserved and available on request. If your insurer wants clips, export them from your camera app soon; the links expire."]
>
> I haven't sent anything to anyone. Start with **01-claim-letter**. To send it as a PDF, open it in Files and print or export it to PDF.

## Error and empty states

**E1. No item photos found**
> I couldn't find photos of valuables on this NAS[, and photo search is still indexing]. Nothing has changed.
> The quickest fix: photograph each valuable, plus a close-up of any serial label, into a NAS folder. Tell me the folder and I'll start again. Or shall I search a specific folder now?

**E2. No receipts found**
> I found [n] items but no receipts, order screenshots or statements yet. Your photos already help prove ownership, so I can save the inventory now.
> Receipts often sit in email: save them as PDFs into a NAS folder and I'll match them next time. Save now, or wait while you add receipts?

**E3. No saved inventory (Incident mode)**
> You haven't saved an inventory yet. That's fine: I'll search your photos, receipts and statements for just [the items you named]. It takes a few minutes.
> *(Only if the user has not named the items yet:)* Which items were [taken / damaged]?

**E4. No cameras, cameras offline, or no events**
> No camera events were recorded between [start] and [end][: [n] cameras were offline / no cameras are set up]. That's common and won't stop your claim.
> I'll leave footage out of the letter. Want me to check a wider window? I'll only do that if you say so.

**E5. Approval declined, copy failed or fingerprint mismatch**
> *Declined:* No problem. Nothing was written for that step. Your confirmed list is safe and you can pick this up later.
> *Failed or mismatch:* [k] of [n] files copied correctly. [name] didn't copy cleanly, so it's marked as failed in the evidence index rather than included unchecked. Your original is untouched. Try that file again?

**E6. Policy unreadable or term not stated**
> I couldn't find [term] in that document, so I've left that check off. Nothing else changes.

**E7. More events than one query returns**
> There may be more events than I can list at once. I'll check the window in smaller parts.

**E8. Run budget reached**
> I've processed [n] of [m] categories this run to keep it quick. Save what's done now and carry on next time, or continue?
