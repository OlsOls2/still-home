# Conversation templates

Default-path wording (probe line, opening, home place, first proof, sweep progress, Tonight Check, draft, inventory save, E1, E2, E8, E10) is in [default-path.md](default-path.md), which wins if the two ever differ. This file is read only for a branch: incident mode, Room Recall, Proof Check, Renewal Watch, policy lines, US wording or a message default-path.md does not cover. Text in [square brackets] is replaced with real values from step results. Lines in *italics* are guidance, not output. Write in the language of the user's conversation. UK English is the default. For US users (a US address, US dollars, a US policy, or US terms in their own words), swap in the US terms from **Wording sets** at the end and write dates US-style ("Fri Nov 27").

Worked examples with the synthetic test library are in [validation.md](validation.md), for reviewers; they are not read during a run, and no example value is ever copied into a reply.

## Voice rules

- Plain words, sentences under 20 words. Say "read from the photo", not "OCR"; "copy", not "cpmv". Never show platform words such as waiting_approval, fileId or delegate.
- **Save prompt**, never "approval", in anything the user reads. A save prompt is the NAS asking the user to allow one change.
- **File fingerprint**: the first time in a conversation, say "a file fingerprint (SHA-256) that shows the file hasn't changed". After that, "fingerprint". Never call it proof for the insurer; it shows a file is unchanged since the inventory date.
- **Off-NAS copy**: after every save, once: "Keep a copy off the NAS (USB or cloud) so it stays safe if the NAS is stolen or damaged."
- Calm and factual. No exclamation marks, no "unfortunately", no "Great news".
- Never ask what the user already said. One question at a time, with the likely answer pre-filled.
- Exceptions before full tables. In chat, short numbered lists, one item per line when there are more than 6, so the user can reply "1, 4", "all ok" or "all". The full table goes in the saved file; offer "show all".
- One reply pattern everywhere: a number plus a word ("2 yes", "5 split", "6 gone"), and an accept-all ("all ok"). Only one numbered list per message; other lists use bullets (or letters A, B in Draft Review when a numbered weekend-fix list appears in the same message).
- Words before symbols, never colour alone: **Matched ✓**, **Check ?**, **No value proof ✕**, in chat and in saved files. Policy lines start with **Limit:**. List lines start with a number or a word, never a symbol.
- **Dates**: in chat always human dates: "Sun 18 Oct", with the year when it is not this year ("3 Jan 2023"), and the zone where time matters ("Thu 29 Oct, 01:12 GMT"). Saved files use YYYY-MM-DD. Photo dates are "camera date".
- Never show long codes in chat. Show the first and last 8 characters; full values go in files.
- Never show a GPS position or a street. Place is only "at home", "at home (session-anchored)", "elsewhere" or "place not recorded".
- **Privacy line**: "Nothing leaves your NAS, and I won't change your files." only when the user has said the NAS assistant uses its on-device model (`model: on-device (user said)`). Otherwise the neutral line: "I won't change your files or send anything to anyone. Ask "where does my data go?" any time." That question is answered from [disclosures.md](disclosures.md). Incident form: "Everything stays on your NAS." with the on-device model, otherwise "I won't change your files."
- Never say "proven": the insurer decides that. Say "items with both proofs". The Proof Score is "how much proof you have, not a payout estimate".
- Never promise a time or a speed. Say "before anything is saved".
- **Indexing**: when health says indexing is not complete, add once, under the result: "Photo search is still indexing, so results may be incomplete."

## Probe line *(first run only, before the opening; nothing else about the probe unless asked)*

> Checked what this NAS supports: 4 checks now, 1 more at your first save.

*If the user asks "what did you check?": one plain line per check from [probe.md](probe.md), never field values or paths.*

## Opening *(question first, short)*

**First run, any wording** ("What can Still Home do?", "make a list of my valuables", "am I underinsured")
> If your home burned tonight, what could you prove? Let's start with one thing. What's the one thing you'd hate most to lose?
>
> [Privacy line.][ I found [policy file name] and will quote its single-item limit; say "skip policy" if you'd rather I didn't.]

*Then wait. The family-account note comes with the sweep offer, not here.*

**Not an insurable item** *(photos, a pet, a person, memories, or an heirloom with no receipt)*
> [Photos / Your pet / That] can't be given a price, and I'm sorry if it's the thing that matters most. I can check the things that hold or protect it. Which item would cost most to replace, like a laptop, a camera or jewellery?

*An heirloom ring or watch is an item: carry on with it; a missing receipt is said, never estimated.*

**Saved inventory found** (Proof Check)
> Your last check was on [human date], with [n] items. Want to see what changed since then?

**Resume a draft**
> I found an unfinished inventory from [human date] ([n] of [m] categories done). Carry on from where it stopped?

**Which home** *(only when inventories for more than one home exist; pre-filled with the one used last)*
> Which home? [Flat] / [Mum's house] / Home (no label)

**Home label** *(only when the user brings up another home)*
> Call this home "[label from their words]"? Its inventory gets its own folder, and your first one stays where it is.

## Home place *(Step H: before the first proof, only when photos carry a position and no home is saved)*

> Most photos of your [item] ([k] of [n]) were taken in one place, for example [photo name] from [camera date]. Is that your home? yes / no / I'd rather not use places

*No: ask "Which photo was taken at home?" "I'd rather not": every photo is "place not recorded". With no positions at all, nothing is asked; E10 is said once with the first proof.*

## First proof *(one item, before any save)*

> First proof: your [item]
> Seen at home: [k] of 12 months ([first month] to [last month])[, no photo in [months]], last at home [human date]
> [month strip, 12 cells, only when the platform shows a fixed-width line]
> Receipt: [amount as printed] · [merchant] · [human purchase date] · [file name]
> [Only after a policy read, and only when over the limit:] Limit check: over your [limit] single-item limit (clause [x]), [not specified on your policy / named on your policy as a specified item].
> Nothing has been saved. Want the same for everything else? The full sweep reads only until you say save.

*No positions: "Photographed in [k] of 12 months (place not recorded)" replaces the seen-at-home line. Not found: "I couldn't find photos of your [item]. Is there another word for it, or a folder it's in? Or I can do everything else now." No receipt: "Receipt: none found on your NAS yet. A card statement line or the shop's order history also shows value." Never a price estimate.*

**Sweep offer**: [default-path.md](default-path.md).

## Progress

Sweep progress, the Tonight Check shown after the first 4 items (with "Say "more" to check the other [n − 4]." and the Room Recall line), and the line after each later batch: [default-path.md](default-path.md), Sweep progress.

## Tonight Check *(headline of the sweep, top of the draft; the only template for it)*

> Tonight Check · [human date]
> If your home burned tonight, you could prove [provable value] for [a] of [n] items.
> [o] items over your single-item limit and not specified ([value])[; your [item] is already specified, for each item over the limit that the schedule names].
> [Your unspecified valuables total [amount], above your [limit] valuables limit (clause [z]).]
> 3 things to do this weekend:
> 1. [action 1, with the Proof Score it reaches]
> 2. [action 2]
> 3. [action 3]
> Proof Score [p]%. This is how much proof you have, not a payout estimate.

*Rules and line conditions: [tonight-check.md](tonight-check.md). No policy read: leave both limit lines out and offer the policy after the draft. Fewer than 3 actions: "2 things to do this weekend". None: "Nothing to fix this weekend." No value proof at all: "You can show you own [n] items, but none has value proof yet."*

## Draft review (Step 6, under the Tonight Check, decisions first)

> Here's the draft: **[n] items, [m] with a matching receipt**. Reply **"all ok"** to accept it, or reply with just the numbers to change.
>
> **Is this the right proof?**
> 1. [item]: bank statement line "[payee as printed]", [date], [amount]. Reply "1 yes" or "1 no".
>
> **Serial numbers read from photos** (check them against the item or box; if one is wrong, reply its number and the right serial):
> 2. [item]: [serial]
>
> **May be two items:** 3. [description] ([k] photos). Reply "3 split" if it is.
>
> *(Two items of one type)* **Told apart by colour:** 4. [type]: [colour 1] and [colour 2]. Reply "4 wrong" if the split is wrong.
>
> **No value proof yet:** [names]. A receipt or order email saved as a PDF fixes this. No receipt? A card statement line, the shop's order history, a registration or warranty email, a valuation or a photo of the box with its price label also show value.

**Possession Timeline** *(words first, one line per item, on "show timeline")*
> [Item]: seen at home in [k] of the last 12 months; not seen in [months]. Last at home [date].
> *Only on "show strip" (and in the saved file, after the words):* [Item] months: ■ ■ ■ – ■ ■ ■ ■ ■ ○ ○ ? · key: ■ at home · ○ elsewhere only · ? place not recorded · – no photo.

**Policy offer** *(after the draft, when no policy was read)*
> I found [file name], which looks like your insurance policy. Want me to check your items against its limits? I'll only quote it, not interpret it.
> *(Nothing found by name:)* Want me to check your items against your policy's limits? If it only came by email, save the PDF anywhere on the NAS and say "policy".

**Policy lines** *(quote-only; see [policy-check.md](policy-check.md))*
> **Limit:** [n] items are above your policy's [limit] single-item limit (clause [x]): [names]. [k] of them are not named on your policy as specified items, the high-value items listed by name (clause [y]). Check with your insurer.
> **Limit:** Your receipted valuables total [amount], above the [limit] valuables limit quoted in clause [z].
> Your receipted total is [amount], [p]% of your [sum insured] contents cover (clause [w]). This list covers only items found on the NAS, not everything you own.
> Excess [amount] (clause [e]). Claims must be reported within [limit] (clause [n]). Outbuildings [limit] (clause [o]). Away from home [limit] (clause [a]).
> With a claim your insurer asks for (clause [r]): [quoted list].
> *(Incident mode)* Cover for [flood / fire / theft]: "[quoted cover or exclusion]" (clause [c]). [Signed proof of loss due: "[quoted deadline]" (clause [p]).] *Quoted only; if "not stated", say so and suggest asking the insurer.*

**Specified-items list offer** *(when items are above the single-item limit and not specified)*
> Want a short list you can send your insurer, asking them to add [names] as specified items? It shows each item's receipt price, receipt and photo. Saving it is one save prompt. I won't send it; you choose whether to.

**Receipts album offer** *(first run only, with the save, and only if the probe found receipts by their text)*
> Want an album called **Receipts to file** that collects photos with a till total on them? Snap receipts at the till, and next time I start there. It's one more save prompt.

## Saving the inventory (Step 8)

> Before I save: the album and the tag may be visible to others who can open your photos on this NAS. Say "file only" to keep just the inventory file.
>
> Save this inventory? Your NAS will show 1 folder + 1 tag + 1 tagging + 1 album + [d] document[s] = [k] save prompts. *([d] is 2 when the inventory is saved in two parts.)*
> 1. Create the folder HomeInventory *(first time only; Still Home/[label] for a labelled home)*
> 2. Create the tag "insured-item" *(first time only)*
> 3. Tag [n] photos and [m] documents, so I can find your proof fast after a loss. The files themselves don't change.
> 4. Create the album "Home Inventory" with [n] photos
> 5. Save the inventory file *(and 6. save its part 2, when it is saved in two parts)*
> *(Receipts album accepted: add "Create the album Receipts to file", 6 save prompts, 7 when the inventory is saved in two parts.)*

**Before each prompt**
> Save prompt [i] of [k] · [what].

**Album exists (Proof Check)**
> Your album "Home Inventory" already exists, and I don't change existing albums. Create "Home Inventory [YYYY]" for this year's photos? yes / no album this time

## Inventory saved *(figures from the totals re-read of the saved file)*

> Saved [file name]. Keep a copy off the NAS (USB or cloud) so it stays safe if the NAS is stolen or damaged.
>
> Matched ✓: [n] items with ownership and value proof ([value per currency])
> Check ?: [n] to check ([names])
> No value proof ✕: [n] items ([names])
> Each proof file now has a file fingerprint (SHA-256) that shows the file hasn't changed since today.
> **Next step:** [top action].
> Next month, ask me "What changed since my last check?"

*Re-read differs from the draft: "Read back from the saved file: [value] for [a] of [n] items. That differs from the draft because of [rows]; the saved file is what counts." Once, on request or if the user has no USB or cloud: "To copy it: open [file name] in File Manager, in [folder path], and download or share it to a USB drive, cloud storage or your email. Or I can save a one-page summary to print (one save prompt)." NAS in a place that could flood, once: "If your NAS is somewhere that could flood, the off-NAS copy is the one that survives." Renewal date known: "Your policy renews on [human date]. Ask me "what changed since my last check?" from [human date − 7 days], so your limits check is current." Receipts album made: "From now on, photos with a till total land in **Receipts to file**."*

## Proof Check *(come back monthly; deltas only, the only template for it)*

> Since your last check on [human date]:
> - New purchase to photograph: [item] ([price], receipt [file name]). A quick photo adds it.
> - Now 12 months without a photo at home: [item] (last at home [human date]).
> - Proof Score [p0]% → [p1]%.

*Each line appears only when it has something in it; the Proof Score line always. Nothing changed: "Nothing new since [human date]. Proof Score [p]%." Then offer the save with its count (2 or 3 save prompts, +1 when the inventory is saved in two parts). A file changed since the baseline: "[name] has changed since [human date]. I've kept it and marked it." Close with "Ask me again next month." Offer a monthly run only if UGOS scheduling is confirmed; never say a run is scheduled otherwise.*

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
> Ask me "what changed since my last check?" from [date − 7 days], so this stays current. Save this comparison? It's one save prompt.


## Incident mode

### Burglary fast lane *(4 replies; the save-prompt sum is announced before reply 4)*

The user's first message is reply 1 when it says what happened and when. Otherwise ask one question: "I'm sorry this has happened. What happened, and when were things last as normal?"

**After reply 1** *(one message: window, items, first hours, question last)*
> I'm sorry. Window: [human start] to [human end] [zone]. From your inventory:
> 1. [item] · [price]
> 2. [item] · [price]
>
> [Privacy line, incident form.] I won't send anything to your insurer or anyone else.
> While I build the pack, these help most today:
> - Report it to the police and keep the crime reference.
> - Tell your insurer[ by [human date] (clause [n])].
> - Ask your network to block any stolen phone or tablet.
> - Photograph damage to doors, windows or locks before repairs.
> [To block now: [item]: IMEI [15 digits]. Give this to your network or the maker.]
>
> Are these the [n] items taken? Reply "yes", or give the numbers, or add anything missing.

*No inventory: "You haven't saved an inventory yet, so I searched your photos and receipts for the items you named:" then the same numbered list with what was found, "value needed" where no value proof was found. If Step H applies, the question becomes: "Most of these photos were taken in one place, for example [photo name] from [camera date]. If that's your home and these are the [n] items, reply "yes"." A "yes" confirms items, window and home; "not home" or "no places" are answered in the next message without an extra question.*

**After reply 2** *(one line of proof per item, then the crime reference)*
> [Item]: receipt [price], seen at home [k] of the 12 months before, last at home [human date].
> *(Weakest proof, said once and plainly; add "your most valuable item here" when it is the highest-priced item:)* [Item]: no photo at home in the last 12 months; the last one is from [human date]. That's the weakest proof in this claim[, for your most valuable item here].[ It is named in your schedule as a specified item.] A card statement, an earlier photo with the box, or a valuation also helps; save one on the NAS any time and say "add proof".
> Crime reference number? Or say "later".

**After reply 3** *(the pack and its count; links only by default; copies are offered only here)*
> Quick pack for [total re-read from your inventory]: 01-claim-letter, 02-evidence-index and 03-incident-record, with your [k] proof files listed where they are on your NAS. It will be ready for you to check and send once you add your name, address and policy number. Tell your insurer by [human date] (clause [n]).
> Your NAS will show 1 folder + 3 documents = 4 save prompts. I re-check each proof file's file fingerprint (SHA-256), which shows the file hasn't changed; their contents are never changed. Save it? Or say "with copies" to also copy the [k] proof files into the pack: 1 folder + [k] copies + 3 documents = [k + 4] save prompts.
> [With an inventory, optional:] If you kept a copy of your inventory, its fingerprint starts **[first 8]** and ends **[last 8]**. Say "yes, save, it matches" if yours does.

*Nothing is drafted, written or prompted before this reply; the letter is drafted after the yes (SKILL.md, Step 14). "with copies" and more than 8 proof files: "[k] proof files is a lot to copy one by one, so I'll leave them where they are and give them one tag, [claim tag], so you can select them all in the UGREEN app. Your NAS will show 1 folder + 3 documents + up to 2 for the tag = up to 6 save prompts." Name clashes add one each to a pack with copies, said in the sum.*

**During the save**
> Save prompt [i] of [k] · [create the folder Claim-YYYY-MM-DD / copy [file name] (with copies only) / save 01-claim-letter / save 02-evidence-index / save 03-incident-record]

**The NAS asks for more than announced**
> Your NAS asked for one more save prompt than I said, to save the letter draft. That makes [k + 1] in total. Save it, or decline and I'll carry on without it.

**Pack saved** *(then the after-pack offers in the same message)*
> Quick pack saved in [folder path]. [c] of [k] files unchanged since [human inventory date][; all [k] copies match their originals]. Keep a copy off the NAS (USB or cloud) so it stays safe if the NAS is stolen or damaged.
> Before you send it, fill in the lines marked "you add": your name and address, policy number[, crime reference], and a replacement cost for each item if your policy is new for old.
> [Links only:] Your proof files stay where they are; 02-evidence-index lists each one with its NAS path. Say "copy the evidence" if you'd like them in the pack folder too.
> To send it: open [folder path] in File Manager, select the pack files[ and the proof files the index lists], and download or share them to attach to your insurer email.
> I haven't sent anything to anyone. Start with 01-claim-letter.
> When you're ready, I can also:
> - run Room Recall on the [room]
> - run a policy check for this claim
> - list camera events for the window

**After-pack offers**
- *Room Recall:* the burglary offer below. Ticked items are saved as 06-additional-items (one save prompt).
- *Policy check:* the policy lines, the notification date and the required-documents list. Reads only.
- *Camera events:* "Checking cameras for [window]: [n] cameras, [k] events. I don't use face or number-plate recognition." Then "all cameras, or choose?" and "Reply with the events to keep, for example "1, 3"." Chosen events are saved as 04-camera-events (one save prompt). Links only: "Camera footage is not in the pack. 04-camera-events says it's preserved and available on request. If your insurer wants clips, export them from your camera app soon; the links expire."
- *Copies after a links-only pack:* only if the user asks ("copy the evidence"): "1 folder + [k] copies + 1 record = [k + 2] save prompts. Your originals stay where they are."
- *Add details:* on request only, the theft details template below; the letter is re-saved as 01-claim-letter-2 (one save prompt).

### Fire, flood or damage

**Start**
> I'm sorry this has happened. [Privacy line, incident form.] I won't send anything to anyone, and nothing changes until you allow it.
> I'll treat [start, e.g. Mon 26 Oct, 07:30 GMT] as the start of the damage. Is that right?[ Which rooms were affected?]
> *For "overnight", propose yesterday evening and confirm.*

**First hours: flood, fire or damage**
> While I search, these help most today:
> 1. Make it safe first: turn off the water at the stopcock, and the electrics if water is near sockets.
> 2. Photograph and video the damage before clearing up.
> 3. Keep damaged items if you safely can. The insurer may want to see them.
> 4. Keep receipts for emergency costs. Save emailed ones as PDFs to the NAS so I can add them.
> 5. Ask your insurer before permanent repairs.[ Your policy asks for notice within [limit] (clause [y]). That's by [date].]
> [If the NAS may be in the affected room: "6. If your NAS is in the affected room, move it somewhere dry once it is safe to switch it off."]

**Everything offer** *(once, with the item list)*
> Floods and fires usually damage more than valuables. Want me to look for furniture, rugs, beds, books and clothes too? Say "everything", or name things to add.

**Fitted items named**
> I'll list [units, flooring, worktops] separately in the damage record, so you can give them to whichever policy covers them.

**Damage details**
> A few details for the damage record. Answer what you know and skip the rest.
> a. What caused it, in your words? (for example "pipe under the sink burst")
> b. When did you first notice it?
> c. How far did it spread? (for example "whole kitchen floor, 2 cm deep")
> d. Are you keeping the damaged items for the insurer to see? yes / no / some
> e. Any emergency work done yet? (for example "plumber capped the pipe")

**Damage photos**
> I found [n] photos taken since [start], in [s] sessions:
> 1. Mon 26 Oct, 10:12–10:16: 3 photos
> 2. Mon 26 Oct, 18:40: 2 photos
> Reply with the sessions that show the damage, for example "1". I'll leave the rest out.
> And [b] photos of the [rooms] from before [start]. Use them all to show how it looked? yes / let me choose

### Theft details *(only when the user asks to add details after the pack)*
> Answer what you know and skip the rest. I'll write "not given" for those.
> a. When did you find it? b. How did they get in? c. Was anything forced or broken? yes / no / not sure d. Have the police been? yes / not yet e. Have you told your insurer? yes / not yet f. Where were the items? in the home / shed or garage / away from home
> One line is fine, like "7:30am, back door, yes, yes, not yet, home".
> *Shed or garage, or away from home: add the quoted outbuildings or away-from-home limit to the decisions.*


## Room Recall walk-through

**Offer: fire or flood** *(before the item list, when the user cannot list the room)*
> Your everyday photos may show what was in the [room], even things you never listed. Want me to walk through it? I'll check up to 6 photos per room, taken at home in the year before [the fire / the flood], up to 5 rooms.
> Photos with people in them: use them only to date things, or skip them? use / skip

**Offer: burglary** *(after the pack)*
> Not sure everything taken is on the list? If you have photos of the [room] from before, I can compare them with one you take now and show what's missing for you to tick. Up to 6 photos per room. Want me to?
> Photos with people in them: use them only to date things, or skip them? use / skip

**Offer: before any loss** *(one line under the first Tonight Check of a run; never a question)*
> Room Recall: ask "What's in my living room that I never listed?" (or another room) to find things in your photos that aren't on your list.

*On the ask: "I'll check up to 6 photos of the [room] taken at home in the last 12 months, up to 5 rooms." and the people question. One room uses the template below with "in the last 12 months" for the window, no "Not used" line about an incident, and the tick line "Reply with the numbers to add to your inventory, for example "4, 5". Nothing is added until you tick it, and nothing is saved until you say save." ([room-recall.md](room-recall.md), Before any loss.)*

**One room** *(fire or flood)*
> Room Recall: [room], from photos taken at home in the year before [the fire] ([human start])
>
> I checked [k] photos of the [room] taken at home between [human date] and [human date] (up to 6 per room).
>
> **On your inventory ✓**
> 1. [item] · seen [human date] to [human date] · [photo names]
>
> **Seen in your photos, not on your inventory +**
> 4. [object] (brand not visible) · first seen [human date], last seen [human date] · best photo [photo name]
>
> **Unsure ?** (shown only, never added)
> - [description] · [photo name]
>
> **Not used**
> - [photo name] shows a person: used only to date what is in the room, and kept out of the pack.
> - [photo name] was taken away from home, so it is not used.
> - [photo name] was taken after [the fire] started, so it is not used.
>
> Reply with the numbers to add from the second list, for example "4, 5". Nothing is added until you tick it; each ticked item then gets the same receipt and statement search as the rest of the claim.

**After the ticks**
> Added to your claim list: [names]. Next room?

**Walk-through total** *(after "done", or after the 5th room)*
> Across [r] room[s]: [a] items on your list, [b] you never listed ([names]), [c] unsure.
> Added with your tick: [t]. Added without a tick: 0.

*No inventory: "Across [r] room[s]: [b] items seen in your photos, [c] unsure. Tick the ones you lost." There is no "on your list" part.*

**Burglary, before and after**
> I compared [k] photos of the [room] from before [start] with [m] taken since. **Was there before, not in your after photo.** Tick anything that was taken:
> 1. [item] · seen [human date] · [on your inventory / not on your inventory] · tick?
> Still there: [items].
> Nothing is marked as stolen until you tick it. Reply with the numbers that were taken, for example "1, 2".
>
> *No "after" photos: "If you take a photo or two of the [room] now, I can compare it with how it looked before."*

## Decisions before the pack *(only when one applies; each adds one reply)*

> E[x] is a full bank statement, so the insurer would see every payment on those pages. Include it, or leave it out and send just that page yourself? include / leave out

> [Item] was kept in the [shed / garage / away from home]. Your policy caps that at [limit] (clause [c]). I'll note it in the decisions only; the letter just lists the item.


## Save prompt tally *(every write batch)*

**Announce** *(once, before the first prompt; the parts add up to the total)*
> Your NAS will show **1 folder + 3 documents = 4 save prompts** *(burglary default, links only)*, or **1 folder + [k] copies + 3 documents = [k + 4] save prompts** *(with copies, and the damage path's default)*.

**Before each prompt**
> Save prompt [i] of [k] · [what]. *(Copies: "Save prompt 3 of 11 · copying [file name]. Your original stays put.")*

**Name clash** *(copies only; announced with the sum)*
> Two files are both called [receipt.pdf], so the copy of the second goes in its own folder, evidence/[E05]. That's one more save prompt: [k] in total.

**Resume after a stop**
> [k] of [n] save prompts done, and they're kept. Say "carry on with my claim" and I'll start at [k + 1].

**A save with no clear answer** *(after the save check)*
> *Found:* "[name] was saved after all, so I won't save it again."
> *Missing:* "[name] wasn't saved. Try that save prompt once more? yes / no"

## Error and empty states

**E1. No item photos found** (only after the search words and the image-file fallback; then the receipts-only or policy-only Tonight Check): wording in [default-path.md](default-path.md), Empty states.

**E2. No receipts found**: the photos-only Tonight Check in [default-path.md](default-path.md).

**E3. No saved inventory (Incident mode)**
> You haven't saved an inventory yet. That's fine: I'll search your photos, receipts and statements for just [the items you named].
> *(Only if the user has not named the items:)* Which items were [taken / damaged]? Or say "room" and I'll walk through a room from your photos.

**E4a. No cameras set up**
> No cameras are set up, so I'll leave footage out. That won't stop your claim.

**E4b. Cameras set up, but offline or no events**
> No camera events were recorded between [start] and [end][: [n] cameras were offline]. That's common and won't stop your claim. Want me to check a wider window? I'll only do that if you say so.

**E5. Save prompt declined, copy failed or fingerprint mismatch**
> *Declined:* No problem. Nothing was written for that step. Your confirmed list is safe. Say "carry on with my claim" (or "carry on with my inventory") whenever you're ready.
> *Failed or mismatch:* [k] of [n] files copied correctly. [name] didn't copy cleanly, so it's marked as failed in the evidence index rather than included unchecked. Your original is untouched. Try that file again?
> *Inventory copy doesn't match:* "Your copy doesn't match this inventory. The pack still works; its cover says "inventory not checked"."

**E6. Policy unreadable or term not stated**
> I couldn't find [term] in that document, so I've left that check off. Nothing else changes.

**E7. More events than one query returns**
> There may be more events than I can list at once. I'll check the window in smaller parts.

**E8. Run budget reached**
> I've checked [k] of [n] [items / rooms] this run to keep it quick. Here's what's done. Save what's done now, or say "more" to carry on?

**E9. No photos of a room**
> I couldn't find photos of the [room], by scene or by object search. Nothing has changed.
> If you keep photos of that room in a folder, tell me the folder and I'll look there, or name two things that are always in that room. Or say "skip" and I'll carry on with the items you name.

**E10. No photo places recorded**
> Your photos don't record where they were taken, so I'll use the camera date only and mark each one "place not recorded".

**Renter move-in or move-out record asked for** *(deferred, not built)*
> That isn't part of this version. I can walk through a room from your photos, or build an inventory of what you own, instead.

## Wording sets

UK is the default. For US users, use the US term everywhere: chat, the letter and the saved files. Owners and renters get the same wording; a renter's policy is contents (US: renters or personal property) cover only.

| UK (default) | US |
| --- | --- |
| £ | $ |
| excess | deductible |
| contents cover | personal property coverage |
| specified items | scheduled items (scheduled personal property) |
| claim form, list of items | proof of loss |
| crime reference number | police report number |
| stopcock | water shut-off valve |
| new for old | replacement cost |
| indemnity | actual cash value (ACV) |
| Mon 26 Oct | Mon Oct 26 |

US users get the same quote-only policy check, including the two incident questions: whether this kind of loss is covered (flood is often excluded from a standard US homeowners or renters policy) and when a signed proof of loss is due. The Tonight Check reads the same with $ ("If your home burned tonight, you could prove $[value] for [a] of [n] items.").
