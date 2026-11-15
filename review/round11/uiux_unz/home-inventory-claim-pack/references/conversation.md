# Conversation templates

Word every user-facing message from this file. Text in [square brackets] is replaced with real values from step results. Lines in *italics* are guidance, not output. Write in the language of the user's conversation. The wording below is UK English, the default. For US users (a US address, US dollars, a US policy, or US terms in their own words), swap in the US terms from **Wording sets** at the end and write dates US-style ("Mon Oct 26").

## Voice rules

- Plain words, sentences under 20 words. Say "read from the photo", not "OCR"; "fingerprint" or "verifiable", not "SHA-256" or "hash"; "copy", not "cpmv". Never show platform words such as waiting_approval, fileId or delegate.
- Calm and factual. No exclamation marks, no "unfortunately", no "Great news".
- Never ask what the user already said. One question at a time, with the likely answer pre-filled.
- Exceptions before full tables. In chat, short numbered lists, one item per line when there are more than 6, so the user can reply "1, 4", "all ok" or "all". The full table goes in the saved file; offer "show all".
- One reply pattern everywhere: a number plus a word ("2 yes", "5 split", "6 gone"), and an accept-all ("all ok").
- Words before symbols, never colour alone: **Matched ✓**, **Check ?**, **No value proof ✕**, in chat and in saved files. Policy lines start with **Limit:**. List lines start with a number or a word, never a symbol, so a screen reader hears the words first. The month strip is shown only on request ("show strip"); otherwise give the timeline in words.
- In chat, human dates with the zone where time matters ("Thu 29 Oct, 01:12 GMT"). Files use YYYY-MM-DD. Photo dates are "camera date".
- Never show long codes in chat. Show the first and last 8 characters; full values go in files.
- Never show a GPS position or a street. Place is only "at home", "elsewhere" or "place not recorded".
- Say "Nothing leaves your NAS" in the first message of each mode, or "Everything stays on your NAS" in incident mode. If the platform uses a cloud model, follow [disclosures.md](disclosures.md) and say so instead.
- Before every write batch, give the sum and one line per approval prompt; before each prompt, say which one it is (**Approval tally** below). Never say "proven": the insurer decides that. Say "items with both proofs".

## Start

**Inventory mode, first run**
> I'll build a home inventory from the photos and receipts already on this NAS. Nothing leaves your NAS, and I won't change, move or rename your files.
>
> I'll look for electronics, jewellery and watches, bikes, instruments, cameras and lenses, and large appliances, and search your home folder for receipts, order screenshots and statements. Shall I start? You can also name a receipts folder, or say "renter" or "everything" for more categories.
>
> I can only see files in your own NAS account. Photos and receipts in other family members' accounts aren't included unless they're in a shared folder you can open.

**Inventory mode, refresh run**
> Your last inventory was saved on [date] with [n] items. I'll look for anything new, flag anything I can't see any more, and re-check your proof files. Start now?
>
> I can only see files in your own NAS account, plus shared folders you can open.

**Resume a draft**
> I found an unfinished inventory draft from [date] ([n] of [m] categories done). Carry on from where it stopped?

**Home place** *(once, after Step 1, only when photos carry a position; a refresh reuses the answer)*
> Most of your item photos ([k] of [n]) were taken in one place, for example [photo name] from [camera date]. Is that your home? yes / no / I'd rather not use places
>
> *No: ask "Which photo was taken at home?" and use that photo's cell. "I'd rather not": every photo is "place not recorded".*

**Incident mode, theft**
> I'm sorry this has happened. I'll gather what your insurer will ask for: proof you owned each item, what it cost, and a timeline. Everything stays on your NAS. I won't send anything to your insurer or anyone else, and you approve every change.
>
> I'll look at [window, e.g. last night: Wed 28 Oct 18:00 to Thu 29 Oct 08:00 GMT]. Is that right?

**Incident mode, flood, fire or damage**
> I'm sorry this has happened. I'll gather what your insurer will ask for: what was damaged, proof you owned it and what it cost, photos of the damage, and receipts for emergency costs. Everything stays on your NAS. I won't send anything to anyone, and you approve every change.
>
> I'll treat [start, e.g. Mon 26 Oct, 07:30 GMT] as the start of the damage. Is that right?[ If rooms not given: Which rooms were affected?]
>
> *For "overnight", propose yesterday evening and confirm.*

## First hours *(send only the one for this path, as its own message, right after the window is confirmed)*

**First hours: theft**
> While I search, these help most today:
> 1. Report it to the police and keep the crime reference.[ Your policy says: "[quoted theft condition]" (clause [x]).]
> 2. Tell your insurer.[ Your policy asks for notice within [limit] (clause [y]). That's by [date].]
> 3. Ask your network to block any stolen phone or tablet.
> 4. Photograph damage to doors, windows or locks before repairs.
> [If no policy was checked and none was found: "I'm looking for your policy on the NAS as I search. If it only came by email, save the PDF anywhere on the NAS and say "policy". I'll quote its claim deadline and theft conditions."]
> [If a policy file was found: use the **Policy offer** with its name.]

**First hours: flood, fire or damage**
> While I search, these help most today:
> 1. Make it safe first: turn off the water at the stopcock, and the electrics if water is near sockets.
> 2. Photograph and video the damage before clearing up.
> 3. Keep damaged items if you safely can. The insurer may want to see them.
> 4. Keep receipts for emergency costs. Save emailed ones as PDFs to the NAS so I can add them.
> 5. Ask your insurer before permanent repairs.[ Your policy asks for notice within [limit] (clause [y]). That's by [date].]
> [If the NAS may be in the affected room: "6. If your NAS is in the affected room, move it somewhere dry once it is safe to switch it off."]

**To block now** *(straight after the picker, when a picked item has a user-confirmed IMEI or serial)*
> **To block now:** [item]: IMEI [15 digits]. Give this to your network or the maker. It's also in the police serial list.

**Inventory fingerprint check** *(once, when a saved inventory was found)*
> Your inventory from [date] has a fingerprint starting **[first 8]** and ending **[last 8]**. If you emailed yourself the inventory or kept its printed summary, does the fingerprint there match? yes / no / I didn't keep one. Nothing else is needed now.
>
> *No:* Your copy doesn't match this inventory. I'll still build the pack and note "inventory not checked" on the cover. Your claim can go ahead.

## Choosing items

**Item picker** *(grouped by category; the inventory does not record rooms)*
> Here's your saved inventory. Reply with the numbers of anything [taken / damaged], for example "1, 4". You can add things that aren't listed.
>
> **Electronics:** 1 55in TV · 2 14-inch laptop · 3 Handheld games console
> **Cameras and lenses:** 4 Mirrorless camera · 5 50mm lens
> **Jewellery and watches:** 6 Diver's watch
> **Bicycles:** 7 Hybrid bike
>
> *More than 6 items: one per line.*

**Everything offer** *(damage path, once, with the picker)*
> Floods and fires usually damage more than valuables. Want me to look for furniture, rugs, beds, books and clothes too? Say "everything", or name things to add.

**More than 10 named items**
> I'll search for 10 items at a time so each gets a proper look. Starting with [first 10]. I'll do the rest straight after.

**Fitted items named** *(damage path)*
> I'll list [units, flooring, worktops] separately in the damage record, so you can give them to whichever policy covers them.

## Incident details *(once, after the picker; skip any line already answered; unanswered lines are written as "not given")*

**Theft details**
> A few details for the letter. Answer what you know and skip the rest. I'll write "not given" for those.
> a. When did you find it? (for example "Thu 7:30am")
> b. How did they get in? (for example back door, window, not known)
> c. Was anything forced or broken? yes / no / not sure
> d. Have the police been? yes / not yet
> e. Have you told your insurer? yes / not yet
> f. Where were the items? in the home / shed or garage / away from home
> One line is fine, like "7:30am, back door, yes, yes, not yet, home". Send the crime reference any time and I'll add it.
>
> *Shed or garage, or away from home: add the quoted outbuildings or away-from-home limit to the decisions in Step 13.*

**Damage details**
> A few details for the damage record. Answer what you know and skip the rest.
> a. What caused it, in your words? (for example "pipe under the sink burst")
> b. When did you first notice it?
> c. How far did it spread? (for example "whole kitchen floor, 2 cm deep")
> d. Are you keeping the damaged items for the insurer to see? yes / no / some
> e. Any emergency work done yet? (for example "plumber capped the pipe")

## Room Recall

**Offer: fire or flood** *(after the picker)*
> Your everyday photos may show what was in the [room, e.g. living room], even things you never listed. Want me to check? I'll look at up to 6 photos taken at home in the year before [the fire / the flood], so at most 6 image checks per room. Name other rooms if you like (up to 5).
> Photos with people in them: use them only to date things, or skip them? use / skip *(skip: the image check still sees a photo once before dropping it, because I don't use face recognition to spot people in advance.)*

**Offer: burglary** *(after the picker)*
> Not sure everything that was taken is on the list? If you have photos of the [room, e.g. study] from before, I can compare them with one you take now, and show what's missing for you to tick. Up to 6 photos per room, so at most 6 image checks per room. Want me to?
> Photos with people in them: use them only to date things, or skip them? use / skip

**Result: fire or flood** *(one block per room)*
> Here's what your photos of the [room] show, from [k] photos taken at home between [date] and [date]:
>
> **On your inventory ✓**
> 1. 55in TV · seen 25 Dec 2025 to 19 Jul 2026 · 3 photos
> 2. Handheld games console · seen 25 Dec 2025
>
> **Seen in your photos, not on your inventory +**
> 3. Soundbar (brand not visible) · first seen 25 Dec 2025, last seen 19 Jul 2026 · best photo [photo name]
> 4. Stand mixer (brand not visible) · seen 17 May 2026 · best photo [photo name]
>
> **Unsure ?** (shown only, never added)
> Small black device on the coffee table · [photo name]
>
> **Not used**
> [photo name] shows a person: used only to date what's in the room, and kept out of the pack. [photo name] was taken away from home. [photo name] was taken after [the fire] started.
>
> Reply with the numbers to add from the second list, for example "3, 4". Nothing is added until you tick it. Each ticked item then gets the same receipt and statement search as the rest of the claim.

**Result: burglary, before and after**
> I compared [k] photos of the [room] from before [start] with [m] taken since. **Was there before, not in your after photo.** Tick anything that was taken:
> 1. TV · seen 13 Sep 2026 · on your inventory as 55in TV: check it's the same one · tick?
> 2. Handheld games console · seen 13 Sep 2026 · on your inventory · tick?
> Still there: 14-inch laptop.
> Nothing is marked as stolen until you tick it. Reply with the numbers that were taken, for example "1, 2".
>
> *No "after" photos: "If you take a photo or two of the [room] now, I can compare it with how it looked before. Or pick from the list instead."*

**Progress between rooms**
> [Room] done: [a] on your inventory, [b] not listed, [c] unsure. Next: [room]. ([r] of [t] rooms)

## Damage photos *(after Step 12b)*

> I found [n] photos taken since [start], in [s] sessions:
> 1. Mon 26 Oct, 10:12–10:16: 3 photos
> 2. Mon 26 Oct, 18:40: 2 photos
> Reply with the sessions that show the damage, for example "1". I'll leave the rest out.
> And [b] photos of the [rooms] from before [start]. Use them all to show how it looked? yes / let me choose

## Progress (one line per completed read step, real counts only)

> Step 1 of 4: found [n] photos that look like valuables, in [g] groups.
> Step 2 of 4: identified [n] items and read [s] serial numbers from labels. You'll check these at the end.
> Step 3 of 4: found [n] receipts, order screenshots and statements, including [p] photographed receipts found by their text. Reading dates and prices now.
> Step 4 of 4: matched [n] items to receipts and checked when each was last photographed at home. Putting the draft together.

Incident mode:
> Searching for [items]: found photos for [n] and receipts for [m].
> Seen at home: [item] in [k] of the 12 months before the loss, last at home [date]. *(One line per item, with or without an inventory.)*
> *(Any claimed item with no photo at home in those 12 months, said once, plainly; add "your most valuable item here" when it is the highest-priced claimed item:)* [Item]: no photo at home in the last 12 months; the last one is from [date]. That's the weakest proof in this claim[, for your most valuable item here]. [It is named on your policy as a specified item. ]Other things that help: a card statement, an earlier photo with the box, or a valuation. If you have one, save it anywhere on the NAS and say "add proof".
> *Example: "Diver's watch: no photo at home in the last 12 months; the last one is from 3 Jan 2023. That's the weakest proof in this claim, for your most valuable item here. It is named on your policy as a specified item. Other things that help: a card statement, an earlier photo with the box, or a valuation."*
> Checking cameras for [window]: [n] cameras, [k] events. I don't use face or number-plate recognition.
> Re-checking your proof files: [n] unchanged since [date], [c] changed.
> Copying evidence (copies only): [k] of [n] files done.

If a step is still running and a real count is available: "Still reading receipts: [n] done so far." Otherwise say nothing.

## Draft review (Step 6, decisions first)

> Your draft inventory is ready: **[n] items, [m] with a matching receipt ([value per currency])**. Check the list below. Reply **"all ok"** to accept it as shown, or reply with just the numbers to change.
>
> **Is this the right proof?**
> 1. Stick vacuum: receipt from [merchant], [date], [price].
> 2. 50mm lens: bank statement line "[payee as printed]", [date], [amount]. Reply "2 yes" or "2 no".
>
> **Serial numbers read from photos** (check them against the item or box; if one is wrong, reply its number and the right serial):
> 3. 14-inch laptop: [serial]
>
> **May be two items:** 4. [description] ([k] photos). Reply "4 split" if it is.
>
> *(Two items of one type)* **Told apart by colour:** 5. [type]: [colour 1] and [colour 2]. Reply "5 wrong" if the split is wrong.
>
> *(Refresh only)* **Not seen this run:** 6. [item], last photo [date]. Reply "6 gone" if you no longer have it; otherwise I'll keep it.
>
> *(Refresh only)* **Bought since last time, no photo yet:** [items from receipts]. A quick photo of each adds them.
>
> **No value proof yet:** [names]. A receipt or order email saved as a PDF fixes this. No receipt? A card statement line, the shop's order history, a registration or warranty email, a valuation or a photo of the box with its price label also show value.

**Summary under the draft**
> **Proof Score: [x]%** ([a] of [n] items have both proofs: ownership and value). This is how much proof you have, not a payout estimate.
> If your home were emptied tonight, you could prove [provable value] for [a] of [n] items. [b] items have no value proof.
> **Seen at home:** [k] items photographed at home in the last 12 months. [item] was last photographed at home on [date].
> Three quickest ways to raise it:
> 1. [action, e.g. reply "2 yes" to confirm the lens statement line (+1 item, Proof Score 92%)]
> 2. [action, e.g. photograph the diver's watch again: last photo at home [date], over 12 months ago]
> 3. [action, e.g. save the bike receipt, or a card statement line, as a PDF on the NAS]

*(Refresh only, under the summary)*
> Since [previous date]: [x] new items, [y] not seen, [z] bought since last time, Proof Score [p0]% → [p1]%, provable value [v0] → [v1].

**Possession Timeline** *(words first, one line per item)*
> [Item]: seen at home in [k] of the last 12 months; not seen in [months with no photo at home]. Last at home [date].
> *Example: "14-inch laptop: seen at home in 11 of the last 12 months; not seen in April. Last at home 18 Oct 2026."*
>
> *Only on "show strip" (and in the saved file, after the words):* [Item] months: ■ ■ ■ – ■ ■ ■ ■ ■ ○ ○ ? · key: ■ at home · ○ elsewhere only · ? place not recorded · – no photo.

**Policy offer** *(when no policy was given; first line if Step 3 found a document named like a policy)*
> I found [file name], which looks like your insurance policy. Want me to check your items against its limits? I'll only quote it, not interpret it.
> *(Nothing found by name:)* Want me to check your items against your policy's limits? If it only came by email, save the PDF anywhere on the NAS and say "policy".

**Policy lines** *(quote-only; see [policy-check.md](policy-check.md))*
> **Limit:** [n] items are above your policy's [limit] single-item limit (clause [x]): [names]. [k] of them are not named on your policy as specified items, the high-value items listed by name (clause [y]). Check with your insurer.
> **Limit:** Your receipted valuables total [amount], above the [limit] valuables limit quoted in clause [z].
> Your receipted total is [amount], [p]% of your [sum insured] contents cover (clause [w]). This list covers only items found on the NAS, not everything you own.
> Excess [amount] (clause [e]). Claims must be reported within [limit] (clause [n]). Outbuildings [limit] (clause [o]). Away from home [limit] (clause [a]).
> With a claim your insurer asks for (clause [r]): [quoted list].
> *(Incident mode)* Cover for [flood / fire / theft]: "[quoted cover or exclusion]" (clause [c]). [Signed proof of loss due: "[quoted deadline]" (clause [p]).] *Quoted only; if the peril is "not stated", say so and suggest asking the insurer.*

**Specified-items list offer** *(when items are above the single-item limit and not specified)*
> Want a short list you can send your insurer, asking them to add [names] as specified items? It shows each item's receipt price, receipt and photo. Saving it is one approval. I won't send it; you choose whether to.

**Receipts album offer** *(first run only, with the save)*
> Want an album called **Receipts to file** that collects photos with a till total on them? Snap receipts at the till, and next time I start there. It's one extra approval.

## Before saving (Step 8)

> Before I save: the album and the tag may be visible to others who can open your photos on this NAS. Say "file only" to keep just the inventory file in your home folder.
>
> Ready to save. Your NAS will ask you to approve [k] steps, in this order:
> 1. Create the folder HomeInventory *(first time only)*
> 2. Create the tag "insured-item" *(first time only)*
> 3. Add that tag to [n] photos and [m] documents, so I can find your proof fast after a loss. The files themselves don't change.
> 4. Create the album "Home Inventory" with [n] photos
> 5. Create the album "Receipts to file" *(only if you said yes)*
> 6. Save the inventory file
> Go ahead?

**Album exists (refresh)**
> Your album "Home Inventory" already exists, and I don't change existing albums. Create "Home Inventory [YYYY]" for this year's photos? yes / no album this time

## Inventory saved

> Your home inventory is saved: **[path]**
>
> Matched ✓: [n] items with ownership and value proof ([value per currency])
> Check ?: [n] to check ([names])
> No value proof ✕: [n] items ([names])
> Proof Score: [x]%. This is how much proof you have, not a payout estimate.
> [Policy lines if a policy was checked.]
>
> **One thing to do now:** email this inventory file to yourself. That single email is your copy away from home and a dated record that this list existed today.
> 1. Open the file [file name] in the UGREEN app on your phone, or in the NAS web page on a computer. It's in [HomeInventory folder path].
> 2. Use the app's share option to send it to your email, or download it and attach it to an email to yourself. *(Exact menu names: pending NAS validation.)*
> 3. Send it with a subject you'll find again, like "Home inventory [date]".
> Can't email it? I can save a one-page summary to print and keep with your policy papers. It's one approval. Want it?
> [If the NAS may sit in a basement or a room that could flood, once: "If your NAS is somewhere that could flood, that emailed copy matters even more: it's the one that survives."]
> [If the receipts album was made: "From now on, photos with a till total land in **Receipts to file**."]
> [If a renewal date is known: "Your policy renews on [date]. Say "update my home inventory" in the week before, from [date − 7 days], so your limits check is current."]
> **Next step:** [top action].

## Renewal Watch

**Files** *(when the user asks, or two policy years were found)*
> I found [file A] ([period A]) and [file B] ([period B]). Compare last year's with this year's? I'll only quote them.

**Renewal date** *(pre-filled from the quoted period; ask only to confirm)*
> Your policy's period ends on [date], so it renews on [date + 1]. Is that right?

**Result**
> Here's what changed between [period A] and [period B] (quoted, not advice):
> **Limit:** Single-item limit [old] → [new] (clause [x]). Now above it and not specified: [items with prices].
> **Limit:** Valuables limit [old] → [new] (clause [y]). Your unspecified valuables total [amount].
> Excess [old] → [new] (clause [z]). Claim notice [old] → [new] (clause [n]). [Other changed terms.]
> Unchanged: [terms].
> Say "update my home inventory" in the week before [renewal date], from [date − 7 days], so this stays current. Save this comparison? It's one approval.

## Approval tally *(every write batch)*

**Announce** *(once, before the first prompt; the parts add up to the total)*
> Your NAS will ask for **1 folder + 3 documents = 4 approvals**, under a minute.

**Before each prompt**
> Approval 2 of 4 · saving 01-claim-letter.

*With copies:* "Approval 5 of 11 · copying E04 Watch receipt. Your original stays put."

**Name clash** *(copies only; announced with the sum)*
> Two files are both called [receipt.pdf], so the copy of the second goes in its own folder, evidence/[E05]. That's one extra approval: [12] in total.

**The NAS asks for more than announced**
> Your NAS asked for one more approval than I said, to [save the letter draft]. That makes [5] in total. Approve it, or decline and I'll carry on without it.

**Resume after a stop**
> [k] of [n] approvals done, and they're kept. Say "carry on with my claim" and I'll start at approval [k + 1].

## Decisions before the claim pack (Step 13)

> E[x] is a full bank statement, so the insurer would see every payment on those pages. Include it, or leave it out and send just that page yourself? include / leave out

> [Item] was kept in the [shed / garage / away from home]. Your policy caps that at [limit] (clause [c]). I'll note it in the decisions only; the letter just lists the item.

**Letter review (Step 14)**
> Here's the part of the letter in your words:
> "[circumstances or damage paragraph]"
> Everything else is the list you've confirmed. Reply "ok", or tell me what to change.

## Before building the claim pack (Step 15)

> Here's what I'll put in **[Claims/Claim-YYYY-MM-DD]**: the claim letter, the evidence index and [the incident record (camera events and the police serial list) / the damage record].
> Quick pack: [4] approvals (1 folder + 3 documents). Your [7] files stay where they are, each listed with its fingerprint.
> Want copies of the [7] files in the pack too? That's [7] more approvals ([11] in all)[, plus [c] for files with the same name].
> [If the letter draft may prompt: "Your NAS may ask once more, to save the letter draft."] You can stop at any point and I'll keep what's done.

Example (T9 burglary, 7 files):
> Quick pack: 4 approvals (1 folder + 3 documents). Your 7 files stay where they are, each listed with its fingerprint. Want copies of the 7 files in the pack too? That's 7 more approvals (11 in all).

**Copies asked for after the pack is saved**
> I'll add an evidence folder with copies of the [7] files and a short copy record: **1 folder + [7] copies + 1 document = [9] approvals**. Your originals stay where they are.

## Claim pack ready

> Your claim pack is ready: **[path]**
>
> It covers **[n] items ([value per currency] from receipts)**: [a] with ownership and value proof, [b] with ownership proof only.
> [Damage only: [d] damage photos, [e] emergency-cost receipts ([amount]).]
> I re-checked all [n] files where they are on your NAS: [c] are unchanged since your inventory of [date].[ With copies: "All [n] copies match their originals."] [If any changed: "[name] has changed since [date]; it's marked in the evidence index."]
>
> **Your insurer asks for** (clause [r]): list of items ✓ · proof of ownership and value ✓ · photos of damage [✓ / ✕] · emergency receipts [✓ / ✕] · crime reference: [you add].
> **Tell your insurer by [date]** (clause [n], [limit] from [incident start]).
> **Before you send it, fill in** the lines marked "you add": your name and address, policy number[, crime reference], a replacement cost for each item if your policy is new for old, and how you'd like to be paid if the form asks.
>
> [Camera, snapshots saved: "Camera snapshots are listed in the evidence index with their NAS paths."] [Camera, links only: "Camera footage is not in the pack. The letter says it's preserved and available on request. If your insurer wants clips, export them from your camera app soon; the links expire."]
>
> Your files stay where they are; 02-evidence-index lists each one with its path and fingerprint, so attach those files when you send the pack.[ No copies: "Want copies in the pack after all? That's [n + 2] approvals."]
> When you send the pack, your insurer's copy becomes your dated record. To keep your own as well, email yourself 02-evidence-index.
> I haven't sent anything to anyone. Start with **01-claim-letter**. [If writing saved a file: "The draft is also saved as [returned file name]."]

## Error and empty states

**E1. No item photos found**
> I couldn't find photos of valuables on this NAS[, and photo search is still indexing]. Nothing has changed.
> The quickest fix: photograph each valuable, plus a close-up of any serial label, into a NAS folder. Tell me the folder and I'll start again.

**E2. No receipts found**
> I found [n] items but no receipts, order screenshots or statements yet. Your photos already help prove ownership, so I can save the inventory now.
> Receipts often sit in email: save them as PDFs into a NAS folder and I'll match them next time. Save now, or wait while you add receipts?

**E3. No saved inventory (Incident mode)**
> You haven't saved an inventory yet. That's fine: I'll search your photos, receipts and statements for just [the items you named]. It takes a few minutes.
> *(Only if the user has not named the items yet:)* Which items were [taken / damaged]? Or say "room" and I'll rebuild a room from your photos.

**E4a. No cameras set up**
> No cameras are set up, so I'll leave footage out. That won't stop your claim.

**E4b. Cameras set up, but offline or no events**
> No camera events were recorded between [start] and [end][: [n] cameras were offline]. That's common and won't stop your claim. I'll leave footage out of the letter. Want me to check a wider window? I'll only do that if you say so.

**E5. Approval declined, copy failed or fingerprint mismatch**
> *Declined:* No problem. Nothing was written for that step. Your confirmed list is safe. Say "carry on with my claim" (or "carry on with my inventory") whenever you're ready.
> *Failed or mismatch:* [k] of [n] files copied correctly. [name] didn't copy cleanly, so it's marked as failed in the evidence index rather than included unchecked. Your original is untouched. Try that file again?

**E6. Policy unreadable or term not stated**
> I couldn't find [term] in that document, so I've left that check off. Nothing else changes.

**E7. More events than one query returns**
> There may be more events than I can list at once. I'll check the window in smaller parts.

**E8. Run budget reached**
> I've processed [n] of [m] [categories / rooms] this run to keep it quick. Save what's done now and carry on next time, or continue?

**E9. No photos of a room**
> I couldn't find photos of the [room], by scene or by object search. Nothing has changed.
> If you keep photos of that room in a folder, tell me the folder and I'll look there, or name two things that are always in that room. Or say "skip" and I'll carry on with the items you name.

**E10. No photo places recorded**
> Your photos don't record where they were taken, so I'll use the camera date only and mark each one "place not recorded".

## Wording sets

UK is the default. For US users, use the US term everywhere: chat, the letter and the saved files.

| UK (default) | US |
| --- | --- |
| excess | deductible |
| specified items | scheduled items (scheduled personal property) |
| claim form, list of items | proof of loss |
| crime reference number | police report number |
| stopcock | water shut-off valve |
| new for old | replacement cost |
| indemnity | actual cash value (ACV) |
| contents cover | personal property coverage |
| Mon 26 Oct | Mon Oct 26 |

US users get the same quote-only policy check, including the two incident questions: whether this kind of loss is covered (flood is often excluded from a standard US homeowners policy) and when a signed proof of loss is due.
