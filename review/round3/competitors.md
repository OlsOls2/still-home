# Competitive intelligence: UGREEN Hackathon 2026 on AI NAS
Entry under review: **Home Inventory Claim Pack** (track: Automate Your Workflow) – https://devpost.com/software/home-inventory-claim-pack
Compiled 30 Oct 2026, 11:15–12:30 GMT. Companion data: `/workspace/work/ugreen/review/round3/competitors.csv` (all 50 public UGREEN project pages found). Raw HTML and parsed text are in `/workspace/work/ugreen/review/round3/raw/` (`pages/*.html`, `pages.json`, `direct.txt`).

---

## 0. Headline

1. **Our niche is the most crowded one in the hackathon.** Of the 50 public UGREEN submissions I could find, **12 (ours included) are "home inventory / insurance claim pack" Skills**, and 4 more are close warranty or receipt cousins. That makes about 1 in 4 visible entries. Many teams were clearly steered to the same idea by the same AI assistants, and at most 30 finalists will be picked from 829 participants.
2. **Our current pitch is no longer distinctive.** Almost every rival also claims a SHA-256 manifest, Strong/Partial/Missing proof ratings, five-expert orchestration, "never invents a price", "no face ID", approval-gated writes, a static checker pass with 0/0, and "nothing leaves the NAS". Judges will read these as the minimum for this niche, not as innovation.
3. **The organisers have said plainly that they penalise AI-sounding text.** The official FAQ says: *"be human where it counts. Many projects now sound the same because AI wrote them. Judges want to hear your ideas in your own words."* It lists naming, the text description, the PDF answers and the core idea as places to **skip AI**. In this niche the rival pages read almost the same, often word for word ("Your NAS already holds the proof"). The best single lever left is a rewrite in Olly's own voice, with a real personal angle.
4. **We can still win on positioning.** Three angles are open: UK-native insurance mechanics (underinsurance/"average", single-article limits, specified items), **"proof it was still there"** (last-photographed freshness), and **surviving the loss of the NAS itself**. Section 4 has the recommended lines.

---

## 1. Visible competing projects

**Method:** the project gallery (https://ugreenhackathon.devpost.com/project-gallery) is **not published yet** ("The hackathon managers haven't published this gallery yet"), so page 2+ doesn't exist. Instead I harvested Devpost's public search JSON endpoint (`https://devpost.com/software/search?query=…&page=N`) with about 150 queries. I then fetched every candidate page and kept the ones whose "Submitted to" block links to ugreenhackathon.devpost.com. **This is a lower bound.** Search only surfaces projects whose text matches a query, and drafts and unpublished pages are invisible. The hackathon has 829 participants.

Apparent quality is my read of the public page only: depth, specificity, evidence of testing and images. The PDF and ZIP are not public.

### 1a. Direct competitors (same idea): 11 rivals

| # | Project | URL | One-line idea | Apparent quality | Overlap |
|---|---|---|---|---|---|
| 1 | **ClaimReady** | https://devpost.com/software/claimready-tfrdxo | Claim mode + inventory mode. Evidence matrix (ownership/value/loss), **policy coverage check** (covered event, exclusions, deductible, item limits, **notification deadline with the date calculated**), missing-evidence checklist **with alternatives** (bank statement line, retailer order history, a valuation, "export a camera clip before it expires"), sealed folder with an **append-only** SHA-256 manifest, re-runnable as new proof turns up, voice-memo transcription, people-photos excluded by default | **Very high.** 1,127 words, 12 steps and 16 delegation templates, 8 references, crash-safe sealing. Strongest rival | Near total |
| 2 | **Home Inventory Keeper** | https://devpost.com/software/home-inventory-keeper | One per-item record across 10 modes: receipt intake inbox, warranty/return-window "watch", answers from manuals, a maintenance log, claim, **move-out kit**, estate export | **High.** 1,336 words, honest about the platform (no scheduler, so it shows reminders on open). Broadest scope | High (inventory + claim) |
| 3 | **Homeproof** | https://devpost.com/software/homeproof-2n1rgy | Room-photo walkthrough becomes a reviewed inventory with confirmed/probable/none matching, claim pack, warranty tracker and **CSV**. Incremental re-runs. **Answers the "NAS burns with the house" objection** (small portable pack plus an off-site copy reminder) | **High.** Did a **local dry run with 12 real photos** and lists the 12 holes it found and fixed. Very credible technical story | Near total |
| 4 | **Claim Evidence Pack** | https://devpost.com/software/hi-05awpv | One sentence in, verified evidence folder out. **Five claim types** (theft, damage, **deposit dispute**, **parcel "delivered" but missing**, warranty). **Reconciles against the other side's document** (landlord deduction letter, insurer's claim list) | **High.** 787 words, playbooks per claim type, the most gallery images (about 13) | Near total (incident side) |
| 5 | **Claim-Ready** | https://devpost.com/software/claim-ready-kc431p | Inventory with a **"Claim-Ready score"** (share of documented value that is fully proven, plus the 3 proofs that would raise it most). Coverage check (limits, sub-limits, deductible, valuation basis). **Hashes recorded at inventory time and re-verified at claim time** | High. 634 words, tight | Near total |
| 6 | **ClaimReady Home Inventory** | https://devpost.com/software/claimready-home-inventory | Inventory row per durable item with strong/medium/candidate links and SHA-256 per file. Claim mode by affected room, quoting the deadline and deductible | Medium-high | Near total |
| 7 | **Incident Claim Pack** | https://devpost.com/software/incident-claim-pack | After theft/leak/fire: camera events, ownership photos, receipts, then a claim statement, itemised schedule and missing-evidence list, copied into one folder. Resumes from the failed step | Medium-high (355 words, precise) | Near total (incident side) |
| 8 | **Claim Proof Pack** | https://devpost.com/software/claim-proof-pack | Per-item proof matrix (Proven/Weak/Missing), before/after split, "chain-of-custody from digital forensics" framing | Medium | Near total |
| 9 | **Homemaker** | https://devpost.com/software/homemaker | One receipt pipeline with three uses: "still under warranty?", proof-of-ownership inventory, monthly spending view. Handles Minguo-calendar dates | Medium. Authentic voice (Taiwanese author) | Partial |
| 10 | **Insurance Claim Pack** | https://devpost.com/software/insurance-claim-pack | One sentence ("my bike was stolen…") produces a claim folder with draft statement and missing proofs | **Low-medium.** Thin page, and it says the Skill and proposal were "written by Claude… an autonomous AI agent" | Near total |
| 11 | **claim-ready** (Ber254) | https://devpost.com/software/claim-ready-t5keyv | "Urgency-first" claim file from photos and invoices. Author is a **licensed insurance advisor** (LatAm) | Mixed. Strong **domain-expert story**, GitHub, a Vercel demo site and a video. But it "extracts estimated value" and the technical depth is thin | Near total |

A further rival appears only on GitHub: **OmniClaim Guardian** (`omni-claim-guardian`) – incident + warranty + invoice reconciliation with "cryptographic evidence chaining". https://github.com/kevin9327/UGREEN_AINAS2026. Seen in search results only; not opened.

In the official community thread, a participant (jon_andrei04, 29 Oct) also posted this exact idea for the Innovation track ("keeps an insurance-ready list… finds a pre-loss photo and receipt… drafts the contents claim"). That is another likely entrant. Source: https://community.ugreen.com/nas/#/pagesD/circle/post?id=1548

### 1b. Adjacent (receipts / warranty / household paperwork / evidence packs)

| Project | URL | Idea | Overlap |
|---|---|---|---|
| Warranty Claim Finder | https://devpost.com/software/warranty-claim-finder | "Is my dishwasher still under warranty?" Finds the receipt, card and manual, cites the end date, builds a claim pack | Medium |
| warranty-rescue | https://devpost.com/software/warranty-rescue | Warranty check with quoted lines behind every date | Medium |
| Paper Trail (kd10eo) | https://devpost.com/software/paper-trail-kd10eo | Receipts/bills/warranties register, flags what is expiring, Q&A with the source file | Medium |
| Household Document Steward | https://devpost.com/software/household-document-steward | Bills, policies, warranties: what's due, what's overpriced, what's missing | Low-medium |
| ChronoVault | https://devpost.com/software/chronovault-5kyx3s | Deadlines from contracts, invoices and warranties | Low |
| Deposit Shield | https://devpost.com/software/deposit-shield | Lease + move-in photos become a dated, SHA-256 deposit evidence pack (Korea) | Medium (same evidence-pack pattern) |
| ProveItsMine | https://devpost.com/software/proveitsmine | Photographer's proof pack for a copied photo | Pattern only |
| Paper Trail (1j9e3b) | https://devpost.com/software/paper-trail-1j9e3b | Freelancer bank debits vs invoices | Low |
| Malaf | https://devpost.com/software/malaf | Visa/application documents vs checklist | Low |

### 1c. Everything else visible (no overlap). Full list in the CSV

- **Memories:** Family Memory Curator, Family Recipe Box, Heirloom Voices, Remember When (dementia reminiscence), Remembrance Card, Unphotographed Years, Missing Moments, Family Footnotes, Narrow Photo Search, Lifeboat (backup-gap finder).
- **Creators:** CineVault AI, ClipVault AI, Shoot Culling Assistant, Shoot-to-Delivery, Consent Recall Map, pre-publish-check.
- **Privacy:** share-preflight, Pre-Share Check.
- **Work/other:** Continuity AI, NexusGraph AI, Personal Research Vault, Cheat Sheet Creator, FolderHandoff, Q-Data Agent, METAVISION, MeeBox (reseller), Mesheco Hatchery Desk, Dubai Souk AI, Surveillance Watch Digest.

**Observations on the field:**
- The best entries share a style: pure-Markdown orchestration, all 5 delegation states handled, a catalog-mapped capability list and a static pass. That is now table stakes.
- Some entries go off-platform (Python, Docker, FastAPI, ONNX, NPU: CineVault, ClipVault, NexusGraph, METAVISION, Q-Data). The rules ban scripts and binaries in the ZIP, so these will likely score badly on technical fit. They are not a threat.
- The memorable entries have a **specific human or a specific moment**: dementia sessions, a Nairobi hatchery, Korean rental deposits, French e-invoicing, Minguo-calendar receipts, a licensed insurance advisor. Generic "household" pitches blur together.

---

## 2. What UGREEN's judges want: signals found

**Official sources:**
- Overview: https://ugreenhackathon.devpost.com/
- Rules: https://ugreenhackathon.devpost.com/rules
- Resources/FAQ: https://ugreenhackathon.devpost.com/resources
- Updates: https://ugreenhackathon.devpost.com/updates
- Discussions: https://ugreenhackathon.devpost.com/forum_topics
- Starter kit: https://ai.ugreen.com/pages/hackathon-starter-kit
- Community launch post: https://community.ugreen.com/nas/#/pagesD/circle/post?id=1548

**Judging mechanics (Rules):**
- Round 1 starts with a **pass/fail viability gate** ("reasonably fits the theme and reasonably proposes an AI NAS solution").
- Eligible entries are then scored on **four equally weighted criteria**:
  - User Value
  - Innovation & Differentiation ("substantive new function, interaction, or workflow that differs from conventional AI tools and existing solutions")
  - Technical Quality (sound orchestration, appropriate CLI and expert use, permissions and errors, "reliable execution appropriate to its development stage")
  - AI NAS Fit & Validation ("meaningful use… rather than merely running on NAS")
- **Two "Most Creative" $5k prizes go to the highest Innovation & Differentiation scores.** In a crowded niche, that criterion is where we are weakest.
- "A lack of NAS runtime evidence will not, by itself… lower its Round 1 score." Judges score the PDF and ZIP on the proposed functionality and **validation plan**.
- **Round 1 scores do not carry over.** Round 2 judges re-test on the NAS and check "whether the ideas in the Round 1 Submission were delivered". Don't over-promise in Round 1.
- Round 1 judging runs 16–19 Nov PT; finalists are emailed 21 Nov 00:00 PT.

**AI use and "own words" (Resources FAQ). The most important soft signal:**
> "You must list every AI tool you used, and how you used it, in your disclosures. Our advice: be human where it counts. Many projects now sound the same because AI wrote them. Judges want to hear your ideas in your own words… 🔴 Where we recommend you skip AI: Naming your project; Writing your text description and PDF answers; Coming up with your core idea."

This is a recommendation, not a rule. Disclosure of every AI tool **is** required: in SKILL.md or its references for the ZIP, and identified in the proposal. The Rules also require "original work of the Entrant". **Implication for us:** the Devpost text and the PDF answers should be reworked by Olly into his own voice, with a concrete personal reason, and the disclosure should be honest about how AI was used.

**Proposal format (Rules):**
- 10 questions, **≤500 English words in total**, PDF ≤1 MB.
- Licence info, names and consent declarations are excluded from the count.
- Q5 asks explicitly how the idea differs from **existing tools or common AI solutions**.
- Q9 asks for **two core test cases and one edge case**.
- A participant asked whether diagrams are allowed in the PDF (forum, 29 Oct). There is no answer yet: https://ugreenhackathon.devpost.com/forum_topics/45727-proposal-pdf-inclusions

**Package (Rules + starter kit):**
- SKILL.md is required, with frontmatter: name 2–64 characters, description ≤1,024 characters.
- References must be linked directly from SKILL.md.
- No scripts, manifests or binaries. ≤10 MB, ≤1 MB per file, ≤100 files.
- No TODO/TBD placeholders.
- The **starter kit says README.md is "Recommended. Explain in more conversational language who it is for and how to use it."** Our ZIP has no README.md. That is an easy add, and a natural place for our human-voice explanation.
- Starter kit checklist the judges will likely mirror:
  - every step maps to a real capability
  - each step uses the previous step's real output
  - confirm before deleting, moving, overwriting or sharing
  - "if no result is found, say so clearly and stop. Do not substitute similar content"
  - the name and description must not exaggerate
  - **"Do not access content without the user's authorization or transmit user data externally without their knowledge."**

**External data flows (FAQ):** a Skill may use cloud AI models supported by Uliya, but you must "identify external services and data flows in your Proposal". Home Inventory Keeper states up front that if a cloud model is enabled in Uliya, the content goes to that provider. **We should state the same honestly**, rather than only "nothing leaves the NAS".

**Capabilities UGREEN emphasises (starter kit §6):**
- **Areas:** Files, Albums, Documents, Knowledge (incl. transcription), Video/Music, Surveillance.
- **The kit's own example prompts:** dedupe Downloads; a travel album by person/time/place; meeting transcript to minutes; *"find this year's contracts and invoices, extract key information, and organize them into an archive"*; *"check whether there were any unusual events in the garage this week"*.
- **Encourages chaining:** "find files first, then read documents, then organize them into an archive".

Our Skill already chains 5 of the 6 areas. The one we don't use is Video/Music. **Knowledge transcription (voice memo) is unused by us** but is used by ClaimReady.

**What UGREEN says is missing from its Skill Hub (LinkedIn, ~9 Oct):** "a NAS Document Diff Comparison Skill… a NAS home ledger that automatically parses bill screenshots… AI photo cleanup to remove duplicates and blurry photos". https://www.linkedin.com/posts/ugreen-group-limited_we-are-going-to-launch-something-exciting-activity-7514154678205685760-eduI
Neither home inventory nor insurance is on their wish list. Receipt and screenshot parsing is, and we already do it (search-screen for order screenshots).

**Existing Skill Hub (official Skills):** subtitle matching, local media playback, music recommendations, document summarisation, and similar. No inventory or claim Skill. https://skills.ugreen.com/us/skill-hub/ Top projects are "eligible for launch on UGREEN AI NAS Skill Hub" (UGREEN on X: https://x.com/UGREENOfficial/status/2113329543230402571).

**Updates/Discussions:**
- Only one official update (29 Oct): join the Community; Office Hours and AMA sessions are promised.
- A community giveaway runs until 8 Nov 23:59 PT: comment your track, the problem and a one-sentence description to win a dock.
- Forum questions so far are unanswered: gateway approval scope per invocation vs batch; the Photos timeline date source when there's no EXIF; diagrams in the PDF; excluded countries.
- **No webinar notes, judge names or official examples have been published.** Judges are listed only as "a panel of qualified judges".

**Inconsistency worth knowing:** the gallery filter labels the tracks "Automate Your Workflow / **Understand Your Life** / Unleash Your Creativity / **Explore Your Imagination**", while the overview says "Bring Memories to Life" and "Open Innovation". The FAQ says all prizes are open to every track.

---

## 3. How differentiated are we?

### vs. hackathon rivals
**Low as currently pitched.** A side-by-side of what we claim:

| Our claimed feature | Rivals that also have it |
|---|---|
| Inventory mode + incident mode | ClaimReady, Claim-Ready, ClaimReady HI, Homeproof, Home Inventory Keeper, Claim Evidence Pack (planned) |
| Receipt↔item matching with match / possible / no proof | All 11 (Strong/Partial/Missing, Proven/Weak/Missing, confirmed/probable/none…) |
| SHA-256 manifest of originals and copies | Claim Evidence Pack, Claim Proof Pack, Claim-Ready, ClaimReady (append-only), ClaimReady HI, Deposit Shield |
| Camera event timeline, no face/plate ID | Claim Evidence Pack, Claim Proof Pack, ClaimReady, Incident Claim Pack, Insurance Claim Pack |
| Policy quote for single-item limit | ClaimReady (fuller), Claim-Ready (fuller), ClaimReady HI (deadline + deductible) |
| Draft claim letter | ClaimReady, Incident Claim Pack, Insurance Claim Pack |
| Approval-gated writes, never move originals, 0/0 checker | Essentially all |
| Synthetic test library + scorer | Homeproof (real-photo dry run), ClaimReady HI (answer key planned), Claim-Ready (synthetic set) |

**Genuinely ours, or rare (lean on these):**
- **"Last photographed" date per item.** This is evidence the item was *still in the home* recently, not just that it was once bought. Rivals talk about "before the incident" photos, but none makes recency a first-class column or nudge.
- **Cameras of every status, including offline or unplugged** ("a burglar unplugged it"), plus DST-aware incident windows. This is a small but concrete piece of domain thinking.
- **The manifest's own SHA-256 to keep outside the NAS.** That gives an anchor that survives tampering on the box.
- **UK-native framing:** British English letter, £ policy limits, "single-article limit", "contents excess". Every rival is US-generic or from another country (FR, KR, TW, LatAm). UK home contents policies have specific mechanics: single-article limits, specified high-risk items, the **underinsurance "average" clause**, and "new for old". No rival uses them.
- **A Home Inventory album in UGOS Photos.** This uses Albums natively (ClaimReady deliberately skipped this). It is a visible artefact in UGREEN's own UI, which is good for "AI NAS Fit".
- **A 9-test synthetic library with an auto-scorer and decoys** (care plan, duplicate order, crumpled receipt). Strong for "Validation", but only if we show results.

### vs. commercial tools
These include Encircle, Sortly, Itemtopia, Nest Egg, HomeZada, Dib, Bevel, WHIG, Manifest, Myne, CasaKeep, MovingBox and My Property Vault. Sources: https://whig.app/blog/best-home-inventory-apps-for-insurance ; https://manifestme.me/blog/best-home-inventory-apps ; https://hometric.app/blog/best-home-inventory-apps-2026 ; https://onehaus.app/blog/best-home-inventory-apps-2026 ; https://www.itemtopia.com/ ; https://mypropertyvault.com/

- **They all need a new capture effort.** You walk the rooms, scan barcodes, or forward receipts by email. Most then **upload to a cloud** and **estimate** values (Myne, MovingBox, WHIG and Bevel estimate replacement cost; Manifest checks marketplace prices).
- **Our real difference vs apps:** *zero new capture*. The inventory is built **retroactively** from years of phone backups and receipts already on the NAS. Values come from **the user's own receipts, not estimates**. The **camera timeline** for the incident is something no inventory app has. And everything is private.
- **Caveat:** every hackathon rival can say exactly the same. So this sentence earns us the viability gate and some User Value, not the Innovation points.
- **Features commercial apps have that rivals copy:** warranty/return-window reminders (Itemtopia, Manifest, Home Inventory Keeper), recall monitoring (Manifest), PDF/CSV export, and a shared or executor access copy.

**Bottom line:** we are a solid, probably above-median member of a 12-strong cluster. Judges are unlikely to send more than 1–3 claim/inventory Skills to a 30-slot final. ClaimReady, Homeproof, Home Inventory Keeper and Claim Evidence Pack currently present at least as strongly as we do. **We need a sharper, more specific identity, and a human voice, before 15 Nov.**

---

## 4. Recommendations

### 4a. Five sharp differentiators / positioning lines (pick 3 to headline)

1. **"Are you underinsured? Your NAS knows."**
   An **underinsurance check**: total receipted value per room or category vs the contents sum insured and single-article limits quoted from the user's own policy.
   - Flag when documented value approaches or exceeds cover. Under the UK "average" clause, an underinsured claim can be cut proportionally.
   - Turns the Skill from "after the disaster" into "fix it before renewal", which no rival does.
   - Feasible with existing actions: ug-document `qa` on the policy plus totals from the extracted receipts. Quote only, never advise.
   - Wording: "documented value £X vs contents cover £Y (clause n)".
2. **"Proof it was still there."**
   Make recency the hero. Insurers ask three questions: *did you own it, what did it cost, was it still in your home?* Rivals answer the first two. We answer the third with **last-photographed date** per item plus a **"stale proof" list**: items not photographed in more than 12 months, so the user re-snaps them.
   Positioning line: *"Receipts prove you bought it. Your camera roll proves it was still at home."*
3. **"A claim pack that survives losing the NAS."**
   The obvious judge objection is "the NAS burns with the house". Answer it by design:
   - a **small portable pack** (inventory + manifest + letter, a few MB)
   - copied after approval to a second location the user chooses (USB drive or another share)
   - plus the manifest's own SHA-256 to keep off-box
   Homeproof only "reminds"; we would *do* it, as an approval-gated copy.
   *Check the catalog that cpmv can target an external/USB volume path before claiming this; otherwise say "a folder you then back up".*
4. **"Built for UK home insurance."**
   Own one market rather than generic "insurers":
   - British claim letter
   - single-article limit and specified-items checks
   - contents excess quoted
   - DST-aware GMT/BST incident windows
   - the user's own receipts in £
   Specific beats generic in a field of look-alikes, and it matches Olly's real context.
   *Keep the Skill generic underneath (currency stays "as printed"), so non-UK judges still see value.*
5. **"The NAS fills in the gaps for you, and tells you how."**
   A **Proof Score** (share of insured value fully proven, the same idea as Claim-Ready's) plus the **three cheapest actions that raise it most**, each concrete and NAS-native. Examples:
   - "save this order email as PDF into /Receipts"
   - "photograph the serial label of the bike"
   - "export camera clip 14:02 before it expires"
   This is the single most "glanceable" output a judge remembers.

### 4b. Rival features worth matching (cheap, high value)

| Feature | Seen in | Effort | Why |
|---|---|---|---|
| **Re-verify inventory-time hashes at claim time** (hash at inventory, re-check when building the pack) | Claim-Ready | Low: add sha256sum to inventory Step 8 and compare in incident mode | Turns the "integrity record" into a real chain over time |
| **Missing-evidence alternatives** (bank/card statement line, retailer order history, valuation certificate, manufacturer registration email) | ClaimReady | Low: references text + to-do wording | User Value; reads as domain expertise |
| **Notification deadline with date computed** + contents excess quoted from the policy | ClaimReady, ClaimReady HI | Low: extend the existing policy `qa` | Our policy check is thinner than 3 rivals' |
| **Reconcile against the insurer's / loss adjuster's item list** (ug-document `reconcile`) | Claim Evidence Pack | Medium | A capability we already cite; shows "Documents: reconcile" use |
| **Voice-memo incident note → transcript** (knowledge transcription) into the timeline | ClaimReady | Low-medium | Uses an area we don't (Knowledge transcribe); natural after a burglary |
| **CSV export** of the inventory | Homeproof | Low | Insurers and spreadsheets want it |
| **People-photos excluded by default** in the claim pack | ClaimReady, Claim-Ready | Low | Privacy point judges like |
| **Data-flow honesty line** (if Uliya uses a cloud model, content goes to that provider; recommend on-device model) | Home Inventory Keeper | Trivial | FAQ asks to identify external data flows |
| **README.md** (starter kit "Recommended") in plain, human language | Starter kit | Trivial | Free compliance point + "own words" |
| **Show the scorer results** (9 tests, pass/fail, the bugs it caught) on Devpost and in the PDF Q8/Q9 | Homeproof ("12 holes found") | Low | Converts our test library into visible Validation credit |

Don't chase breadth (deposit disputes, parcels, maintenance, manuals): Home Inventory Keeper and Claim Evidence Pack already own breadth, and Round 2 judges check whether Round 1 promises were delivered.

### 4c. Presentation fixes (highest return per hour)
- **Rewrite the Devpost "About" and the PDF answers in Olly's own words.**
  - Open with a real, specific moment.
  - Cut stock phrases ("Your NAS already holds…", "nothing leaves the NAS", "tamper-evident", "worst possible moment"). Several rivals use them verbatim.
  - Keep the AI-use disclosure accurate and complete (required).
- **Retitle or subtitle** so the name signals the differentiator. Suggestions only; the FAQ says naming should be the entrant's own call:
  - *"Home Inventory Claim Pack: proof it was still there"*
  - a UK cue such as "for UK home contents cover"
- **One hero image** showing the Proof Score / underinsurance line and the "last photographed" column, rather than generic architecture art. Claim Evidence Pack and claim-ready have more and richer gallery media than our 3–6 images.
- In PDF Q5 (difference), name the rivals' category honestly ("other inventory apps estimate values and upload to the cloud") and state **our three specific differences** (from 4a) in one line each.

---

## 5. Gaps and caveats
- The **official gallery is unpublished**, so the competitor list comes from Devpost search. Real entry counts are higher, and other claim/inventory entries may exist unseen. Tracks of rival entries are not public.
- I could not read rival PDFs or ZIPs (not public), only their Devpost pages.
- The UGREEN Community (community.ugreen.com) and Skill Hub are JS-rendered. I read only the launch post and its latest ~12 comments (of 472). No Office Hours/AMA notes or judge guidance were found there yet.
- No judge identities, webinar recordings or scoring weights beyond "equally weighted" are published.
- Feasibility of 4a-3 (copy to external/USB volume) and of the voice-memo transcription inside our Skill flow must be checked against `/workspace/work/ugreen/uliya-skill-kit/data/capability-catalog.json` before claiming them.
