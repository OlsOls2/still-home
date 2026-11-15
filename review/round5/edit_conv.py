p='conversation.md'; t=open(p).read()
def rep(old,new):
    global t
    assert t.count(old)==1,(t.count(old),old[:90]); t=t.replace(old,new)

rep("Write in the language of the user's conversation; the wording below is British English.",
"Write in the language of the user's conversation. The wording below is UK English, the default. For US users (a US address, US dollars, a US policy, or US terms in their own words), swap in the US terms from **Wording sets** at the end and write dates US-style (\"Mon Oct 26\").")

rep("- Status is a word plus a symbol, never colour alone: **✓ Matched**, **? Check**, **✕ No value proof**. Policy lines start with **!**. In saved tables the word comes first.",
"- Words before symbols, never colour alone: **Matched ✓**, **Check ?**, **No value proof ✕**, in chat and in saved files. Policy lines start with **Limit:**. List lines start with a number or a word, never a symbol, so a screen reader hears the words first. The month strip is shown only on request (\"show strip\"); otherwise give the timeline in words.")

rep("- Before every write batch, list one line per approval prompt and the exact count, then keep a running tally. Never say \"proven\": the insurer decides that. Say \"items with both proofs\".",
"- Before every write batch, give the sum and one line per approval prompt; before each prompt, say which one it is (**Approval tally** below). Never say \"proven\": the insurer decides that. Say \"items with both proofs\".")

rep("> [If no policy was checked: \"If your policy is on the NAS, tell me the file name. I'll quote its claim deadline and theft conditions.\"]",
"> [If no policy was checked and none was found: \"I'm looking for your policy on the NAS as I search. If it only came by email, save the PDF anywhere on the NAS and say \"policy\". I'll quote its claim deadline and theft conditions.\"]\n> [If a policy file was found: use the **Policy offer** with its name.]")

rep("> 5. Ask your insurer before permanent repairs.[ Your policy asks for notice within [limit] (clause [y]). That's by [date].]",
"> 5. Ask your insurer before permanent repairs.[ Your policy asks for notice within [limit] (clause [y]). That's by [date].]\n> [If the NAS may be in the affected room: \"6. If your NAS is in the affected room, move it somewhere dry once it is safe to switch it off.\"]")

rep("> Your inventory from [date] has a fingerprint starting **[first 8]** and ending **[last 8]**. If you emailed yourself the inventory or its code, does it match? yes / no / I didn't email it. Nothing else is needed now.",
"> Your inventory from [date] has a fingerprint starting **[first 8]** and ending **[last 8]**. If you emailed yourself the inventory or kept its printed summary, does the fingerprint there match? yes / no / I didn't keep one. Nothing else is needed now.\n>\n> *No:* Your copy doesn't match this inventory. I'll still build the pack and note \"inventory not checked\" on the cover. Your claim can go ahead.")

# Room Recall offers
rep("""**Offer** *(after the picker on any incident path)*
> Lost a whole room? Your everyday photos may show what was in it, even things you never listed. Want me to check [room, e.g. the living room]? I'll look at up to 6 photos taken at home in the year before [the fire / the flood / the burglary], so at most 6 image checks per room. Name other rooms if you like (up to 5).""",
"""**Offer: fire or flood** *(after the picker)*
> Your everyday photos may show what was in the [room, e.g. living room], even things you never listed. Want me to check? I'll look at up to 6 photos taken at home in the year before [the fire / the flood], so at most 6 image checks per room. Name other rooms if you like (up to 5).
> Photos with people in them: use them only to date things, or skip them? use / skip *(skip: the image check still sees a photo once before dropping it, because I don't use face recognition to spot people in advance.)*

**Offer: burglary** *(after the picker)*
> Not sure everything that was taken is on the list? If you have photos of the [room, e.g. study] from before, I can compare them with one you take now, and show what's missing for you to tick. Up to 6 photos per room, so at most 6 image checks per room. Want me to?
> Photos with people in them: use them only to date things, or skip them? use / skip""")

rep("""> **On your inventory**
> ✓ 1. 55in TV · seen 25 Dec 2025 to 19 Jul 2026 · 3 photos
> ✓ 2. Handheld games console · seen 25 Dec 2025
>
> **Seen in your photos, not on your inventory**
> \\+ 3. Soundbar (brand not visible) · first seen 25 Dec 2025, last seen 19 Jul 2026 · best photo [photo name]
> \\+ 4. Stand mixer (brand not visible) · seen 17 May 2026 · best photo [photo name]
>
> **Unsure** (shown only, never added)
> ? Small black device on the coffee table · [photo name]""",
"""> **On your inventory ✓**
> 1. 55in TV · seen 25 Dec 2025 to 19 Jul 2026 · 3 photos
> 2. Handheld games console · seen 25 Dec 2025
>
> **Seen in your photos, not on your inventory +**
> 3. Soundbar (brand not visible) · first seen 25 Dec 2025, last seen 19 Jul 2026 · best photo [photo name]
> 4. Stand mixer (brand not visible) · seen 17 May 2026 · best photo [photo name]
>
> **Unsure ?** (shown only, never added)
> Small black device on the coffee table · [photo name]""")

rep("> Reply with the + numbers to add, for example \"3, 4\". Nothing is added until you tick it.",
"> Reply with the numbers to add from the second list, for example \"3, 4\". Nothing is added until you tick it.")

rep("""> I compared [k] photos of the [room] from before [start] with [m] taken since. Tick anything that was taken:
> ☐ 1. TV · seen 13 Sep 2026 · on your inventory as 55in TV: check it's the same one
> ☐ 2. Handheld games console · seen 13 Sep 2026 · on your inventory""",
"""> I compared [k] photos of the [room] from before [start] with [m] taken since. **Was there before, not in your after photo.** Tick anything that was taken:
> 1. TV · seen 13 Sep 2026 · on your inventory as 55in TV: check it's the same one · tick?
> 2. Handheld games console · seen 13 Sep 2026 · on your inventory · tick?""")

rep("> Searching for [items]: found photos for [n] and receipts for [m].",
"> Searching for [items]: found photos for [n] and receipts for [m].\n> Seen at home: [item] in [k] of the 12 months before the loss, last at home [date]. *(One line per item, with or without an inventory.)*")

rep("> **Proof Score: [x]%** ([a] of [n] items have both proofs: ownership and value).",
"> **Proof Score: [x]%** ([a] of [n] items have both proofs: ownership and value). This is how much proof you have, not a payout estimate.")

rep("""**Possession Timeline** *(on request, or in the saved file; one line per item)*
> [Item]: ■ ■ ■ – ■ ■ ■ ■ ■ ○ ○ ? · seen at home in [k] of the last 12 months · last at home [date]
> ■ at home · ○ elsewhere only · ? place not recorded · – no photo. *(Screen readers: always give the words after the strip.)*""",
"""**Possession Timeline** *(words first, one line per item)*
> [Item]: seen at home in [k] of the last 12 months; not seen in [months with no photo at home]. Last at home [date].
> *Example: "Red bike: seen at home in 11 of the last 12 months; not seen in March. Last at home 11 Oct 2026."*
>
> *Only on "show strip" (and in the saved file, after the words):* [Item] months: ■ ■ ■ – ■ ■ ■ ■ ■ ○ ○ ? · key: ■ at home · ○ elsewhere only · ? place not recorded · – no photo.""")

rep("> I found [file name], which looks like your insurance policy. Want me to check your items against its limits? I'll only quote it, not interpret it.\n> Want me to check your items against your policy's limits? Tell me where the policy PDF is on the NAS.",
"> I found [file name], which looks like your insurance policy. Want me to check your items against its limits? I'll only quote it, not interpret it.\n> *(Nothing found by name:)* Want me to check your items against your policy's limits? If it only came by email, save the PDF anywhere on the NAS and say \"policy\".")

rep("""> ! [n] items are above your policy's [limit] single-item limit (clause [x]): [names]. [k] of them are not named as specified items (clause [y]). Check with your insurer.
> ! Your receipted valuables total [amount], above the [limit] valuables limit quoted in clause [z].""",
"""> **Limit:** [n] items are above your policy's [limit] single-item limit (clause [x]): [names]. [k] of them are not named on your policy as specified items, the high-value items listed by name (clause [y]). Check with your insurer.
> **Limit:** Your receipted valuables total [amount], above the [limit] valuables limit quoted in clause [z].""")

rep("> With a claim your insurer asks for (clause [r]): [quoted list].",
"> With a claim your insurer asks for (clause [r]): [quoted list].\n> *(Incident mode)* Cover for [flood / fire / theft]: \"[quoted cover or exclusion]\" (clause [c]). [Signed proof of loss due: \"[quoted deadline]\" (clause [p]).] *Quoted only; if the peril is \"not stated\", say so and suggest asking the insurer.*")

rep("""> Ready to save. Your NAS will ask you to approve [k] steps, in this order:""",
"""> Before I save: the album and the tag may be visible to others who can open your photos on this NAS. Say "file only" to keep just the inventory file in your home folder.
>
> Ready to save. Your NAS will ask you to approve [k] steps, in this order:""")

rep("""> ✓ [n] items with ownership and value proof ([value per currency])
> ? [n] to check ([names])
> ✕ [n] with no value proof yet ([names])
> Proof Score: [x]%.""",
"""> Matched ✓: [n] items with ownership and value proof ([value per currency])
> Check ?: [n] to check ([names])
> No value proof ✕: [n] items ([names])
> Proof Score: [x]%. This is how much proof you have, not a payout estimate.""")

rep("""> **One thing to do now:** email this inventory file to yourself. That single email is your copy away from home and a dated record that this list existed today. [How to share a file from the UGREEN app: path checked on test day.]
> If you can't send the file, email yourself this code instead: [full 64-character inventory fingerprint]""",
"""> **One thing to do now:** email this inventory file to yourself. That single email is your copy away from home and a dated record that this list existed today.
> 1. Open the file [file name] in the UGREEN app on your phone, or in the NAS web page on a computer. It's in [HomeInventory folder path].
> 2. Use the app's share option to send it to your email, or download it and attach it to an email to yourself. *(Exact menu names: pending NAS validation.)*
> 3. Send it with a subject you'll find again, like "Home inventory [date]".
> Can't email it? I can save a one-page summary to print and keep with your policy papers. It's one approval. Want it?
> [If the NAS may sit in a basement or a room that could flood, once: "If your NAS is somewhere that could flood, that emailed copy matters even more: it's the one that survives."]""")

rep("""> ! Single-item limit [old] → [new] (clause [x]). Now above it and not specified: [items with prices].
> ! Valuables limit [old] → [new] (clause [y]). Your unspecified valuables total [amount].""",
"""> **Limit:** Single-item limit [old] → [new] (clause [x]). Now above it and not specified: [items with prices].
> **Limit:** Valuables limit [old] → [new] (clause [y]). Your unspecified valuables total [amount].""")

rep("""> Your NAS will ask you to approve each step: **[k1] prompts**, one for the folder, one per file and one per document. You can stop at any point and I'll keep what's done.
> Go ahead? (Or say "full" to include every photo and document: [k2] prompts.)""",
"""> Your NAS will ask you to approve each step: **1 folder + [n] copies + [s] documents[ + [c] for files with the same name] = [k1] taps**, about [a minute]. You can stop at any point and I'll keep what's done.
> Go ahead? (Or say "full" to include every photo and document: [k2] taps.)""")

rep("> **Your insurer asks for** (clause [r]): ✓ list of items · ✓ proof of ownership and value · [✓ / ✕] photos of damage · [✓ / ✕] emergency receipts · [crime reference: you add].",
"> **Your insurer asks for** (clause [r]): list of items ✓ · proof of ownership and value ✓ · photos of damage [✓ / ✕] · emergency receipts [✓ / ✕] · crime reference: [you add].")

rep("""> *Declined:* No problem. Nothing was written for that step. Your confirmed list is safe and you can pick this up later.""",
"""> *Declined:* No problem. Nothing was written for that step. Your confirmed list is safe. Say "carry on with my claim" (or "carry on with my inventory") whenever you're ready.""")

# Approval tally section, inserted before Decisions
rep("## Decisions before the claim pack (Step 13)",
"""## Approval tally *(every write batch)*

**Announce** *(once, before the first prompt; the parts add up to the total)*
> Your NAS will ask for **1 folder + 7 copies + 4 documents = 12 taps**, about a minute.

**Before each prompt**
> Approval 5 of 12 · copying E04 Watch receipt. Your original stays put.

**Name clash** *(announced with the sum)*
> Two files are both called [receipt.pdf], so the second goes in its own folder, evidence/[E05]. That's one extra tap: 13 in total.

**The NAS asks for more than announced**
> Your NAS asked for one more approval than I said, to [save the letter draft]. That makes [13] in total. Approve it, or decline and I'll carry on without it.

**Resume after a stop**
> [k] of [n] approvals done, and they're kept. Say "carry on with my claim" and I'll start at approval [k + 1].

## Decisions before the claim pack (Step 13)""")

# Wording sets at end
t = t.rstrip("\n") + """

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
"""
open(p,'w').write(t)
