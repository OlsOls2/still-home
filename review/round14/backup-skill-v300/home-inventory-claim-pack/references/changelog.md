# Changelog

## 3.0.0 (Still Home)

The Skill is now called **Still Home**. Its folder and name stay `home-inventory-claim-pack`, so existing inventories keep loading. Everything below that runs on a NAS is pending NAS validation; the examples use the synthetic persona Sam.

What you see first:

- **A question, not a form.** The first message asks "If your home burned tonight, what could you prove?" and then "What's the one thing you'd hate most to lose?"
- **First proof before any save.** For that one item you see the months it was photographed at home, its receipt and, if your policy was found, whether it is over the single-item limit. Nothing is written. Then you choose whether to check everything.
- **Tonight Check** is the headline of the full check (it was the "burglary drill" line): how much you could prove tonight, the items over your single-item limit that your policy doesn't name, three things to do this weekend, and your Proof Score.
- **Proof Check**: ask "What changed since my last check?" and you get only the changes: new purchases to photograph, items now a year without a photo at home, and the Proof Score change. If UGOS can run a Skill on a schedule, it offers a monthly run; otherwise it reminds you to ask.

After a loss:

- **Burglary fast lane**: 4 replies and 4 save prompts to a Quick pack (5 if the NAS asks to save the letter draft). Reply 1 says what happened and when (often your first message), reply 2 confirms the items, reply 3 gives the crime reference or "later", reply 4 is "yes, save". The letter review, the details questions, cameras, the policy check and Room Recall no longer come before the pack; they are offered after it. The file fingerprint check runs during the save and needs no reply.
- **Room Recall walk-through**: room by room, asking "Next room?", and ending with a total ("Across 1 room: 3 items on your list, 2 you never listed (Soundbar, Stand mixer), 1 unsure."). It still needs no inventory and adds nothing without your tick.

Under the hood:

- **Probe**: on the first run the Skill checks five things this NAS doesn't document (how photo searches take their words, where photos keep their position, whether room search works, how often the NAS asks before saving, and whether a receipts album can be made). It reads only, picks a fallback for each, keeps the results with the inventory, and tells you one line: "Checked what this NAS supports (5 checks)."
- **Homes**: one NAS can keep separate inventories for more than one home, each with a short label you choose (for example "Mum's house"), in Still Home/[label]. One home needs no label and stays in HomeInventory, with its claims in HomeInventory/Claims. A renter's move-in and move-out record is listed as not built.
- **UK and US, owners and renters**: £ or $, "excess" or "deductible", "contents" or "personal property".
- **Plain words**: "save prompt" instead of "approval"; "a file fingerprint (SHA-256) that shows the file hasn't changed" on first use, and never described as proof for the insurer; after every save, "Keep a copy off the NAS (USB or cloud) so it survives a fire."
- **Model**: uses the NAS assistant's selected model; a local model keeps photos on the NAS.
- **Shorter main file**: SKILL.md is under 3,000 words. Delegations for optional paths (receipt photos, receipt images, policy questions, tagging and album, targeted search, cameras, damage photos, the letter and copies) moved into the capability map unchanged, except that the letter's camera line now reads "Camera events: not reviewed in this pack" because cameras are offered after the pack. No new catalog action is used.
- After-pack saves have their own files: 04-camera-events, 05-copy-record, 06-additional-items, one save prompt each.
- **Policy in the first proof**: the opening names the policy it found and says "say 'skip policy' if you'd rather I didn't"; the single-item limit is quoted unless you do.

## 2.3.0

- **Quick pack** (pending NAS validation): a claim pack is now one folder and three documents: the claim letter, the evidence index, and the incident record (camera events and the police serial list) or the damage record. That is 4 approvals, or 5 if the NAS asks to save the letter draft. Before, a burglary pack needed 12.
- **Your files stay where they are**: nothing is copied by default. Each exhibit names the file's original place on the NAS, and its fingerprint is checked again on the original before the pack is saved. The evidence index lists, per file, the item, what it shows, where it is, its fingerprint, whether it is unchanged since the inventory, and the months the item was seen at home.
- **Copies if you want them**: the Skill asks "Want copies of the 7 files in the pack too? That's 7 more approvals (11 in all)." Copies go in an evidence folder; two files with the same name cost one extra approval only when copying. Copies can also be added later, with a short copy record.
- Approval counts in the tests: burglary 4 (5 with the letter draft), 11 (12) with copies; burglary without an inventory 4, or 11; flood 4, or 13.
- **First hour on test day**: five ordered checks with what passing looks like and what to do if one fails.
- The Renewal Watch and Receipts to file album instructions moved into the policy and inventory references, and the Room Recall searches into the Room Recall reference; the main file is shorter. No behaviour changed there.

## 2.2.2

- **No step changed; test data and wording only.** The T14 study test (Room Recall before and after a burglary) used to show the laptop "still there", while the T9 claim for the same burglary lists it as stolen. The after photo now shows the laptop and games console gone and the TV still there, so T14 agrees with T9. Validation lists the new T14 pass criteria. The scorer checks that T14 agrees with T9.
- Two status words in the inventory matching rules now come before their symbols ("Matched ✓", "No value proof ✕"), as everywhere else since 2.2.0.

## 2.2.1

- **Seen at home in the claim**: every item block in the claim letter now has a "Seen at home" line ("11 of the 12 months before the loss · not seen in April 2026 · last at home 2026-10-18"). With an inventory, the timeline search re-runs for the claimed items so the line ends at the loss.
- **Weakest proof said plainly**: when a claimed item has no photo at home in the 12 months before the loss, the Skill says so in chat, says when it is the costliest item, and suggests other proof (a card statement, an earlier photo, a valuation, or its listing as a specified item). Nothing is hidden or softened in the letter.
- **One object, many photo sessions**: photos of the same object on different dates are one item. The extra sessions only date it in the timeline; they are not fingerprinted or copied into a pack, so proof-file counts do not grow with everyday photos.
- **Receipts album fallback**: if the NAS rejects TOTAL as the album keyword (the catalog lists file-type values for that field), the optional Receipts to file album is skipped; the receipt text searches still run. Added to the test-day checks.
- The timeline example now uses the laptop: "seen at home in 11 of the last 12 months; not seen in April". The saved file names the missing months when 1 to 3 are missing.
- The data-flow disclosure now says "the Skill itself calls no outside service" and points to what a cloud model receives, instead of "uploads nothing".
- Synthetic test data: the laptop now has everyday photos at home across 11 of the 12 months (none in April 2026). Validation lists the scorer counts.

## 2.2.0

Safer runs:

- **Files with the same name**: when two evidence files share a name (two IMG_0412.jpg from different phones, two receipt.pdf), the second is copied into its own folder, evidence/[exhibit number]. That costs one extra approval, which is counted before starting ("+1 per name clash").
- **Search caps**: every photo search reads one page of up to 100 results, and photo details are read for at most 100 of them. The Possession Timeline keeps its limit of 3 pages.
- **Room Recall when scene search fails**: if scene and classify search find nothing, or return only categories, the Skill searches for everyday objects in that room (living room: sofa and TV; kitchen: oven and fridge; bedroom: bed and wardrobe; study: desk and monitor). It keeps photos that show at least 2 of them. Still at most 6 photos per room, and nothing is added without a tick.
- **Search value format**: the capability map now notes that ai-object-name, ocr-contains and dir are typed as objects with no documented format. Checking that format is the first test-day check, and a fallback is given.

Clearer conversation:

- Words come before symbols in every status ("Matched ✓", "Limit:"). The timeline is said in words ("Seen at home in 11 of 12 months; not seen in [month]"), and the month strip appears only on request.
- Approvals are announced as a sum ("1 folder + 7 copies + 4 documents = 12 taps, about a minute"), and each one is introduced as "Approval 5 of 12 · copying E04 Watch receipt". There is now wording for when the NAS asks for more than announced, and a resume phrase: "carry on with my claim".
- The Proof Score says it shows how much proof you have, not a payout estimate.
- Before saving, the user is told who on the NAS may see the album and tag, and can choose "file only".
- US wording set (deductible, scheduled items, proof of loss, police report number, shut-off valve), plus two new policy questions: whether this kind of loss is covered, and when a signed proof of loss is due (18 questions in all). A one-time warning that a NAS in a basement or flood-prone room needs a copy kept elsewhere.
- The Skill looks for the policy itself (names containing policy, insurance or schedule) before asking about it.
- Real steps for emailing the inventory to yourself (exact menu names pending NAS validation), and a one-page printable summary instead of a 64-character code.
- Each loss type gets its own opening, so a burglary no longer starts with "Lost a whole room?". Claims without an inventory now also get the seen-at-home line for each item.
- Room Recall asks whether to use or skip photos with people.
- Synthetic test data: shop and product names that turned out to belong to real companies were replaced with neutral ones.

## 2.1.0

New features:

- **Room Recall** (Step 10b, [room-recall.md](room-recall.md)): after a fire, flood or burglary, rebuilds a room's contents from the last year of ordinary home photos. Each object is marked on your inventory, seen in your photos but not on your inventory, or unsure; nothing is added without the user's tick. Burglary compares before and after photos and never calls anything stolen. Scene search, then object search, then a folder the user names. At most 6 photos per room and 5 rooms, stated up front, resumable room by room. People in photos only date objects and stay out of the pack.
- **Possession Timeline and "photographed at home"** (Step 2b, [possession-timeline.md](possession-timeline.md)): a month-by-month strip per item for the last 12 months. Uses photo positions from meta where present, asks once which place is home, and records only at home, elsewhere or place not recorded, never coordinates; date-only when no positions exist. The pack field is renamed "Last photo date (camera)" with its place label. Two items of one type are split only by brand or colour, with a caveat. The re-photograph list uses the last photo at home.
- **Renewal Watch** (Step 5b): reconcile on last year's and this year's policies (qa per file if reconcile gives no per-term quotes), what changed, the limits check re-run against the inventory, the renewal date confirmed and a refresh suggested the week before.
- **Policy gaps**: 16 quoted policy questions, including period of insurance, outbuildings and away-from-home limits, the insurer's required documents and the business-equipment exclusion. The claim deadline is given as a date, the excess is quoted, the required documents become a checklist in the pack-ready message, and alternative value proofs are listed when there is no receipt. An optional specified-items list for the insurer (saved on a yes, never sent).
- **Receipts to file** smart album (create-album-condition with ocr-contains TOTAL), optional, one prompt; read with album-detail on a refresh. The text searches still run, so nothing depends on the album updating.

Conversation and pack fixes (from user and UX review):

- Theft and damage details templates; unanswered fields are "not given", never bracketed placeholders, and the letter is in the policyholder's first person.
- Separate first-hours checklists for theft and for damage (with a make-safe line), the deadline as a date, and a "To block now" IMEI line straight after the picker.
- Slim pack by default with one exact prompt count; the double slim-or-full question is gone; every write batch lists one line per prompt.
- Off-NAS copy simplified: email the inventory file to yourself; at claim time only the first and last 8 characters of the fingerprint are checked.
- Schedule of loss under the cover summary; exhibit file names in item blocks; "camera clock, no zone" in the integrity record; no Crime ref or "to now" on damage claims; age wording fixed ("1 year", not "1 years").
- Bank-statement privacy decision before a whole statement goes in the pack.
- One-word reviews: "all ok" for the draft and "ok" for the letter paragraph.
- Refresh runs show "not seen this run", "bought since last time" and a "Since last inventory" line; a dated album instead of changing the existing one.
- Family-account note in both inventory start messages.
- Damage photos grouped into sessions; the "Everything" offer; batches of 10 for long item lists; fitted items listed separately.
- Item picker grouped by category (new Category column).
- Status "✕ No value proof" replaces "✕ No proof"; "items with both proofs" replaces "proven".
- No cameras set up gives a statement, not a question (E4a/E4b); brand names mapped to object words for search; "Everything stays on your NAS" in incident messages.

Samples and tests:

- Every sample inventory is dated 2026-10-23, before every loss and before 30 Oct 2026; no 2026-11-23 dates remain.
- Tests T13 to T19 added (Room Recall, timeline, renewal); the former T13 to T15 are now T20 to T22.

Technical:

- 33 catalog actions (album-detail and create-album-condition added). `timeline`, `search-picture location` and `search-screen` location are not used because they are state-changing or undocumented.
- SKILL.md trimmed; the index-not-ready fallback and voice-note delegations moved into references.

## 2.0.0

Differentiators:

- Proof baseline: every confirmed evidence file is fingerprinted the day the inventory is saved; at claim time each file is re-checked and reported "unchanged since [date]", "changed since inventory" or "found during this claim".
- Ownership and value proof are shown separately; bank and card statement lines are accepted as value proof after the user confirms them.
- Proof Score, burglary drill line and the three cheapest actions that raise the score.
- Quote-only policy limits check: sum insured, single-item limit, valuables limit, specified items, bicycle limit, excess, notification limit, theft conditions and the average clause.
- Last-seen list of items not photographed for more than 12 months.
- Incident mode works without a saved inventory through a targeted proof search for the named items.
- Separate theft and damage paths: crime reference, circumstances block, first-hours checklists, police serial list; damage photos found by date, before gallery, emergency-cost receipts and a damage letter with no camera section.
- Insurer-ready pack: cover summary, item blocks with purchase price, replacement cost for the user to add and age, numbered evidence index with copy checks, slim and full packs.

Technical changes:

- Receipts found by their text (ocr-contains, OCR and screen search) as well as by file name.
- Run budget per run, one category per identification call, vision on the primary photo only, label reading only on photos whose text mentions a serial; resumable drafts.
- Hard-coded timezone line removed; the NAS timezone is used, with an offset for each end of the window. "Last night" means 18:00 yesterday to 08:00 today, confirmed.
- Tag id read again after tag-add; all files tagged in one tag-add-file call.
- Cameras listed for every status with include-deleted; camera choice; person names stripped from summaries; snapshots requested with purpose export_request and copied into the pack when a file is returned.
- Matching rule 0: a serial or IMEI printed on a receipt that equals the confirmed serial.
- Inventories always saved in a fixed HomeInventory folder.
- Claim folder created with one mkdir with parents true; copies one per call with the exact prompt count announced.
- Conversation templates, capability map, policy check and incident paths moved into references.
- Inventory fingerprint: the saved inventory file is fingerprinted and the value shown in full, for the user to email to themselves; at claim time it can be checked against the code they kept. The Skill cannot send email or write outside the NAS, so the off-NAS copy is the user's step.
- Photo index not ready: the fallback lists image files with file-agent and reads meta on those paths, instead of another index search.
- Camera status values treated as undocumented; no claim about which cameras each value lists.
- Photos with a person visible are left out of the pack unless the user adds them; nobody is described or identified.
- The possible approval prompt for the letter draft is announced before writing.
- Incident messages say nothing is sent to the insurer or anyone else, instead of "nothing is sent anywhere".

## 1.1.0

Photo groups kept whole for serial reading; vision fallback for receipts; exact saved table, ISO dates and non-item receipt exclusion; previous-inventory load and refresh diff; all-status cameras and DST-aware windows; SHA-256 of originals and copies; index fallback and per-category caps; serial and IMEI confirmation.

## 1.0.0

First working draft, October 2026, written during the Hackathon.
