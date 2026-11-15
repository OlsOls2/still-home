# Round 3 review: simulated user panel for Home Inventory Claim Pack

Reviewed on 30 Oct 2026 by a simulated panel of five target users.
Files read: `repo/skill/home-inventory-claim-pack/SKILL.md` (v1.1.0) and `references/*.md`, `home-inventory-claim-pack-proposal.pdf`, `repo/round2/synthetic-library/` (expected.json, tests/*.md, out/policy/sample-home-policy.pdf), `img/gallery-1-inventory.png`, `gallery-2-claim-pack.png`, `gallery-3-agents.png`, `thumbnail.png`, and the Devpost page https://devpost.com/software/home-inventory-claim-pack.
No entry files were edited.

How to read this: the personas are simulated. Every "what they'd type / what the Skill does" walkthrough follows the SKILL.md steps as written. The industry facts in Persona 4 and in the value story come from the sources listed at the end. Where a number is my estimate and not a sourced figure, it says **(estimate)**.

---

## 0. Headline findings

1. **The Skill fails the person most likely to use it in a hurry: someone burgled with no saved inventory.** Step 9 then offers to run Inventory mode first, or else lists the named items as "not in inventory, no proof found on NAS". The photos and receipts are probably on the NAS anyway, but Incident mode never looks for them. A targeted proof search for just the named items is the single biggest gap.
2. **"No proof found" is wrong and discouraging.** Insurers and the Financial Ombudsman accept photos, bank statements, boxes and manuals as proof of ownership (Zurich, PCLA, FOS DRN-3450004). The Skill labels a lens it has three photos of as "no proof found". The status should separate *ownership* proof from *value* proof.
3. **The claim pack is missing the items adjusters ask for first.** There is no crime reference prompt or checklist, no replacement-value column, no bank-statement fallback, no damage photos (for flood or fire), no evidence numbering, and the output is in a format (.md) insurers don't take.
4. **Flood and fire users get only a little value today.** Incident mode is built around theft: cameras and a missing-item list. It needs a *damage* path: post-incident photos found by date, a "before" room gallery, a "keep damaged items" reminder, and emergency-spend receipts. It also needs an off-site copy reminder, because the NAS is in the house that burned or flooded.
5. **The policy check is the "wow" nobody else has, and it is under-used.** It quotes the single-item limit but not the sum insured, the crime-reference condition, notification time limits, specified items, outbuilding or bike limits, or new-for-old versus indemnity. The sample policy itself contains clause 8.3, "Theft must be reported to the police and a crime reference number provided", and Step 5 never asks for it.
6. **Approval friction is real for a non-technical spouse.** "About two prompts per file" means roughly 20–30 approvals for a 6-item claim **(estimate)**, with no count shown up front. Under stress this is where people give up.

---

## 1. Persona walkthroughs

### Persona 1: The Hendersons, semi-detached house in Leeds, burgled last night

**Who:** Mark (42) set up the UGREEN NAS two years ago. Phones back up to it automatically, and he scans receipts into `Documents/Receipts` "when he remembers". Two Wi-Fi cameras: a doorbell and the back garden. Sarah (40) is a primary-school teacher and not technical. She is the one at home today with the police, the glazier and the insurer's hold music, while Mark is on a work trip in Manchester. Stolen: a laptop, an iPad, Sarah's engagement ring, a games console and Mark's road bike from the hallway. They have **never run Inventory mode**.

**Walkthrough (Incident mode, as written):**

| Step | Sarah types / sees | What the Skill does (per SKILL.md) | Friction / feedback |
|---|---|---|---|
| Trigger | "We were burgled last night, the police have just left. Help me with the insurance." | Matches the description and enters Incident mode. | ✅ Good trigger phrase. |
| Required input | Asked: what happened, the incident window, which items, where to save. | Window rule: "If the user only gives a day, confirm the window as 00:00 to 23:59 of that day." | ❌ "Last night" spans two dates (we were out from 19:00, back at 23:30, found it this morning). A single-day default is wrong for the most common phrasing. She needs a suggested window such as "yesterday 18:00 to today 08:00, OK?" |
| Step 9 | — | Looks for `home-inventory-*`, then the `insured-item` tag. Finds nothing. | ❌ **Dead end.** It offers "run Inventory mode first", which is a full library scan (Steps 0–8, with many approvals) while she is standing in a broken hallway. Otherwise it continues with the items "marked not in inventory, no proof found on NAS". Sarah reads this as "we can't prove anything". In fact the NAS holds 600 photos of the kitchen table with the laptop on it and the Apple receipt PDF. |
| Step 10 | Camera list; events 19:00–08:00 | All cameras, all statuses, one unfiltered timeline query. | ✅ Strong. She sees "Back garden camera, 21:47, motion, person" and recognises it. ⚠️ She then asks: "Can it tell the police who it is?" The Skill's "never identifies people" line reads like "it won't show the burglar". It *does* fetch snapshots; it just doesn't run face or plate recognition. That difference has to be said in plain words. |
| Evidence pick | "Show the events and ask which to include." | Snapshots for chosen events. | ⚠️ The doorbell camera also has 14 events of the family coming and going. She doesn't want the kids' faces in an insurer's file. There is no guidance on this. |
| Step 11 | List of items with photo, serial, prices | All items are "not in inventory". | ❌ Five empty rows. |
| Step 12 | Draft letter | Blank lines for name, address, policy number and police reference. | ⚠️ She has the crime reference number on a card from the officer, but nothing asks for it. Line 4 stays blank and the pack looks unfinished. The letter has no "how discovered / point of entry / forced entry" section, which is the first thing her policy's theft cover depends on (PCLA lists "no evidence of forced entry" as the top reason theft claims are declined). |
| Step 13 | "Expect about two prompts per file" | mkdir, then a copy approval for each file. | ⚠️ With nothing matched, the pack is nearly empty. With matching, around 10 files means around 20 prompts and no progress counter. |
| Finish | Folder path, manifest SHA-256 "to keep outside the NAS" | — | ❓ "What is a SHA-256 and where do I keep it?" She has no idea. It needs one sentence: "Text this code to yourself. It proves these files haven't changed since today." |

**Wow moments (if an inventory existed or a targeted search ran):** the iPad's serial read off a box photo from 2023. The camera timeline built without her scrubbing footage. A receipt she'd forgotten (photographed, crumpled) read correctly. The ring flagged as above the policy's single-item limit before she phones the insurer.

**Trust/privacy:** "Is it sending our photos to the cloud?" The local-only claim is said in the Devpost text but not in the Skill's own replies. "Will Mark's Home Inventory album show up on the kids' tablets?" Album visibility isn't addressed.

**What she actually needed in the first 10 minutes:** (1) A checklist: crime ref ✔, call insurer ✔, block the stolen phone/iPad with IMEI ✔, photograph the damage before the glazier ✔, don't tidy ✔. (2) "I found 4 of your 5 items in your photos and receipts." (3) A one-page serial list for the police.

---

### Persona 2: Priya, renter, studio flat in Bristol, phone-photo library

**Who:** Priya (27), a junior UX designer. Tenant's contents cover with a £15k sum insured, a £500 "single article" limit and a £1,000 cap on "high-risk items". She got a second-hand UGREEN DXP2800 from her brother. Its only job is backing up her Android phone: 11,000 photos, mostly people, food and screenshots. She has almost no PDF receipts. Purchases are Amazon or ASOS order emails, banking-app screenshots, and a Monzo statement export she downloaded once.

**Walkthrough (Inventory mode, before any loss):**

| Step | Priya types / sees | What happens | Friction / feedback |
|---|---|---|---|
| Trigger | "Make a list of my valuables for insurance." | Asked about categories, receipt folder, photo folder, policy path, save location. | ⚠️ That's five questions up front. She doesn't know what a "receipt folder" is. Default categories (electronics, jewellery, bikes, instruments, cameras, appliances/furniture) skip **clothing, bags, shoes and sports kit**, which make up most of her contents value. |
| Step 1 | — | Object albums, then keyword search, 40 photos per category. | ⚠️ Her valuables only appear in the *background* of selfies and outfit photos. Object albums may tag "laptop" in 900 photos. The 40 cap keeps a few, and "group shots of the same object" may merge her laptop with her flatmate's. There is no "is this yours?" question per item. |
| Step 2 | — | Vision and OCR per photo. | ⚠️ Brand only "when a logo is visible". Her Dyson Airwrap shows up as "hair styling tool". |
| Step 1 (screens) | — | `search-screen` finds order-confirmation screenshots. | ✅ **Wow:** it finds the screenshot of her ASOS order for a £180 coat and the Amazon order page for her Kindle. That screenshot search is a quietly excellent idea for phone-first users. |
| Step 3 | — | Receipts by folder/file names in the home dir. | ❌ Order emails aren't on the NAS ("the Skill does not read mailboxes"). The instruction is a footnote. It should be a guided step: "Open the order email and choose Print → Save as PDF into Documents/Receipts." |
| Step 4 | — | Extracts receipts. | ❌ Her Monzo statement PDF is a *bank statement*, not a receipt. It is either skipped or excluded as "not goods". Insurers accept bank and card statements as proof of purchase (Ageas, MoneySuperMarket, Zurich, RAC). This is the biggest missed proof source for her persona. |
| Step 5 | Gives policy PDF | Quotes the single-item limit. | ✅ **Wow:** her £1,099 laptop is flagged "above quoted £500 single-article limit". She had no idea. ❌ It doesn't quote the **£1,000 high-risk-items aggregate**, which her laptop, phone and watch together exceed. Single-item only is too narrow. |
| Step 6 | Draft table with 11 columns | — | ⚠️ On a phone screen an 11-column table is unreadable. She needs a per-item card view or a 4-column summary (Item, Proof, Price, Flag), with the full table in the saved file. |
| Step 7 | Tag + album approvals | — | ⚠️ "Why does it need to tag my files?" The purpose of the tag (finding them again in an emergency) is never stated to her. |

**Renter-specific gaps:** renters often have personal-possessions ("away from home") cover for phones and bikes. That is a separate section of the policy, and the policy check ignores it. Many renters also don't know if they're insured at all. Nationwide (Oct 2026) found only 52% of UK private renters have contents cover, and FCA Financial Lives 2024 found 67% of renters don't hold contents insurance in their own name. A line saying "No policy given. Do you have contents cover?" is a cheap, useful nudge.

**Overall:** it's useful, but it under-delivers on phone-first libraries unless it (a) accepts bank statements, (b) widens categories, and (c) guides email receipts onto the NAS.

---

### Persona 3: Tom, prosumer photographer and NAS power user, Surrey

**Who:** Tom (51), a semi-pro wedding photographer. A UGREEN DXP6800 Pro holds 40 TB of RAWs. He owns about £28k of kit: 2 bodies, 9 lenses, 4 flashes, a drone and a MacBook Pro. He has **four cameras**: doorbell, drive, garden and an indoor hallway camera. His policy has specified items and a £2,000 single-article limit. He's the user who reads SKILL.md before running it.

**Walkthrough:**

| Step | Tom types / sees | What happens | Friction / feedback |
|---|---|---|---|
| Inventory | "Update my home inventory. Receipts are in /Admin/Receipts, policy is /Admin/Insurance/2026-policy.pdf. Add camera lenses as their own category." | Steps 0–8. | ✅ Explicit receipt folder is honoured ("whatever its name"). |
| Step 1 | — | 40 photos per category, truncation reported. | ❌ **Wrong library.** His NAS has 300,000 photos *taken with* the camera. Object search for "camera" finds wedding guests' phones. His kit photos live in one folder (`/Admin/Kit photos`). The Skill only uses a named photo folder "if the photo index is not ready". He wants "use ONLY this folder" as a first-class option. |
| Step 2 | — | OCR serials on label close-ups. | ✅ **Wow:** lens serials read off the barrel close-ups he shot for Immobilise. The IMEI Luhn check shows care. ⚠️ He wants serial confirmation as a batch ("confirm all 14"), not row by row. |
| Step 4 | — | 400 receipts, batches of 200. | ✅ Duplicate-order reconciliation ("same purchase in 2 files") catches his Wex invoice and the matching Amex email. |
| Step 5 | — | Quotes the single-item limit. | ❌ What he really wants: **"Which items above the limit are NOT on my specified-items schedule?"** and **"Is my £60k sum insured enough for the inventory total?"** Both are quote-and-compare tasks, not advice. ⚠️ He also wants to know about **business-use exclusions**, because home policies often exclude professional equipment. A quote of the exclusion clause would be gold. |
| Step 6 | Draft table | Prices are purchase prices. | ⚠️ "The 70-200 I bought in 2019 for £1,899 now costs £2,699 to replace." The Skill says "valuation is the price on your receipts", which is honest. But the claim letter then presents only the old price as if it were the claim value. That needs a labelled "replacement cost: to be added by you" column. |
| Incident | (simulated) "Someone broke into the car on the drive at 03:10 and took the camera bag" | Step 10 lists 4 cameras and every event. | ✅ The all-status camera listing (unplugged camera still included) impresses him. ❌ **The indoor hallway camera records his family at night.** He wants to exclude it, but Step 10 deliberately runs "no camera-id". He needs "Include which cameras? [all / pick]". ⚠️ Theft from a car on a driveway is often covered under a *different* section or not at all (PCLA). A policy-section quote on that would help. |
| Step 13 | ~30 files | ~60 approvals **(estimate)**. | ❌ Too many for a pro. He'd accept "copy the folder once", but the Skill copies file by file. |
| Manifest | SHA-256 of originals and copies | — | ✅ He appreciates it but notes it shows only that *the copies* haven't changed since the pack was made. It does not show the photos weren't edited before. He suggests adding the original's EXIF capture date and camera model next to each hash. That is what an adjuster would check for authenticity. |

**Wishlist (all within NAS capabilities):** a renewal-time "specified items" report, a CSV he can paste into the insurer's specified-items form, and a "sum insured vs inventory total" check.

---

### Persona 4: Claire, contents claims handler / loss adjuster

**Who:** Claire (38), Cert CII. Eight years at a UK personal-lines insurer's claims team. She now works as a desk-based loss adjuster for a TPA handling theft and escape-of-water contents claims up to £25k. She receives this Claim Pack attached to a claim submitted through the insurer's portal.

#### 4a. What UK and US insurers actually ask for (research)

| Requirement | UK evidence | US evidence |
|---|---|---|
| **Report theft to police and give a crime reference number** | Expected or required on theft claims: Ageas ("police should provide you with a crime reference number, allowing you to claim"), Direct Line, AA, AXA ("Urgently inform the Police and obtain a crime … reference number"), Admiral, Zurich. Homeprotect's booklet excludes "alleged criminal activity where you don't have a crime reference number". A later Homeprotect booklet adds that "a crime reference number alone is not enough; the report must confirm forced entry…" (from search excerpts). The synthetic policy's own clause 8.3 requires it. | Standard ISO HO-3 duties after loss: "Notify the police in case of loss by theft" (HO 00 03, Section I Conditions). |
| **Notify the insurer promptly** | "As soon as possible" (AA, Admiral, Ageas). MoneySuperMarket suggests within 48 hours. Ageas: most insurers allow around 180 days, check your policy. Brokers warn late notification can prejudice a claim (Brown & Brown). | HO-3: "Give prompt notice to us". |
| **Proof of ownership** | Receipts preferred, but alternatives are accepted: photos (ideally in use, in the home), bank/card/PayPal statements, warranty docs, manuals, packaging, power cables, serial numbers, gift messages (Zurich, PCLA, MoneySuperMarket, RAC). FOS DRN-3450004 (Aviva): receipt + box + photos were *sufficient* for a premium watch, even though the insurer wanted the serial number and registration. Homeprotect requires proof of ownership for "High Risk Items, Electronic Gadgets, Bikes" or it won't pay. | Inventory "showing the quantity, description, actual cash value and amount of loss. Attach all bills, receipts and related documents" (HO-3). |
| **Proof of value** | Receipts, valuations (jewellery), replacement-cost weblinks or quotes. Zurich: "one written estimate or one weblink". Most UK contents cover is **new-for-old** (Zurich), so the insurer settles on *current replacement cost*, often via supplier vouchers, not the historic price. | ACV vs replacement cost. RC policies pay the depreciated ACV first, then the balance once you replace and send receipts (CA DOI, TX DOI, United Policyholders). |
| **Damage evidence (flood/fire/accidental damage)** | Photos/videos of damage before clean-up; keep damaged items for inspection (Ageas, MoneySuperMarket); get insurer approval before permanent repairs. | Separate damaged from undamaged property, inventory it, photograph it (ND Insurance Dept, TX DOI). |
| **Formal proof of loss / timeframe** | No standard statutory form. Claim forms vary by insurer. | Signed sworn proof of loss within **60 days of the insurer's request** (HO-3). California requires insurers to allow ≥100 days after a state-of-emergency loss (CDI Bulletin 2026-5). |
| **Identity / payment details** | Zurich, for fast settlement of claims ≤£3,000 in 24h: policy number, date of birth, 5-year address history, payee details including VAT status. | — |

**Why claims get reduced or declined (UK):** PCLA lists six reasons: no evidence of forced entry, disputed ownership or valuation, underinsurance (average applied), security or unoccupancy conditions not met, late reporting, and items excluded or capped (single-item limits, outbuildings, cash). The FCA found 73% of UK home claims were accepted in 2022–24 (over 2.5m claims, over £9bn paid), so roughly 1 in 4 were not. Fraud scrutiny focuses on exactly this Skill's item list. Aviva's top fraudulently claimed household items are mobile phones, TVs, jewellery, laptops/tablets and watches. The ABI says exaggerated loss is the most common fraud type (26,900 cases in 2025). Property fraud was 17,700 detected claims worth £201m (average £11,400). Strong evidence on those items speeds honest claims through validation.

#### 4b. Claire's read of the pack (Gallery 2 + layout)

**What makes her accept a pack fast:**
- One schedule of loss: item, make/model, qty, age, where bought, purchase price, **replacement cost**, evidence references.
- Every row points at a numbered exhibit (E01, E02…) that she can open.
- Crime ref, date and time of loss, date discovered, point of entry, and police attendance on page 1.
- Photos of the item *in the home* with dates before the loss. "Last photographed" is the best field in this Skill, but it's buried as column 5.
- High-risk items (phones, laptops, jewellery, watches, bikes) each carry *two* kinds of proof: ownership and value.
- Files in PDF/JPG, named so she can tell what they are without opening them.

**What makes her reject, query or slow-walk a pack:**
- Purchase price presented as the claim value with no replacement figure. She has to price every item herself, which takes days.
- A missing crime ref on a theft claim (the claim can't proceed).
- `.md` files. The portal shows them as raw text with pipe tables, or rejects the extension. **Convert to PDF or DOCX** if `ug-document` writing can export. Otherwise tell the user how to export or print.
- Copied files keep their names (`IMG_0011.jpg`, `r01-northgate-2024.pdf`), so 30 attachments give her no idea which item each is for.
- Camera "evidence references" that are time-limited playback links. She can't open them, and they expire. The pack must say clearly "footage not included; available on request" instead of pasting dead links.
- Event summaries that mention household members' movements. That's irrelevant and a privacy concern for her too.

**On the SHA-256 manifest:** neutral to mildly positive. It tells her the files weren't changed *after* the pack date, and it signals honesty. It does not prove the receipt is genuine. For that she checks the retailer, card statement, EXIF date and photo context. Devpost calls the pack "tamper-evident". She'd say that oversells it, because the manifest and the files sit on the same device. "Integrity record" (the proposal's wording) is the right term. A column next to each photo showing *original EXIF capture date and device* would help her more than the hash.

**Missing from the pack (Claire's list):**
1. A crime reference / police report field and a theft "circumstances" section (discovered when, entry point, forced entry yes/no, police attended yes/no).
2. Replacement cost per item, user-supplied or "to be confirmed", clearly separate from purchase price.
3. Bank/card statement lines as secondary proof of value where no receipt exists.
4. Exhibit numbering, cross-referenced in the schedule and the manifest.
5. Age of item (derived from purchase date or first photo date; not invented).
6. Specified-items status for items over the limit ("on schedule? Y/N/unknown").
7. For damage claims: damage photos, a "damaged items retained: yes/no" field, and an emergency-repair receipts section.
8. A deliverable format (PDF/DOCX) and a single summary page.
9. "Footage not attached; preserved on NAS; available on request" in place of expiring links.
10. Contact and payee details left for the user, with a privacy note on what's needed (Zurich asks for DOB, address history and VAT status).

---

### Persona 5: Gareth and Ann, flooded bungalow in the Calder Valley, no cameras

**Who:** a retired couple (68, 66). Their son set up a UGREEN NAS for family photos and "important papers". It was in the **spare-room cupboard, on a shelf above the waterline**. It survived, but they only found that out afterwards. River flood: 40 cm of water through the ground floor. No cameras. Insurer: a building + contents policy with a £60k contents sum insured.

**Walkthrough:**

| Step | Ann types / sees | What happens | Friction / feedback |
|---|---|---|---|
| Trigger | "We've been flooded, the insurance want a list of everything that's ruined." | Incident mode. Type: flood. | ✅ Flood is accepted as a type. |
| Window | "Since Thursday night" | Day window. | ⚠️ A flood has no "window" in the camera sense. The question is pointless for them but harmless. |
| Step 9 | No inventory | Offers Inventory mode or "not in inventory". | ❌ Same dead end as Persona 1. |
| Step 10 | — | "No cameras" means "continue without a camera timeline", and the letter states that. | ✅ Handled gracefully. ⚠️ But the letter now says "no camera footage available". For a flood that is irrelevant and reads like a weakness. Omit it for non-theft incidents. |
| Step 11 | Items list | Only the Skill's "valuables" categories. | ❌ A flood claim is **sofas, carpets, beds, the fridge-freezer, books, clothes, kitchen units, the washing machine, photos and albums**. The default categories catch the TV and the fridge, maybe 15% of the claim **(estimate)**. United Policyholders says the contents list is the most "painstaking" part of a large loss and recommends going room by room with family photos as memory joggers. |
| Damage evidence | — | Nothing. | ❌ Their son took 80 phone photos of the damage on Friday. They're on the NAS via phone backup. The Skill never looks for **photos taken after the incident start** (EXIF date ≥ window start), which is the single most important evidence for a damage claim (Ageas, Zurich, MoneySuperMarket). |
| "Before" evidence | — | Nothing. | ❌ Christmas 2025 photos show the lounge: sofa, rug, TV, cabinet. A "room gallery before the incident" album would prove both ownership and pre-loss condition. |
| Extra costs | — | Nothing. | ❌ Receipts for dehumidifier hire, a B&B and replacement school uniform for a grandchild who lives with them are on the NAS from the last 5 days. These are claimable (alternative accommodation, emergency costs). The Skill's exclusion rule (services, delivery…) would actually *exclude* them. |
| Letter | — | Burglary-shaped. | ⚠️ It needs a flood variant: water depth, rooms affected, date the water entered and receded, "damaged items retained for inspection: yes", "temporary works done: …". |
| Manifest | — | SHA-256. | Neutral. Ann: "Is that something the insurance man needs?" |

**Off-site risk:** in fire or flood the NAS is in the same building. The NAIC's 2012 survey found 28% of people with an inventory had no backup copy outside the home, and the CA DOI's home inventory guide says the list "should be stored away from your home". The Skill's last step in Inventory mode should remind the user to keep a copy off-site: print it, put it on a USB stick at a relative's, or sync to cloud if they choose to. The "keep the manifest hash outside the NAS" idea is right, but it's only applied in Incident mode, after the fact.

**Verdict:** today, with no cameras and a damage loss, the Skill is **somewhat useful** if an inventory was saved before. It is **barely useful** if not. With a damage path (post-incident photos, a before-room gallery, wider categories, an extra-costs section), it would be **very useful**. It would also be differentiated, because flood and fire claims are where lists are longest and most painful (US fire claim severity averaged $88,170 vs $5,524 for theft, ISO via Triple-I).

---

## 2. Synthesis

### 2.1 Top unmet needs (ranked by how many personas hit them and how badly)

| # | Unmet need | Personas | Severity |
|---|---|---|---|
| 1 | Find proof for named items **without** a pre-existing inventory (targeted search in Incident mode) | 1, 5, (2) | Critical: the main emergency path is a dead end |
| 2 | Accept photos, bank statements, boxes and manuals as **ownership** proof; separate ownership from value | 1, 2, 3, 4 | High: "no proof found" is wrong and discouraging |
| 3 | Theft essentials: crime ref, circumstances (discovered, entry point, forced entry), insurer notification, phone/IMEI blocking | 1, 4 | High: claims stall without these |
| 4 | Replacement cost / new-for-old: a labelled user-supplied column next to the purchase price | 3, 4 | High: adjusters reprice everything otherwise |
| 5 | Damage path: post-incident damage photos by date, pre-incident room gallery, keep-damaged-items reminder, extra-costs receipts | 5, 4 | High for flood/fire (most claims by value) |
| 6 | Wider policy check: sum insured vs inventory total, high-risk aggregate limits, specified items, outbuilding/bike/away-from-home, crime-ref and notification conditions, business-equipment exclusions | 2, 3, 4 | High: cheap with `qa`, uniquely valuable |
| 7 | Insurer-ready output: PDF/DOCX, one-page summary, exhibit numbers, readable file names | 4, 1 | High |
| 8 | Camera control and privacy: pick cameras, keep household events out, plain "we don't run face recognition, snapshots are as recorded" | 1, 3 | Medium |
| 9 | Off-site copy of the inventory and keeping it current (prompts to refresh) | 5, 3 | Medium |
| 10 | Wider categories for renters and flood users (clothing, bags, furniture, kitchen, sports kit) | 2, 5 | Medium |

### 2.2 Top friction points

1. **Approval count with no warning or progress.** About 2 per file. Say the exact number before starting ("This will ask you to approve 23 actions") and show "approved 7 of 23" as it goes. Offer a "minimal pack" (primary photo + one receipt per item) to halve it.
2. **The 11-column table** in chat is unreadable on a phone and overwhelming for Sarah or Ann. Use a short 4-column summary in chat; the saved file keeps the full table.
3. **"Last night"** maps to one calendar day. Default to "yesterday 18:00 to today 08:00", and always confirm.
4. **Up-front questions in Inventory mode** (5 of them). Ask only for the receipts folder and the policy PDF, and default everything else.
5. **Jargon in outputs:** "SHA-256", "evidence references", "OCR, please confirm", "possible match", "waiting_approval". See the wording table below.
6. **Expiring camera links** handed to the user with an instruction to "export manually", with no idea how.
7. **The emailed-receipts rule** is a footnote, but for phone-first users it is the main source of value.
8. **Blank letter fields** (name, address, policy number, police ref) that the Skill deliberately never asks for. Fine for privacy, but it should ask for the **crime reference number**, which is not sensitive, and say the other blanks are intentional.

### 2.3 Highest-value features to add (fit a Markdown-only Skill using existing NAS capabilities)

Ranked by value ÷ effort. Each lists the capability used. Items marked *verify* depend on a catalog action whose exact parameters I couldn't confirm from the files.

| # | Feature | How (capability) | Value |
|---|---|---|---|
| F1 | **Targeted proof search in Incident mode** when no inventory exists. For each named item, run Steps 1–4 *scoped to that item*: keyword picture search for its name/type, screenshot search, receipt search by item keywords, extract only those files. | `ug-photo` search-picture / search-screen; `ug-filesystem` find; `ug-document` extract | Fixes the critical dead end. Makes "Claim pack ready by breakfast" true for first-time users. |
| F2 | **Two-part proof status:** *Ownership* (photo in home / box / manual / receipt) and *Value* (receipt / order screenshot / bank statement / none). Replace "no proof found" with "Ownership: photo (3) · Value: needed". | Rules change in inventory-record.md only | Matches how insurers and FOS judge proof. Turns red rows amber. |
| F3 | **Bank/card statement fallback.** Search for statement PDFs (filename contains statement / Monzo / Barclays / Amex, or folder named by user). Use `qa` per statement: "List transactions to [merchant] or of [amount ±1%] between [dates]." Result: "possible value proof: statement line". | `ug-filesystem` find; `ug-document` qa (or extract with an invoice-like schema, *verify*) | Big for renters and missing receipts. Insurers name statements explicitly. |
| F4 | **Incident checklist and circumstances block** (theft): crime ref (ask for it, it's safe), discovered date/time, point of entry, forced entry Y/N, police attended Y/N, insurer notified Y/N, phones blocked with IMEI (pull IMEI from inventory/box photos). For damage claims: water/fire start, rooms affected, damaged items retained, temporary works. | Text in SKILL.md, plus letter template sections | Removes the #1 reason theft claims stall. Practical "what now" help on the worst day. |
| F5 | **Damage evidence finder:** photos with EXIF capture date ≥ incident start (damage), plus room/scene photos in the 24 months before (a "before" gallery). Offer a "Claim [date] – damage" album. | `ug-photo` search-picture with dir + meta EXIF filter (date filtering client-side if no date param, *verify*); create-album | Makes flood/fire useful without cameras. Proves pre-loss condition. |
| F6 | **Expanded policy quote:** sum insured, single-item limit, high-risk/valuables aggregate, specified items list, bikes/outbuildings/away-from-home limits, theft conditions (crime ref, forced entry, unoccupancy), notification time limit, new-for-old vs indemnity, business-equipment exclusion, excess. Then **compare quoted numbers only:** inventory total vs sum insured; items over the limit not named in the specified list. | `ug-document` qa | Unique "wow": answers "am I covered for my bike?" (already in the description) and flags underinsurance before a loss. |
| F7 | **Insurer-ready schedule of loss and exhibits:** columns Exhibit · Item · Make/model · Qty · Age · Bought from · Purchase date · Purchase price · Replacement cost (you add) · Ownership proof · Value proof · Last photographed before loss. Number files E01… in the manifest and the letter (no renaming needed). Try `ug-document` writing to DOCX/PDF; if unavailable, tell the user how to export or print to PDF. | `ug-document` writing; `ug-knowledge` save-text | Turns a developer artefact into what an adjuster processes fastest. |
| F8 | **Police serial list:** a one-page file (item, make/model, serial/IMEI confirmed, colour, distinguishing marks, photo exhibit) for the officer or for Immobilise. | `ug-knowledge` save-text | Seconds to produce. Directly helps recovery and the police report. |
| F9 | **Camera choice and household privacy:** list cameras, ask "include all / choose"; query `event-timeline` per chosen `camera-id`. Mark events the user tags as "household" and leave them out of the timeline file. | `ug-surveillance` cameras, event-timeline (per camera-id) | Unblocks privacy-sensitive users with indoor cameras. |
| F10 | **Extra-costs section:** after a damage/theft incident, receipts dated on or after the incident start for emergency repairs, locksmith, glazier, hire, accommodation. These are exempt from the "services" exclusion *in Incident mode only*. | `ug-filesystem` find + `ug-document` extract | Money people forget to claim. |
| F11 | **Off-site and freshness prompts:** after saving, say "Keep a copy off the NAS (print, USB at a relative's, or your own cloud)" and show the inventory's age in every Incident run ("your inventory is 14 months old; 3 newer receipts aren't in it"). | Text; Step 0 date | Covers the fire/flood "NAS lost too" case and NAIC's stale-inventory problem. |
| F12 | **Category presets:** "Valuables" (current), "Everything for a flood/fire" (adds furniture, clothing, kitchen, bedding, books), "Renter" (adds clothing, bags, shoes, sports kit). | Step 1 instruction text | Fixes coverage for personas 2 and 5. |

### 2.4 Wording changes to prompts and outputs

| Where | Current | Suggested | Why |
|---|---|---|---|
| Proof status | `no proof found` | `Ownership: photos (3) · Value: needed` (or `Ownership: none found on NAS`) | Photos *are* ownership proof (Zurich, PCLA, FOS). |
| Proof status | `possible match` | `Receipt found – please confirm it's for this item` | Plain-language action. |
| Proof status | `matched` | `Receipt matched` | Says what was matched. |
| Serial | `OCR, please confirm` | `Read from photo – please check against the label` | Removes jargon. |
| Policy flag | `price above quoted single-item limit (clause 4.2)` | `Above your policy's £1,500 single-item limit (clause 4.2). Your policy says items over this must be named in your schedule (clause 4.3).` | Still a quote, not advice. It tells the user what to check, which is the whole point. |
| Price column | `Price` | `Purchase price (from receipt)` + a new `Replacement cost (you add)` column | Prevents the adjuster or user treating the historic price as the claim value. |
| Manifest finish | "the manifest's own SHA-256 for the user to keep outside the NAS" | "Here is a 64-character fingerprint of your evidence list. Text or email it to yourself now. Anyone can later check that none of these files changed after today." | Sarah can act on it. |
| Manifest/Devpost | "tamper-evident" (Devpost) | "integrity record" everywhere | Accurate. Adjuster-credible. |
| People in footage | "Never identifies people or vehicles" | "I don't run face or number-plate recognition. Snapshots are included exactly as your cameras recorded them, and you choose which ones." | Stops the "it won't show the burglar" misreading. |
| Camera links | "time-limited playback links the user should export manually" | Letter: "Camera footage is preserved on our home system and can be provided on request." Chat: "These links expire. To keep the clips, export them from your camera app today." | Never ship dead links to an insurer. |
| No cameras, non-theft | Letter: "no camera footage available" | Omit for flood/fire/accidental damage | Irrelevant and reads as a weakness. |
| Window question | "If the user only gives a day, confirm 00:00 to 23:59" | "'Last night' → I'll use yesterday 18:00 to today 08:00 (GMT). Change it if you were out at a different time." | Matches how people describe burglaries. |
| No inventory | "offer to run Inventory mode first" / "not in inventory, no proof found on NAS" | "You haven't saved an inventory yet. That's fine: I'll search your photos and receipts for just these 5 items (a few minutes)." | Removes the dead end (F1). |
| Approvals | "expect about two prompts per file" | "This needs 23 approvals (1 folder + 11 files × 2). I'll show progress as we go. Want the smaller pack (one photo and one receipt per item, 13 approvals)?" | Sets expectations. Gives a choice. |
| Inventory finish | "Tell the user the saved path…" | Add: "Keep a copy away from home. If there's a fire or flood, the NAS may be lost too." | Covers the persona 5 risk. |
| Local-only | (not stated in replies) | First reply: "Everything stays on your NAS. Nothing is uploaded." | Trust, said at the moment it matters. |

### 2.5 User-value story

**One-line problem:** after a burglary, flood or fire, insurers ask you to prove what you owned and what it cost. The proof is usually already on your NAS, scattered across thousands of photos, receipt scans and camera clips, and you have to dig it out on the worst day of your year.

**Quantified pain (sourced):**
- **Few people are prepared.** Only 47% of US homeowners say they've prepared a home inventory (Triple-I/Munich Re 2023 survey). In 2012, 59% had none, and of those who did, 48% had no receipts, 27% no photos, 28% no copy outside the home, and 59% hadn't updated it in over a year (NAIC survey).
- **People don't know what they own or what they're covered for.** 76% of UK adults can't accurately value their possessions, only 39% know contents policies often have a single-item limit, and only 43% say their contents value is up to date (Go.Compare/YouGov, Feb 2024). 32.3% of valuables owners assume high-value items are covered without listing them, and 31.6% have never checked their single-item limit (Norton IB 2026 survey of 549 customers).
- **Underinsurance is common.** The ABI estimated 1 in 5 UK households could be underinsured because they didn't know their contents' worth. MoneySuperMarket estimates around two-thirds of UK households are underinsured on contents. In the US, more than 70% of California fire claimants (2018–23) were underinsured by about 20% on average (Klein, via CNBC, Sept 2026).
- **Claims fail on proof and process.** The FCA found 73% of UK home claims were accepted in 2022–24, so roughly 1 in 4 weren't. Common decline or reduction reasons are disputed ownership or valuation, no forced entry, underinsurance (average), unmet conditions, late reporting, and capped or excluded items (PCLA). The FOS sees both sides: claims declined for lack of receipts (DRN-5376791, from a search excerpt) and declines overturned because a receipt, box and photos *were* enough (DRN-3450004).
- **Insurers scrutinise these exact items.** Aviva's top fraudulently claimed household items are phones, TVs, jewellery, laptops/tablets and watches. Exaggerated loss is the most common fraud type the ABI records (26,900 cases in 2025). Honest claimants with clean proof get through validation faster. Zurich aims to settle straightforward claims up to £3,000 within 24 hours when supporting documents are provided.
- **Deadlines exist.** US policies require a signed sworn proof of loss within 60 days of the insurer's request (ISO HO-3). UK insurers typically allow around 180 days but want notice "as soon as possible" (Ageas).
- **Time to assemble a claim:** I found no reliable published figure. United Policyholders calls the contents inventory "painstaking" and "extremely time-consuming". Our panel's estimate is **4–10 hours** for a 5–10 item theft claim and **days** for a flood/fire contents list without prior records. A targeted NAS search plus an auto-built schedule could bring the theft case to **under 30 minutes of user time (estimate)**. Measure this on test day and report it in the video.

**The story in one sentence:** "Burgled or flooded? Your UGREEN NAS already has the photos, receipts and camera clips. This Skill turns them into an insurer-ready schedule of loss, with proof for every item, your policy's limits quoted, and an integrity record, privately, in minutes rather than days."

**Demo stat you can show from the synthetic library (computed from `expected.json`):** 12 items found. 10 matched to receipts, total **£12,584.92**. 3 items (laptop £2,199, camera £2,399, watch £3,950 = £8,548) sit above the quoted £1,500 single-item limit. That means **£4,048 is above the limit** unless they're named in the schedule (clause 4.3), shown before any loss happens. This is arithmetic on quoted figures, not advice. 2 items (lens, bike) have photos but no value proof: under F2 these show as "ownership: photo; value: needed", not "no proof".

---

## 3. Top 10 recommendations (priority order)

1. **Add a targeted proof search in Incident mode** for named items when no inventory exists (F1). Rewrite the Step 9 fallback.
2. **Split proof into Ownership and Value** and remove "no proof found" for items that have photos (F2 + wording).
3. **Add a theft/damage circumstances block and ask for the crime reference number.** Include a first-hours checklist (police ref, insurer notice, IMEI blocking, photograph before tidying, keep damaged items) (F4).
4. **Add a "Replacement cost (you add)" column** and label the existing price as "Purchase price (from receipt)". Add item age derived from dates (F7).
5. **Expand the policy check** to sum insured, aggregate valuables limits, specified items, bike/outbuilding/away-from-home, theft conditions, notification time limit, and new-for-old vs indemnity. Compare inventory total vs sum insured and over-limit items vs the specified list, by quoting only (F6).
6. **Add a damage path for flood/fire:** post-incident photos by EXIF date, a pre-incident room gallery, an extra-costs receipts section, and a flood/fire letter variant. Drop "no camera footage" from non-theft letters (F5, F10).
7. **Make the pack insurer-ready:** exhibit numbers (E01…) shared by the schedule, letter and manifest; DOCX/PDF via `ug-document` writing if available, or clear export instructions; "footage available on request" instead of expiring links; a one-page summary (F7).
8. **Accept bank/card statements as value proof** via `ug-document` qa on statement PDFs. Guide users to save order emails as PDFs into the receipts folder (F3).
9. **Cut and explain approvals:** state the exact count up front, show progress, and offer a "minimal pack". Give a 4-column summary in chat with the full table in the file. Default "last night" to 18:00–08:00 (friction fixes).
10. **Privacy and trust wording plus resilience:** a camera chooser with household events excluded (F9); plain lines on "no face recognition, snapshots as recorded" and "nothing leaves your NAS"; use "integrity record" not "tamper-evident"; remind users to keep an off-site copy; show inventory age at incident time (F11). Also add a police serial list (F8) as a quick win.

---

## Sources

UK insurer and claims guidance:
- Zurich, Home insurance claims guidance: https://www.zurich.co.uk/insurance/make-a-claim/home-insurance-claims-guidance (fetched)
- Ageas, How to make a home insurance claim: https://www.ageas.co.uk/solved/your-home/how-to-make-a-home-insurance-claim/ (fetched)
- Ageas, What to do if you've been burgled: https://www.ageas.co.uk/solved/your-home/what-to-do-if-youve-been-burgled (search excerpt)
- PCLA, Theft & burglary insurance claims (2 Jul 2026): https://pcla.co.uk/claim-guides/theft-and-burglary-insurance-claims (fetched)
- MoneySuperMarket, How do I make a home insurance claim? (updated 5 Aug 2026): https://www.moneysupermarket.com/home-insurance/making-a-claim (fetched)
- AA, Direct Line, AXA Connect, Admiral, RAC claim pages (search excerpts): https://www.theaa.com/home-insurance/claims ; https://www.directline.com/home-cover/claims/common-questions ; https://www.axaconnect.co.uk/personal-lines/make-a-claim/making-a-home-insurance-claim/ ; https://www.admiral.com/home-insurance/home-insurance-claim-guide ; https://www.rac.co.uk/insurance/home-insurance/guides/making-a-claim
- Homeprotect policy booklets (search excerpts): https://www.homeprotect.co.uk/wp-content/uploads/2023/04/Homeprotect_booklet_Evan.pdf ; https://www.homeprotect.co.uk/wp-content/uploads/2025/03/Homeprotect-Policy-Booklet-Florence.pdf
- Brown & Brown, Claims (prompt notification): https://bbrown.com/uk/claims/ (search excerpt)

Regulators and ombudsman:
- FCA, Home and travel claims handling arrangements (22 Jul 2025): https://www.fca.org.uk/publications/good-and-poor-practice/home-travel-claims-handling-arrangements (fetched)
- Financial Ombudsman decision DRN-3450004 (Aviva, watch/camera proof of ownership): https://www.financial-ombudsman.org.uk/decision/DRN-3450004.pdf (fetched)
- Financial Ombudsman decision DRN-5376791 (Accredited, no receipts): https://www.financial-ombudsman.org.uk/decision/DRN-5376791.pdf (search excerpt only)
- FCA Financial Lives 2024 key findings (renters' contents cover): https://www.fca.org.uk/publication/financial-lives/financial-lives-survey-2024-key-findings.pdf (search excerpt)

Fraud and underinsurance statistics:
- ABI, Fraudsters target bigger payouts… £1.34bn (6 Oct 2026): https://www.abi.org.uk/media-hub/news-post/fraudsters-target-bigger-payouts-as-insurers-detect-134-billion-of-bogus-claims (fetched)
- Aviva, Detected 14% more claims fraud in 2024: https://www.aviva.com/newsroom/news-releases/2025/04/aviva-detected-14-more-claims-fraud-in-2024/ (search excerpt)
- Go.Compare / Insurance Edge, underinsurance survey (Feb 2024): https://insurance-edge.net/2024/02/23/new-survey-highlights-risks-of-underinsurance-on-contents/ (search excerpt)
- MoneySuperMarket, Two thirds of UK households underinsured: https://www.moneysupermarket.com/news/uk-households-underinsured (search excerpt)
- ABI, Is your home underinsured? (1 in 5): https://www.abi.org.uk/globalassets/sitecore/files/documents/publications/public/migrated/home/is-your-home-underinsured.pdf (search excerpt)
- Norton Insurance Brokers 2026 survey: https://www.nortonib.co.uk/2026/05/20/collections-insurance-uk-complete-guide/ (search excerpt)
- Nationwide, Half of renters have no home insurance (2 Oct 2026): https://www.nationwide.co.uk/media/news/half-of-renters-have-no-home-insurance-in-place-despite-average-gbp-25k-value-of-contents (search excerpt)
- Triple-I, Facts + Statistics: Homeowners and renters insurance (inventory 47%; claim severity by cause): https://www.iii.org/fact-statistic/facts-statistics-homeowners-and-renters-insurance (fetched)
- NAIC 2012 home inventory survey via PR Newswire: https://www.prnewswire.com/news-releases/most-americans-havent-protected-their-possessions-from-severe-weather-threats-142446065.html (search excerpt)
- CNBC, Homeowners may be underinsured (26 Sep 2026, Klein data): https://www.cnbc.com/2026/09/26/homeowners-insurance-coverage-gap.html (search excerpt)

US claim requirements:
- ISO HO 00 03 (Duties after loss, 60-day sworn proof of loss), Nevada DOI copy: https://doi.nv.gov/uploadedFiles/doinvgov/_public-documents/Consumers/Home/American_Family/Homesite_HO_00_03_05_11.pdf (search excerpt)
- California DOI Bulletin 2026-5 (100-day proof of loss in emergencies): https://www.insurance.ca.gov/0250-insurers/0300-insurers/0200-bulletins/bulletin-notices-commiss-opinion/upload/bulletin-2026-5.pdf (search excerpt)
- California DOI, Residential Property Claims Guide (ACV vs RC): https://www.insurance.ca.gov/01-consumers/105-type/95-guides/03-res/res-prop-claim.cfm (search excerpt)
- Texas DOI, Home insurance guide and claim filing guide: https://www.tdi.texas.gov/pubs/consumer/cb025.Html ; https://tdi.texas.gov/tips/documents/filing-home-claim.pdf (search excerpts)
- North Dakota Insurance Dept, How to submit a claim: https://www.insurance.nd.gov/how-submit-claim (search excerpt)
- United Policyholders, Home Inventory and Contents Claim Tips: https://uphelp.org/claim-guidance-publications/home-inventory-and-contents-claim-tips (fetched)

Entry files: listed at the top. The demo stat comes from `repo/round2/synthetic-library/out/expected.json`. Policy clauses 4.1–4.3, 6.1 and 8.2–8.3 come from `out/policy/sample-home-policy.pdf`.

## Limits of this review
- The personas are simulated. Behaviour of the UGOS agents (e.g. whether `search-picture` accepts date filters, whether `ug-document` writing can output DOCX/PDF, whether a bank-statement schema exists for `extract`) was not verified on a device. Those items are marked *verify*.
- "Time to assemble a claim" has no reliable published figure. The hours given are estimates.
- Some sources were read only as search excerpts (marked). The FCA, FOS DRN-3450004, Zurich, Ageas, PCLA, MoneySuperMarket, ABI 2026, Triple-I and United Policyholders pages were opened in full.
