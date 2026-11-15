# Round 4 review: customers, claims handler and UI/UX (Home Inventory Claim Pack v2.0.0)

Reviewed 3 Nov 2026. Simulated panel; nothing in the entry was edited.

**Files read:** `repo/skill/home-inventory-claim-pack/SKILL.md`, all of `references/` (especially `conversation.md`, `claim-pack-layout.md`, `incident-paths.md`, `inventory-record.md`, `policy-check.md`, `edge-cases.md`, `disclosures.md`), `img/*.png` (viewed at full size, at 390 px phone width, and the thumbnail at 333×222 card size), `home-inventory-claim-pack-proposal.pdf` (both pages rendered), the synthetic sample packs in `repo/round2/synthetic-library/tests/claims/*-perfect/` (these ship inside `home-inventory-claim-pack-repo.zip`), the `ug-filesystem cpmv` and `ug-photo` entries in `uliya-skill-kit/data/capability-catalog.json`, and round 3's `users.md`, `uiux.md` and `fixlog.md`.

**Round 3 items that are now fixed** (not repeated below): targeted search when there's no inventory; ownership and value proof split; crime ref asked once; first-hours checklist; replacement-cost column; age; expanded policy check; damage path with before gallery and extra costs; exhibit numbers; "footage available on request"; camera chooser; slim and full packs with a stated count; exceptions-first draft; human dates; plain-word voice rules; off-NAS reminder; mock-up badge; WCAG contrast (amber now 5.3–5.9:1, red 6.1–6.6:1, grey 6.6–7.5:1, all above AA); the 4-step gallery-3; the PDF page-2 fill.

**Still open from round 3:** files are Markdown, and the export advice hasn't been checked. Copied files keep camera names. Approval load is lower but still high. Album visibility on a family NAS isn't covered. The business-use exclusion quote and the renewal-time list are missing.

**New in this round:** missing question templates, a checklist that mixes the theft and flood lists, a double ask, prompt counts that don't match their bullets, and sample-pack date errors a claims handler would catch at once.

---

## 0. Top 8 fixes, ranked by impact

### 1. Add the two question templates the insurer needs most: theft circumstances and the damage record
**Problem:** `incident-paths.md` defines the circumstances fields and the damage-record fields. `claim-pack-layout.md` puts them in the letter. But `conversation.md` has no message that asks for them. The model will improvise up to five separate questions, or skip them. Skipping leaves placeholders, and the shipped sample `burglary-perfect/01-claim-letter.md` does exactly that: it contains the literal text "Discovered: [date and time, as told by you]" and "Entry: [as told by you]". A claims handler (persona d) reads "how discovered / point of entry / forced entry / police attended" first; PCLA's top theft-decline reason is no evidence of forced entry. The flood sample letter says "Cause: river flood, as described by you", which is the wrong voice in a letter from the policyholder.

**Change:** add to `conversation.md` after the Item picker. Send it once, and skip any line the user has already answered.

> **Theft details** *(after the item picker)*
> A few details for the letter. Answer what you know and skip the rest. I'll leave those blank.
> a. When did you find it? (for example "Sat 7:30am")
> b. How did they get in? (for example back door, window, not known)
> c. Was anything forced or broken? yes / no / not sure
> d. Have the police been? yes / not yet
> e. Have you told your insurer? yes / not yet
> One line is fine, like "7:30am, back door, yes, yes, not yet".

> **Damage details** *(after the start date and rooms are confirmed)*
> A few details for the damage record. Answer what you know and skip the rest.
> a. What caused it, in your words? (for example "pipe under the sink burst")
> b. When did you first notice it?
> c. How far did it spread? (for example "whole kitchen floor, 2 cm deep")
> d. Are you keeping the damaged items for the insurer to see? yes / no / some
> e. Any emergency work done yet? (for example "plumber capped the pipe")

In `claim-pack-layout.md` Letter rules, add: "A field the user did not answer is written as `not given`, never as a bracketed placeholder. Write the user's words as the policyholder's: 'Cause: burst pipe under the kitchen sink', not 'as described by you'." Then regenerate the sample letters to match (see fix 5).

### 2. Split the first-hours checklist by incident type, give the IMEI at once, and quote the claim deadline
**Problem:** the template at `conversation.md` L41–44 is one message holding *both* the theft and the flood bullet lines. Read literally, a burglary victim also gets "photograph and video the damage before clearing up… keep damaged items" (persona a). Each line packs four actions joined by "·". On a phone and with a screen reader that is one run-on item, not a list. It promises "I'll list any IMEI numbers I find", but IMEIs only arrive in `04-police-serial-list` at the very end. A stolen phone needs blocking in the first hour. `policy-check.md` "Claim-time use" already computes the notification deadline, but no template shows it. The damage list has no make-it-safe step.

**Change:** replace L41–44 with two templates and send only the one that matches the path:

> **First hours: theft**
> While I search, these help most today:
> 1. Report it to the police and keep the crime reference.[ Your policy says: "[quoted theft condition]" (clause [x]).]
> 2. Tell your insurer.[ Your policy asks for notice within [limit] (clause [y]). That's by [date].]
> 3. Ask your network to block any stolen phone or tablet.
> 4. Photograph damage to doors, windows or locks before repairs.
> [If no policy was checked: "If your policy is on the NAS, tell me the file name. I'll quote its claim deadline and theft conditions."]

> **First hours: flood, fire or damage**
> While I search, these help most today:
> 1. Make it safe first: turn off the water at the stopcock, and the electrics if water is near sockets.
> 2. Photograph and video the damage before clearing up.
> 3. Keep damaged items if you safely can. The insurer may want to see them.
> 4. Keep receipts for emergency costs. Save emailed ones as PDFs to the NAS so I can add them.
> 5. Ask your insurer before permanent repairs.

New template, sent straight after the picker when a picked item has a user-confirmed IMEI or serial:

> **To block now:** [item]: IMEI `[15 digits]`. Give this to your network or the maker to block it. It's also in the police serial list.

In SKILL Step 9, load the inventory (read-only) before sending the checklist, so the IMEI and the policy deadline are available.

### 3. Cut the decision load and make every approval count match what the user sees
**Problems:**
- **Double ask:** SKILL Step 13 (L220) asks "slim pack or full? waiting_user", then the Step 15 template (L139–140) asks "Slim or full?" again.
- **No default:** the Step 15 question has no pre-filled answer, which breaks voice rule 3.
- **Count doesn't match the bullets:** the Step 8 "Before saving" template (L109–115) shows four bullets but announces up to 5 prompts, because the tag takes two. A user counting bullets sees one prompt more than promised.
- **Tag purpose unexplained:** the tag's purpose is still unexplained, which round 3 already raised.
- **Letter review on a phone:** Step 14 has no template, so the stressed user gets the full letter to approve on a phone screen.

**Change:**
- Delete "Ask: slim pack (one photo and one value proof per item) or full? waiting_user." from SKILL Step 13.
- Replace the Step 15 template with:

> Here's what I'll put in **[Claims/Claim-YYYY-MM-DD]**: copies of [n] evidence files (your originals stay where they are), the claim letter, the evidence index, [the camera timeline / the damage record][ and the police serial list].
> Your NAS will ask you to approve each step: **[k1] prompts**, one for the folder, one per file and one per document. You can stop at any point and I'll keep what's done.
> Go ahead? (Or say "full" to include every photo and document: [k2] prompts.)

- Replace the Step 8 template with one bullet per prompt:

> Ready to save. Your NAS will ask you to approve [k] steps, in this order:
> 1. Create the folder HomeInventory *(first time only)*
> 2. Create the tag "insured-item" *(first time only)*
> 3. Add that tag to [n] photos and [m] documents, so I can find your proof fast after a loss. The files themselves don't change.
> 4. Create the album "Home Inventory" with [n] photos
> 5. Save the inventory file
> Go ahead?

- Add a Step 14 template that shows only the free-text part, since every item was already confirmed:

> Here's the part of the letter in your words:
> "[circumstances or damage paragraph]"
> Everything else is the list you've confirmed. Reply "ok", or tell me what to change.

Effect on the gallery burglary case: about 10 chat replies plus 12–13 prompts today. With fixes 1, 3 and 4 it is 6 replies plus 12–13 prompts.

### 4. Replace "email yourself a 64-character code" with one action, and stop asking a burglary victim to paste it
**Problems:**
- **Two off-NAS jobs:** "Inventory saved" (L127–131) asks for two separate off-NAS tasks: email yourself the code, and keep a printed or USB copy.
- **Pasting a code in the worst hour:** in Incident mode (L46–47, Step 9) the user is asked, during the worst hour, to find that email and paste 64 characters. On a phone that means switching apps, a long-press, and a hard-to-spot partial paste. A screen reader reads it as 64 characters.
- **Second code at the end:** the claim-pack finish asks for yet another code, even though sending the pack to the insurer already makes a dated external copy.

**Change:**
- In "Inventory saved", replace L127–131 with:

> **One thing to do now:** email this inventory file to yourself. That single email is your copy away from home and a dated record that this list existed today. [How to share a file from the UGREEN app: path checked on test day.]
> If you can't send the file, email yourself this code instead:
> `[full 64-character inventory fingerprint]`

- Replace the Incident "Inventory fingerprint check" (L46–47) with:

> Your inventory from [date] has a fingerprint starting **[first 8]** and ending **[last 8]**. If you emailed yourself the inventory or its code, does it match? yes / no / I didn't email it. Nothing else is needed now.

In the cover summary, the Inventory line becomes "Inventory: saved [date], fingerprint [full 64]; policyholder confirmed it matches their email of that date" for yes, or "…not checked" otherwise.

- In "Claim pack ready", replace the evidence-fingerprint block (L152–154) with:

> When you send the pack, your insurer's copy becomes your dated record. To keep your own as well, email yourself 02-evidence-index.

Keep the full index fingerprint in the evidence index footer note for anyone who asks.

### 5. Make the pack read right to a claims handler: a schedule of loss, file names, honest wording, and coherent sample dates
**Problems found reading the shipped samples (`repo/round2/synthetic-library/tests/claims/`, which are inside the repo ZIP):**
- **Flood before the baseline:** `flood-perfect` has the damage starting **2026-11-01**, but the evidence is "unchanged since inventory of **2026-11-23**", a baseline made three weeks *after* the loss. That is exactly the red flag a handler looks for, and it contradicts the core pitch. All samples are dated 2026-11-23, after the 30 Oct submission, while the gallery uses 23 Oct. `noinv-perfect` says "0 unchanged since inventory of 2026-11-23" in a case with no inventory.
- **Irrelevant lines on damage claims:** the flood summary prints "Crime ref: ________", and its incident line reads "2026-11-01 07:30 GMT to now". "Now" means nothing when the letter is read next week.
- **Small errors:** "Age: 1 years 11 months". Damage photos in `03-damage-record` have no capture date, although the layout requires one.
- **Cross-referencing by hand:** there is no single schedule table. Item blocks suit online forms, but a handler working a 20-item flood claim wants one table. Item blocks cite "E01 photo" with no file name, so the handler has to cross-reference Part A for every exhibit.
- **"At home" overclaims:** "Last photographed at home" claims more than an EXIF date shows. The handler sees a date, not a location.
- **Statement privacy:** the pack copies a *whole* bank statement as value proof, which shows the insurer every payment on it, and nothing warns the user.

**Change (`claim-pack-layout.md`):**
- Cover summary: "Omit the Crime ref line for damage claims. For damage, Incident reads '[Flood/Fire/…] · started [date time zone] · ongoing when this pack was prepared'. Omit the Camera line when no cameras are set up."
- Add a **Schedule of loss** directly under the cover summary in `01-claim-letter`:
  `No. | Item | Make and model | Qty | Bought | From | Purchase price (receipt) | Replacement cost (you add) | Age | Last photo date | Exhibits`
- In item blocks, change `Last photographed at home:` to `Last photo date (camera):`. Change `Ownership proof: E02 photo · E03 serial label` to `Ownership proof: E02 photo (evidence/IMG_2041.jpg) · E03 serial label (evidence/IMG_2044.jpg)`.
- Age rule: "1 year", "2 years", "11 months". Never write "1 years".
- Part A wording: "Photo of the item, dated [EXIF date]" instead of "Photo of the item at home".

**Add to Step 13 decisions (`conversation.md`):**

> E[x] is a full bank statement, so the insurer would see every payment on those pages. Include it, or leave it out and send just that page yourself? include / leave out

**Regenerate every sample pack** with the gallery's clock: inventory 2026-10-23, burglary 28 Oct 18:00 to 29 Oct 08:00 GMT, flood starting after 23 Oct and before 30 Oct. No inventory line in `noinv`. Re-run `score.py all`.

### 6. Make the draft review answerable in one word, and give refresh runs (persona c) their own sections
**Problems:**
- **Mixed reply rules:** the draft-review template (L72–88) mixes reply rules: "1 yes/1 no", serials with no reply instruction at all, and "5 split/5 ok". There's no accept-all.
- **Missing refresh sections:** Step 6 requires "not seen this run" and "new purchases to photograph" on a refresh, but the template has neither, and there's no year-on-year line.
- **Only one account searched:** a family NAS owner isn't told the Skill only sees *their* account, so a partner's or children's photos and receipts in other accounts are silently missing.
- **"Proven" overclaims:** gallery 1 and the summary say "items proven". An insurer decides what is proven.

**Change:** replace the draft-review opening and sections with:

> Your draft inventory is ready: **[n] items, [m] with a matching receipt ([value per currency])**. Check the list below. Reply **"all ok"** to accept it as shown, or reply with just the numbers to change.
> **Is this the right proof?** 1. Stick vacuum: receipt from [merchant], [date], [price]. 2. 50mm lens: bank statement line "[payee]", [date], [amount].
> **Serial numbers read from photos** (check them against the item or box; if one is wrong, reply its number and the right serial): 3. 14-inch laptop: [serial]
> **May be two items:** 5. [description] ([k] photos). Reply "5 split" if it is.
> *(Refresh only)* **Not seen this run:** 6. [item], last photo [date]. Reply "6 gone" if you no longer have it; otherwise I'll keep it.
> *(Refresh only)* **Bought since last time, no photo yet:** [items from receipts]. A quick photo of each adds them.
> **No value proof yet:** [names].

Add to the "Summary under the draft" on refresh runs:

> Since [previous date]: [x] new items, [y] not seen, Proof Score [p0]% → [p1]%, provable value [v0] → [v1].

Add to both inventory Start templates:

> I can only see files in your own NAS account. Photos and receipts in other family members' accounts aren't included unless they're in a shared folder you can open.

Change "items proven" to "items with both proofs" in Proof Score wording, and in gallery 1's "10 of 12 items proven".

Add to `policy-check.md` questions: "12. Period of insurance or renewal date." Add to "Inventory saved": "Your policy renews on [date]. Say 'update my home inventory' the week before, so your limits check is current."

### 7. Make the damage path workable on a phone (persona b): photo sessions, wider items, no repeated questions
**Problems:**
- **Rooms asked twice:** the damage start template asks "which rooms were affected?" even when the first message said "kitchen".
- **No confirmation template for photos:** Step 12b returns up to 60 photos taken since the incident, mixed in with everyday photos, plus up to 10 before photos per room. "The user confirms the damage and before photos", but there is no template for doing that in chat.
- **"Everything" preset never offered:** the preset is required by `incident-paths.md` L57 but has no wording.
- **Hidden cap:** Step 10 caps targeted search at 10 named items, and a flood claim has 20–40.
- **Room grouping can't work:** the Item picker says "group by room", but the inventory has no room field.

**Change:**
- Damage start template: make the rooms clause conditional: "[If rooms not given:] Which rooms were affected?"
- New template, after Step 12b. The parent groups photos into sessions by capture time (a gap of 30 minutes or more starts a new session):

> I found [n] photos taken since [start], in [s] sessions:
> 1. Mon 2 Nov, 07:40–07:58: 23 photos
> 2. Mon 2 Nov, 12:10: 2 photos
> 3. Tue 3 Nov, 09:05–09:20: 14 photos
> Reply with the sessions that show the damage, for example "1, 3". I'll leave the rest out.
> And [b] photos of the [rooms] from before [start]. Use them all to show how it looked? yes / let me choose

- New "Everything" offer, sent once with the item picker on the damage path:

> Floods and fires usually damage more than valuables. Want me to look for furniture, rugs, beds, books and clothes too? Say "everything", or name things to add.

- When the user names more than 10 items:

> I'll search for 10 items at a time so each gets a proper look. Starting with [first 10]. I'll do the rest straight after.

- Item picker guidance: "Group by category; the inventory doesn't record rooms."

### 8. Gallery: make each image readable on a phone and land its value in 3 seconds; show the flood path at least once
**Findings:**
- **Body text unreadable on a phone:** at Devpost phone width (~390 CSS px) the 1500 px images shrink to 26%. The 18–24 px body text in galleries 1–2 renders at about 5–6 px, so only the titles, "83%" and the badge can be read. On a desktop lightbox (~1000 px) body text is about 12–16 px, which is marginal.
- **Gallery 1:** the 3-second takeaway is "83% Proof Score", which means nothing on its own. The real wow, £4,598 of kit over the limit and not specified, found before any loss, sits in 21 px fine print inside the amber box. "10 of 12 items proven" overclaims (see fix 6).
- **Gallery 2:**
  - The subtitle leads with "12 approvals", which shows the burden rather than the outcome.
  - Seven identical rows ("✓ match · unchanged since 2026-10-23") use 40% of the panel to say one thing.
  - "Copy ✓ match" is ambiguous: match what?
  - "E05 fingerprint eca88721…163c7f6" puzzles the reader: why one exhibit's fingerprint?
  - A burglary summary showing a blank "Crime ref ________" looks unfinished.
- **No flood anywhere:** none of the three gallery images shows the damage path, although the thumbnail asks "Burgled or flooded?" (persona b would assume flood isn't supported).
- **Thumbnail:** at card size it passes the 3-second test, but "Still at home" is drawn at 40 px while the other rows are 48 px (`mkimg_v2.py` L90 shrinks long labels), so it looks squeezed.
- **Gallery 3:** clear. Its agent captions (20 px grey) are fine as small print.

**Change (`mkimg_v2.py`):**
- **Gallery 1:**
  - Replace the subtitle with a 30 px bold amber line: "Found before any loss: £4,598 of kit over the single-item limit and not specified". Keep "Saved 2026-10-23 · 12 items · £12,584.92 receipted" as a smaller second line.
  - Change "items proven" to "items with both proofs".
  - Add the caveat to the sum-insured line: "Receipted total is 25% of the £50,000 sum insured (cl. 4.1), items found on the NAS only".
- **Gallery 2:**
  - Subtitle: "“We were burgled last night.” → 3 items · £6,458.99 · 7 evidence files, all unchanged since the inventory".
  - Show only E01–E03, then one row: "E04–E07 ✓ copied and checked · unchanged since 2026-10-23".
  - Rename the column "Copy" to "Copy check", with the value "✓ verified".
  - Delete the "E05 fingerprint" line.
  - Use the freed space for a "Flood or fire?" row in "Also in the pack": "03-damage-record · damage photos, before photos, emergency costs".
  - Crime ref value: "[you add]", matching "Replacement cost [you add]".
  - Move "slim pack: 7 files, 12 approvals" to gallery 3 only, where it is framed as control.
- **Thumbnail:** rename the row "Still at home" to "Last seen", so all five rows render at 48 px.
- **All images:** keep body text at 26 px or more (Pillow size). Anything smaller is decoration.

---

## 1. Persona walkthroughs (v2.0.0 as written)

Turn counts: **R** = chat replies the user must type, **P** = platform approval prompts.

### (a) Jess, 29, renter in a Manchester flat, burgled last night, on her phone, no saved inventory
Stolen: laptop, AirPods, a bracelet, her bike from the communal hallway. No cameras. The policy PDF is somewhere in Downloads.

| Step | Jess sees / types | Friction |
|---|---|---|
| Trigger | "we got burgled last night took my laptop airpods bracelet and my bike" | ✅ Triggers. Items are already named, so there's no picker. |
| Theft start (L29–34) | Sympathy, window "Mon 2 Nov 18:00 to Tue 3 Nov 08:00 GMT. Is that right?", crime-ref line | ✅ Calm and short. ⚠️ No "Nothing leaves your NAS", though voice rule L13 requires it in the first message of each mode. Add "Everything stays on your NAS." to both incident starts. |
| Checklist (L41–44) | Both the theft and the flood lists | ❌ Fix 2. Flood bullets are irrelevant, the bullets are run-on, and there's no claim deadline even though her policy is on the NAS. |
| E3 (L170–172) | "You haven't saved an inventory yet. That's fine…" | ✅ The best fix since round 3: no dead end. |
| Step 10 search | Searches "airpods" as an object word | ⚠️ Object search works on concrete words (`inventory-record.md`). "AirPods" or "iPad" may return nothing. Add to Step 10: "Map brand or product names to object words from the category table (AirPods → headphones, iPad → tablet) and search both." |
| Cameras (Step 12a) | No cameras | ❌ E4 says "No camera events… Want me to check a wider window?" With **no cameras set up**, that question makes no sense. Split E4: no cameras set up → "No cameras are set up, so I'll leave footage out. That won't stop your claim." with no question. Keep the wider-window offer only when cameras exist but recorded no events. |
| Circumstances | (no template) | ❌ Fix 1. She has the officer's card, and the letter otherwise prints "[as told by you]". |
| Decisions, letter, slim/full | Proof checks, then the full letter, then slim/full, asked twice | ❌ Fix 3. Too many screens for a phone. The bike shows "photo, serial · Value needed", which is honest and not discouraging. |
| Approvals | ~10 prompts | ⚠️ Acceptable once announced. Each prompt is a gateway tap. |
| Pack ready (L142–158) | "To send it as a PDF, open it in Files and print or export it to PDF." | ❌ On a phone she doesn't know how to get a NAS folder to her insurer's portal, and the Files export path isn't verified anywhere. Name the real app steps after test day. If `ug-document writing` saved a DOCX, say "Send 01-claim-letter.docx". |

Totals today: R ≈ 7, P ≈ 10. After fixes 1–4: R = 5, P ≈ 10.
**She'd say:** "It found my laptop receipt from 2023 that I'd forgotten. I didn't know what to do with the folder at the end."

### (b) Dev and Amira, homeowners, kitchen flooded overnight from a burst pipe, saved inventory from spring
| Step | They see / type | Friction |
|---|---|---|
| Trigger | "Kitchen flooded overnight, burst pipe under the sink, insurer wants a list" | ✅ Damage path. |
| Damage start (L36–39) | "I'll treat Mon 2 Nov as the start… which rooms were affected?" | ⚠️ Rooms already given (fix 7). For "overnight", the start date is ambiguous across midnight; propose "yesterday evening" and confirm. |
| Checklist | Both lists | ❌ Fix 2. No stopcock or electrics line, which is their first need. |
| Item picker (L49–55) | Grouped "by room", but the inventory has no rooms | ❌ The picker can't group by room as written. It shows categories. The washing machine, dishwasher and coffee machine are there; the kitchen table and rug aren't (Valuables preset). |
| Everything preset | Required by incident-paths L57, no wording | ❌ Fix 7. |
| Damage photos (12b) | Up to 60 photos since the start, mixed with everyday shots | ❌ No confirmation template (fix 7). |
| Before gallery | Scene search "kitchen" before the start | ✅ Strong: proves pre-loss condition without cameras. |
| Extra costs | Plumber and dehumidifier receipts | ⚠️ Both arrived by email. The checklist should say to save them as PDFs to the NAS (fix 2 adds this). |
| Damage record | (no template) | ❌ Fix 1. |
| Fitted kitchen | Units and flooring | ⚠️ They'll name these. Fitted items are usually buildings rather than contents. The Skill shouldn't advise, but it can list them separately: "Fitted items (units, flooring, worktops) are listed separately in the damage record so you can give them to whichever policy covers them." |
| Letter | Shows "Crime ref ________" and "to now" (sample `flood-perfect`) | ❌ Fix 5. |

**They'd say:** "The before photos of the kitchen were brilliant. Picking damage photos out of everything we'd taken that week wasn't."

### (c) The Okafors, organised family NAS owners, annual inventory refresh
| Step | They see / type | Friction |
|---|---|---|
| Refresh start (L23–24) | "Your last inventory was saved on [date] with [n] items…" | ✅ Good. ⚠️ Doesn't say only this account's files are searched (fix 6). |
| Steps 1–4 progress | "Step 1 of 4…" lines | ✅ Clear, with real counts. |
| Draft review | Mixed reply grammar; 14 serials with no reply rule | ❌ Fix 6. They want "all ok". |
| Refresh sections | "Not seen" and "new purchases" aren't in the template | ❌ Fix 6. |
| Policy | Limits quoted | ✅ The over-limit list is the reason they run it each year. ⚠️ No renewal-date nudge and no "items to declare as specified" list they can send their broker. Add to the summary: "To declare at renewal: [items above the single-item limit and not specified], [prices]." |
| Save (Step 8) | 4 bullets, "5 prompts" | ❌ Fix 3. Album exists → "create Home Inventory [date]?", so a new album every year adds clutter. Propose: "Your album 'Home Inventory' already exists, and I don't change existing albums. Create 'Home Inventory [YYYY]' for this year's photos? yes / skip the album". |
| Album visibility | Children's tablets share the NAS | ⚠️ Still unaddressed. Check on test day whether albums created by `create-album` are private to the account, then add one line to the Step 8 template. |
| Saved | Two off-NAS tasks with a 64-character code | ❌ Fix 4. |

### (d) Claire, desk claims handler at a UK insurer, receives the pack
**Accepts quickly:** the cover summary with incident, items, proof counts and evidence; numbered exhibits; ownership and value proof listed separately; purchase price labelled "(receipt)" with a blank replacement cost; specified-item status; "footage preserved, available on request"; serials limited to confirmed ones; the EXIF capture date in Part B; no names in the timeline.

**Queries or slows down:**
1. The sample flood baseline is dated after the flood (fix 5). "Did they build this list after the loss?" This one will be noticed.
2. Bracketed placeholders and "as described by you" in a signed letter (fix 1).
3. No one-table schedule of loss; file names missing from item blocks (fix 5).
4. A full bank statement with unrelated transactions (fix 5). Privacy is the policyholder's choice, but she'd rather get one page.
5. Markdown files. The portal may reject `.md` or show raw pipe tables. Still the main gap from round 3. Before test day, try `ug-document writing` with the pack's text to see whether it returns a DOCX. If it does, make that the default letter format and say so.
6. Copied file names `IMG_0019.jpg` and `r09-photo-receipt.jpg`. The catalog's `cpmv` has `dst` as a single string (example: a folder). On test day, try `dst` as a full file path ("…/evidence/E01-laptop-photo-IMG_0019.jpg"). If it works, prefix exhibit numbers at no extra prompt cost. Copies only; originals are unchanged.
7. "Last photographed at home": she sees a date, not a place (fix 5).
8. Crime ref line on a flood claim (fix 5).
9. EXIF times without a zone ("2026-03-14 18:42:10"). Add the zone or "camera clock, no zone".
10. Missing and wanted: the business-use exclusion quote (round 3, Tom) and a payee or contact block. Leave payee blank by design, but add to the claim-pack-ready "fill in" line: "and how you'd like to be paid, if your insurer's form asks".

**Verdict:** structurally the best DIY pack she'd see this year. Three cosmetic errors in the samples (dates, placeholders, voice) would cost it credibility at first read.

### (e) UX designer and accessibility reviewer
- **Status symbols:** ✓ / ? / ✕ / ! plus words meet "not colour alone". Screen readers announce "multiplication sign No proof" and "question mark Check". That's acceptable, but give the status words first in saved tables ("No proof ✕") so the word is read first.
- **Inline bullets:** in the checklist (fix 2) and the item picker ("1 TV · 2 Games console · 3 Soundbar") these are hard to navigate by voice. In chat, use one item per line when there are more than 6 items.
- **Long codes:** 64-character codes in chat are unusable by voice and on a phone (fix 4). Show first and last 8 characters in chat. Full values go in files.
- **Reply grammar:** must be one pattern everywhere: number plus word, and an accept-all (fix 6). The item picker, decisions and sessions all use numbers, which is good for motor and voice users.
- **Message length:** the theft first message plus checklist, fingerprint check and picker can arrive as about 25 lines at once on a phone. Send the checklist as its own message, then the picker. Drop the fingerprint request from that moment entirely (fix 4).
- **Visuals:** contrast is now fine throughout (measured above). Phone text size is the remaining visual issue (fix 8). The PDF is clean. Its weakest hero tile is "1 item last photographed over a year ago"; swap it for "7 of 7 files unchanged since inventory", which carries the integrity story the flow diagram can't. That doesn't affect word count.

---

## 2. Lower-priority fixes (after the top 8)

| # | Where | Exact change |
|---|---|---|
| 9 | Theft and damage start templates | Add "Everything stays on your NAS." after "I won't send anything to your insurer or anyone else" (or the cloud-model wording per `disclosures.md`). |
| 10 | E4 | Split into "No cameras are set up, so I'll leave footage out. That won't stop your claim." (no question) and the existing wider-window offer for cameras with no events. In `claim-pack-layout.md`, omit the Camera line when no cameras are set up. |
| 11 | SKILL Step 10 | "Map brand or product names to object words from the category table (AirPods → headphones, iPad → tablet, MacBook → laptop) and search both." |
| 12 | Summary | "To declare at renewal: [items above the single-item limit and not specified, with prices]." |
| 13 | Album on refresh | "Your album 'Home Inventory' already exists, and I don't change existing albums. Create 'Home Inventory [YYYY]' for this year's photos? yes / skip the album" |
| 14 | `policy-check.md` | Add "13. Business or professional equipment exclusion." Quote only. |
| 15 | Claim pack ready | Name the actual app steps to share or export the folder (test day). If writing returned DOCX, point to it. |
| 16 | Part B | EXIF time with zone, plus camera model from `meta` (already returned in Step 1). |
| 17 | Damage path | List fitted items (units, flooring, worktops) separately in the damage record, with no cover statement. |
| 18 | PDF tile | Replace "1 item last photographed over a year ago" with "7 of 7 files unchanged since inventory". |

## 3. To verify on test day (each changes wording above)
1. `cpmv` with `dst` as a full file path, to rename copies with exhibit prefixes (fix 5).
2. Whether `ug-document writing` returns DOCX or PDF for the letter, and whether it prompts.
3. Whether a `create-album` album is private to the creating account (family NAS).
4. The real UGREEN app path to share or export a file or folder from a phone, for fixes 4 and 15.
5. The prompt count for the gallery burglary: confirm 12, or 13 with the writing prompt. Make the gallery and PDF match whatever is announced.

## 4. Limits of this review
The personas and their replies are simulated. Turn and prompt counts follow SKILL.md and `capability-map.md` as written, not a live NAS. Phone readability was judged from 390 px and 333 px downscales of the PNGs, not on a device. Contrast ratios were computed from the colour constants in `mkimg_v2.py` using the WCAG 2.x formula.
