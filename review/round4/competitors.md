# Competitor intelligence, round 4: UGREEN Hackathon 2026 on AI NAS
Our entry: **Home Inventory Claim Pack** (track: Automate Your Workflow), https://devpost.com/software/home-inventory-claim-pack
Rescanned 3 Nov 2026, 22:05–22:45 GMT. The previous scan (30 Oct) is at `/workspace/work/ugreen/review/round3/competitors.md`.

**Data**
- `/workspace/work/ugreen/review/round4/competitors.csv`: all 344 public UGREEN project pages found. Columns: category, new-since-30-Oct flag, Devpost id, tagline, word count, gallery count, video, links, built-with, members.
- `/workspace/work/ugreen/review/round4/core_new.txt`: full page text of the 19 new claim and incident rivals.
- `/workspace/work/ugreen/review/round4/raw/`: the page HTML (`pages/`), the parsed `pages.json`, gallery images (`img/`) and contact sheets (`sheet_*.jpg`).

---

## 0. Headline

1. **The field has grown about 7× in five days.** On 30 Oct I found ~50 public UGREEN projects; now there are **344**. Registered participants rose from 829 to **1,198**. About 133 of the projects were created after 30 Oct, and submissions stay open until **15 Nov 23:45 PST (16 Nov 07:45 GMT)**, so expect more.
2. **Our niche is now 28 entries, ours included** (11 on 30 Oct). 17 are newly visible: 11 created after 30 Oct, and 6 created earlier that hadn't surfaced. Next to it sit **32 warranty Skills**, 87 receipt/finance Skills and 34 incident/evidence Skills. Household paperwork is by far the most crowded theme in the hackathon.
3. **The new entrants are mostly thin.** The median niche page has 446 words and 0–1 images. Nearly all of them repeat the same core: receipts matched to photos, a strong/partial/missing rating, SHA-256, approval-gated copies, a 0/0 checker result, and "nothing leaves the NAS". Only 3 niche pages besides ours pass 1,000 words, and **only one niche entry has a video** (claim-ready by Ber254).
4. **We still own several features nobody else has.** Across all 344 pages I found **no other entry** that mentions underinsurance or the average clause, single-item limits, unspecified valuables, "last photographed" recency, a police serial list, emergency costs on the flood path, an announced approval count, or paste-ready claim-form blocks. That is our moat. But it sits halfway down a 1,341-word page (the longest in the niche) and in a gallery with no cover image.
5. **The next places to stand out** are angles that no rival covers, ours included (§6), plus presentation: a cover image, a captioned story gallery, a short video and a human opening.

---

## 1. Method and coverage

- The official gallery is **still unpublished** (https://ugreenhackathon.devpost.com/project-gallery: "haven't published this gallery yet").
- I paged Devpost's search JSON for `query=ugreen` until it ran out (page 58, ~345 hits, 6 per page). I then ran further queries: NAS, inventory, insurance, claim, warranty, receipt, uliya, UGOS, and ~150 generic terms.
- I fetched every candidate page and kept those whose page links to ugreenhackathon.devpost.com.
- The niche queries added only one extra UGREEN project beyond the `ugreen` sweep, so coverage of *public* pages is close to complete. Drafts and unpublished pages remain invisible.
- **About "new since 30 Oct":** I compared against the round 3 CSV. Devpost software ids rise over time; the highest id in the 30 Oct set was 1517916. So an id above that means the project was created after the last scan, and a lower id means it existed but hadn't surfaced (published or edited later).
- **All 11 rivals from 30 Oct are unchanged.** Word counts are within ±60 of the last scan and their update stamps are dated 22–29 Oct.

---

## 2. Direct rivals (home inventory / insurance claim): 27 plus ours

**New since 30 Oct (17).** Ordered by threat level.

| Project | URL | What it claims | Presentation | Threat |
|---|---|---|---|---|
| **Claim Evidence Pack for UGREEN AI NAS** | https://devpost.com/software/claim-evidence-pack-for-ugreen-ai-nas | Flood-first claim pack. The policy is read for insured sum, excess, perils, exclusions, **claim deadline and the insurer's own list of required documents**, each with clause, file and page. Receipts give a defensible total, damage photos are described, and totals are reconciled against sum insured and excess. "Missing evidence vs what the insurer asked for" is the headline deliverable. Plans a different-address policy mismatch test. | 1,277 words, strong first-person narrative (burst pipe), 1 cover image | **High** (best new writing) |
| **Home Incident Claim Pack** | https://devpost.com/software/home-incident-claim-pack | One sentence ("someone took my parcel…") becomes camera events → ownership photos → receipts → review → `Incident-<date>-<type>/` folder plus incident-summary.md. Plans a renter mode. | **The best gallery in the niche.** 8 captioned, consistent "receipt-paper" story frames (Cover, One sentence, Footage, Proof of ownership, Proof of value, Your call, The pack, How it works). Capability table on the page. 492 words | **High on presentation**; medium on depth (theft only) |
| **Household Emergency Dossier** | https://devpost.com/software/household-emergency-dossier | Flood and fire readiness. Indexes ID, insurance and medical documents. Builds a contents inventory from photos (seen+receipt / seen only / receipt only). Coverage-gap report: no flood cover, expired passport, **"receipts that add up to more than the contents limit"**. Claim mode quotes terms, computes the deadline and lists items in affected rooms. Masks numbers to the last 4 characters. | 687 words. Author works on **flood forecasting**, a credible human angle. No images | **Medium-high.** The only rival that touches our underinsurance idea, as a single line |
| **Proof Pack** | https://devpost.com/software/proof-pack-k973yt | Warranty and theft. Readiness check, then a numbered evidence folder with SHA-256 per file and a claim letter draft. Its hook is **"refine once"**: a model or serial read from the user's photo becomes the next search term, and that is how it found a receipt PDF named only by a number. Mocked-expert dry run over 5 scenarios. | 567 words. Polished photographic cover plus a flow diagram. Clean disclosure (Claude, Nano Banana) | Medium-high |
| **Claim Kit** (yannabadie) | https://devpost.com/software/claim-kit-er04h3 | Pre-loss room-by-room inventory. A strict **photo-to-purchase link rule**: needs a shared unique identifier or the owner's confirmation, so the "two similar TVs" case stays uncertain. Optional **copy to a USB drive away from home**. Hand-coded reference model passes 19 invented cases. | 431 words, very honest tone, no images | Medium |
| **ClaimReady** (waris Akash) | https://devpost.com/software/claimready-r4zp8w | Theft pack with Claim-ready / Needs attention / No evidence ratings and SHA-256 of every cited file. **The saved pack is fingerprinted so the user keeps that value off the NAS.** Labels each line as Observation / Inference / Recommendation. Plans a Merkle manifest. | **6 dark slide-deck images**: "0/0 errors", "6/6 simulated runs", "6 CLIs", "1 state-changing action", Always/Never boxes, a sample pack table, plus a mocked web demo. Cybersecurity-student story | Medium (strong visuals) |
| **Incident Evidence Binder** | https://devpost.com/software/incident-evidence-binder | One-incident binder (leak, car, break-in attempt, deposit). Reads the policy *or lease* for the proof it asks for and builds a requirement checklist. **Verify mode** recomputes hashes later (unchanged / changed / missing / added). | 612 words, 3 images, **public GitHub**. Discloses that the concept itself was AI-proposed | Medium |
| **Home Contents Inventory** (Nathan Melia) | https://devpost.com/software/home-contents-inventory | Photo + receipt matching into an inventory with an unmatched list, plus an evidence album and receipt tags. | **UK entrant**, track "Understand Your Life". The page is the 10 proposal answers pasted in. No images | Low-medium. **The only other UK-flagged niche entry**, but with no UK policy mechanics |
| **ProofNest** | https://devpost.com/software/proofnest | "Asset passports": seller, model, serial, price, warranty, policy number and renewal per asset; 90-day due list; conflicts. Claim pack on confirmation. | 641 words, no images, empty duplicate headings | Low-medium |
| **ProofPack** (Vladař) | https://devpost.com/software/proofpack-rqywsi | Warranty + insurance. Coverage verdict with days left, reporting deadlines, **evidence grading (invoice > receipt photo > user statement)**, conflicts side by side. | 353 words, 1 image | Low-medium |
| **Proof of Loss** | https://devpost.com/software/proof-of-loss | Theft: camera events, pre-loss photos, receipts, a Strong/Partial/Missing packet and "where to look" hints. Plans a "before" mode. | 447 words, casual voice (crypto-node operator) | Low-medium |
| **Incident Evidence Pack** | https://devpost.com/software/incident-evidence-pack | Timeline, **quoted policy requirements mapped to evidence**, conflicts / needs-confirmation / gaps, hash-verified copies. **Includes voice notes.** | 268 words, no images | Low |
| **Home Insurance Inventory** | https://devpost.com/software/home-insurance-inventory | Valuables inventory with serials by OCR. **Update mode marks items new / unchanged / missing.** | 350 words, no images | Low |
| **Home Inventory Evidence Pack** | https://devpost.com/software/home-inventory-evidence-pack | Named items plus incident date produce an album, tags and an inventory note; "33 edge cases"; each write counts as done only when its proof returns. | 324 words, no images (created 3 Nov) | Low |
| **Claim-Ready Evidence** | https://devpost.com/software/claim-ready-evidence | Generic incident report; separates facts / statements / conflicts / gaps. | 338 words, no images | Low |
| **Home Claim Evidence Pack** | https://devpost.com/software/home-claim-evidence-pack | Receipt-first item table, then photos, then a claim folder. | 240 words | Low |
| **Claim-Ready Home Inventory** (Nick Na) | https://devpost.com/software/claim-ready-home-inventory | Build / refresh / warranty lookup. | 241 words, 1 image | Low |

**From 30 Oct, unchanged (10).** Full detail is in round 3 §1a.
- **ClaimReady** (https://devpost.com/software/claimready-tfrdxo). Still the strongest on depth: policy check with notification deadline, missing-evidence *alternatives*, append-only manifest, voice memos.
- **Home Inventory Keeper** (https://devpost.com/software/home-inventory-keeper). Broadest scope: 10 modes, move-out, estate.
- **Homeproof** (https://devpost.com/software/homeproof-2n1rgy). Dry run on 12 real photos, CSV, off-site reminder.
- **Claim Evidence Pack** (https://devpost.com/software/hi-05awpv). 5 claim types, reconciles against the other side's document.
- **Claim-Ready** (https://devpost.com/software/claim-ready-kc431p). Claim-Ready score, inventory-time hashes re-verified.
- **claim-ready** (https://devpost.com/software/claim-ready-t5keyv). Licensed insurance advisor, **video + GitHub + live Vercel demo**.
- ClaimReady Home Inventory, Incident Claim Pack, Claim Proof Pack, Insurance Claim Pack, and Homemaker (partial overlap).

**Name crowding:**
- 4 entries are called ClaimReady or Claim-Ready, plus Claim-Ready Evidence and Claim-Ready Home Inventory.
- 3 are called "Claim Evidence Pack".
- 2 are "Proof Pack" or "ProofPack".
- 2 are "Claim Kit".

Our name is generic too ("Home Inventory Claim Pack" sits next to "Home Incident Claim Pack" and "Home Claim Evidence Pack"). Judges reading 28 look-alikes will struggle to keep them apart.

**Adjacent clusters (CSV `category`):**
- **Warranty, 32**, e.g. Warranty Claim Packet (video), fixproof (video), Warranty Rescue, Still Covered, Fix-It Shelf. These compete with us only if judges treat "proof of purchase" as one bucket.
- **Receipts/finance, 87**. Includes a UK one, **Receipt VAT Filer**.
- **Household paperwork, 34**: Ready Kit, Family Readiness Vault/Binder, Haven, Life Admin Radar.
- **Incident/evidence, 34**: Incident Review, Gaze, NAS Incident Triage, Alibi Docket.

---

## 3. Feature matrix: who claims what

This counts the 27 direct rivals' public pages. Keyword hits were checked by reading the matching lines.

| Feature | Rivals with it | Ours |
|---|---|---|
| Receipt↔photo matching with a proof rating | ~all 27 | ✓ |
| SHA-256 copies/manifest | ~15 | ✓ |
| Hashes taken at inventory time, re-verified later | 2 (Claim-Ready kc431p, Incident Evidence Binder verify mode) | ✓ (with an edited-receipt test) |
| Proof/readiness score | 1 (Claim-Ready kc431p) | ✓ Proof Score + 3 cheapest fixes |
| Policy deadline computed | 8 | not stated on our page |
| Excess/deductible quoted | 5 | not stated on our page |
| Insurer's required-documents checklist from the policy | 4 (Claim Evidence Pack for UGREEN, Incident Evidence Binder, Incident Evidence Pack, ClaimReady) | ✗ |
| Single-item limit / unspecified valuables | 0 (ClaimReady says "item limits" generically) | ✓ **unique** |
| Receipted total vs sum insured / average clause | 0 (Household Emergency Dossier has one line: "receipts more than contents limit") | ✓ **unique in depth** |
| "Last photographed" / re-photograph list | 0 | ✓ **unique** |
| Police serial list + crime reference | 0 | ✓ **unique** |
| Flood path with emergency costs (drying, hotel) | 0 | ✓ **unique** |
| Approval count announced up front / slim pack | 0 | ✓ **unique** |
| Paste-ready blocks for an online claim form | 0 | ✓ **unique** |
| Burglary drill ("you could prove £X for n of m items") | 0 | ✓ **unique** |
| Off-NAS anchor (email fingerprint / USB copy) | 3 (Homeproof reminder, Claim Kit USB, ClaimReady r4zp8w fingerprint) | ✓ |
| Voice memo → transcript (Knowledge) | 2 (ClaimReady, Incident Evidence Pack) | ✗ |
| Missing-evidence alternatives (card statement, retailer history…) | 1 (ClaimReady) | partial (statement line) |
| Reconcile against the insurer's / other side's list | 2–3 (hi-05awpv, Incident Evidence Binder) | ✗ |
| Photo-read serial reused as a new search term ("refine once") | 1 (Proof Pack) | unknown, not on page |
| Update/diff run (new / unchanged / missing items) | 2 (Home Insurance Inventory, Homeproof) | partial (re-verify) |
| CSV export | 1 (Homeproof) | ✗ |
| Renter / landlord / deposit mode | 9 | ✗ (fine; avoid breadth) |
| Photos with people excluded | 8 | ✓ |
| UK framing | 1 other (Home Contents Inventory, author flag only) | ✓ (£, clauses) |
| Video in gallery | 1 (claim-ready t5keyv) | ✗ |
| Public repo / "Try it out" link | 2 (claim-ready t5keyv, Incident Evidence Binder) | ✗ |
| Cover image with the name | ~8 | ✗ (our first image is a dense table) |
| Captioned gallery | 3 (Home Incident Claim Pack, hi-05awpv, Homeproof) | ✗ (no captions) |

---

## 4. (1) What ours already does better

1. **The only UK policy-mechanics check before a loss.** Single-item limit, unspecified valuables, valuables limit, and receipted total vs sum insured with the average clause quoted. No other page in 344 mentions underinsurance, the average clause or single-item limits.
2. **Answers the insurer's third question.** Every rival covers "did you own it" and "what did it cost". Only we cover "was it still there", through per-item last-photographed dates and a re-photograph list.
3. **Most specific evidence of testing.** Real figures (£12,584.92, 83% → 92%, 12 approvals for 7 files, the £599.99→£699.99 tamper case, a no-inventory edge case). Proof Pack (5 scenarios) and Claim Kit (19 cases) are the only others with numbers, and theirs are less concrete.
4. **The broadest real-world claim handling.** A theft path with crime reference and a police serial list. A flood path with damage photos and emergency costs. A no-inventory emergency mode. Rivals usually do one of these.
5. **UX for a stressed user.** Announced approval count, slim pack, one question at a time, symbol + word statuses, paste-ready claim-form blocks. Nobody else addresses approval fatigue, which judges testing on a real NAS will feel.
6. **Honest about the platform.** It states the cloud-model data flow, has a fallback for undocumented snapshot behaviour, and admits the NAS-burns-down limit with a user-held fingerprint. Only Home Inventory Keeper and Claim Kit are as candid.

---

## 5. (2) Features and presentation rivals have that we lack

**Features (cheap, high value)**

| Gap | Who has it | Effort | Note |
|---|---|---|---|
| Insurer's **required-documents list** read from the policy, with a checklist of what the pack holds vs lacks | Claim Evidence Pack for UGREEN, Incident Evidence Binder, Incident Evidence Pack, ClaimReady | Low (one more `qa` question) | Becoming table stakes for the policy check |
| **Notification deadline as a date** plus **excess** quoted | 8 / 5 rivals | Low | Our page says nothing about either |
| **Missing-evidence alternatives** (card statement, retailer order history, registration email, valuation) | ClaimReady | Low (references text) | Fits our "three cheapest fixes" |
| **"Refine once"**: a serial/model read from a photo becomes the receipt search term | Proof Pack | Low-medium | A strong demo moment; check whether our Skill already does this, and if so, say it |
| **Voice note → statement** (Knowledge `audio-transcription`) | ClaimReady, Incident Evidence Pack | Low-medium | Also lights up the one UGOS area we don't use |
| **Evidence grading order** (invoice > receipt photo > statement) | ProofPack | Trivial | Wording only |
| **Update run**: new / unchanged / missing since last inventory | Home Insurance Inventory, Homeproof | Medium | Partly covered by re-verify |
| **CSV** of the inventory | Homeproof | Low | Insurers' portals and spreadsheets |

**Presentation**
- **A cover image.** Our gallery opens on a dense table with no name and no hook. Strong rivals open on a named cover: Proof Pack (photo), ClaimReady r4zp8w (deck), Claim Evidence Pack (title card), Home Incident Claim Pack (receipt).
- **A captioned story gallery.** Home Incident Claim Pack's 8 frames tell the flow in 8 seconds. Ours has 3 uncaptioned images. Devpost shows captions under each image.
- **A stat card**, like ClaimReady's "0/0 · 6/6 · 6 CLIs · 1 write". Our numbers are better (83%, 12 items, £12,584.92, 30 files fingerprinted, 0/0/0) but buried in prose.
- **A video.** 1 of 28 niche entries and 16 of 344 overall have one. A 60–90 s walkthrough of the mock-ups would put us in a small minority. A script already exists at `/workspace/work/ugreen/review/video-script-v2.md`.
- **A public repo / "Try it out" link.** Only 2 niche entries have one. It signals transparency. `/workspace/work/ugreen/home-inventory-claim-pack-repo.zip` exists locally.
- **A human hook.** The memorable pages open on a person: a flood forecaster, a licensed insurance advisor, a mother's tax shoebox (Paper Pack), a burst pipe in the first person. Our opening is generic ("The morning after a break-in…"). The organisers' FAQ explicitly asks for entrants' own words.
- **Length.** At 1,341 words ours is the longest niche page. A "What only this Skill does" box near the top, with the 6 unique bullets from §4, would stop the moat getting lost.

---

## 6. (3) Unclaimed angles: no rival has them, and nor do we yet

I checked each against all 344 page texts. Feasibility was checked against `/workspace/work/ugreen/uliya-skill-kit/data/capability-catalog.json`.

| Angle | Why it's strong | Feasible with catalog? |
|---|---|---|
| **A. Renewal check: compare this year's policy with last year's.** "Your renewal cut the single-item limit from £2,000 to £1,500 (cl. 4.2); 2 items are now over it." | Gives a reason to run the Skill every year, not only after a disaster. Directly echoes UGREEN's own published Skill Hub wish list ("NAS Document Diff Comparison Skill"). Zero rivals: 2 non-niche Skills do generic document drift (DocDrift, Commitment Ledger), none for insurance. | Yes: `ug-document reconcile` takes several `--file`s, plus `qa`. Quote only, no advice. |
| **B. Claim diary after submission.** Save the insurer's follow-up letters, reconcile each request against the evidence index ("E04 already sent; serial photo still missing"), and keep a dated log of references and calls. Optionally quote the UK complaint timeline (8 weeks before the Financial Ombudsman) as fact, never advice. | Every rival stops at "pack built". The real pain in a UK claim is the back-and-forth with the loss adjuster. Zero rivals mention a claim diary or adjuster follow-up (one "adjuster" mention, in claim-ready's story). | Yes: `ug-document reconcile` / `qa` on the insurer's letter vs the index; `ug-knowledge save-text` for the log. No scheduler, so it runs when the user asks. |
| **C. Limits by location: outbuildings and away-from-home.** "Bike stolen from the shed: your policy caps outbuildings at £X (cl.)". "Laptop stolen at work: covered only with personal possessions cover (cl.)". | Very common UK claim traps (sheds, garages, bikes, items away from home). Extends our unique policy check with concrete, recognisable cases. Zero rivals. | Yes: more `qa` questions on the policy. Location comes from the user's answer. |
| **D. "Specified items" request draft.** Turn the pre-loss finding into an action: a ready list (item, value, receipt ref, photo ref) to send to the insurer asking for unspecified high-value items to be added. | Moves from "we found a problem" to "here's the fix", which is memorable in a demo. Zero rivals. | Yes: `ug-document writing --task draft`, saved after approval. Never sent by the Skill. |
| **E. Home videos as ownership evidence.** Phone videos (Christmas morning, a house tour) found by date and room, listed beside photos. | No niche rival uses video files, and it uses UGOS Photos' video indexing. A judge with a real library will have more videos than item shots. | Partly. `ug-photo` search/timeline accepts `file-type=video`, but whether `vision-vlm` reads a video frame is **not documented**: list them as "video from <date>, check it" rather than claim recognition. |
| **F. Contents total vs sum insured, per room** (already partly ours) | Visual "underinsurance gauge" for the hero image | Yes (presentation of an existing feature) |

Not unclaimed:
- Voice memos (2 rivals).
- Deposit/renter mode (9 rivals; and breadth hurts in Round 2).
- PDF output: no capability writes a PDF (`ug-document writing` returns a draft). Don't promise one.

---

## 7. Top 5 differentiation opportunities (ranked)

1. **Make the UK policy-limits check the hero, and extend it with location limits and a "specified items" request draft (angles C + D).**
   - It is already unique; 0 of 343 rivals touch it.
   - Put it in the tagline, the first gallery image (an "underinsured by £X / 2 items over the single-item limit" gauge) and PDF Q5.
   - Adding outbuilding / away-from-home limits and a drafted list to send the insurer turns detection into action.
   - Cost: a few `qa` questions plus one `writing` draft.
2. **Add a renewal comparison: last year's policy vs this year's (angle A).**
   - Nobody has it. It maps onto UGREEN's own wish list (document diff) and gives a reason to run the Skill yearly, which strengthens User Value and Innovation.
   - Built from `ug-document reconcile` across two policy files. Quote only.
3. **Add a claim diary after submission (angle B).**
   - Reconcile each insurer or loss-adjuster request letter against the E01…En evidence index, then save a dated log.
   - Every rival ends at "pack built"; this covers the part of a claim people actually struggle with.
   - Keep it modest so Round 2 can deliver it.
4. **Overhaul the presentation; this is the cheapest way to separate us from 27 look-alikes.**
   - Add a named cover image and captions on every gallery image.
   - Add a stat card: 12 items · £12,584.92 · 83% Proof Score · 30 files fingerprinted · 0/0/0.
   - Add a 60–90 s video (1 of 28 niche entries has one) and a public repo link.
   - Trim the page and put a "What only this Skill does" box at the top.
   - Open in Olly's own words with a real reason.
   - Consider a more distinctive name or subtitle. Several rivals share near-identical names, and the FAQ asks for names in the entrant's own words.
5. **Close the table-stakes policy gaps.**
   - The notification-deadline date, the excess, and the **insurer's required-documents checklist** (4–8 rivals each have these).
   - Missing-evidence alternatives.
   - "Refine once" serial search, or say so if we already do it.
   - Optionally a voice-note statement via Knowledge `audio-transcription`.
   - These remove the "but rival X also checks…" objection without diluting the identity.

**Guardrail:** Round 2 judges check "whether the ideas in the Round 1 Submission were delivered". Add only what the ZIP actually does by 15 Nov, and mark anything else as future work.

---

## 8. Gaps and caveats

- These are **public Devpost pages only.** Rival PDFs and ZIPs aren't visible, and drafts and unpublished entries aren't searchable. The niche count (28) is a lower bound, and ~12 days of submissions remain.
- Tracks are mostly not shown on rival pages. Seen so far: Home Contents Inventory = Understand Your Life; ClaimReady (r4zp8w) = Open Innovation.
- Feature presence comes from keyword search plus reading the matched lines. A rival may have a feature in its ZIP that its page doesn't mention.
- "Unique" means no mention on any of the 344 public pages as of 3 Nov 22:40 GMT.
- I didn't recheck the community forum or official updates in depth. The only update is still the 29 Oct community giveaway post. The participant count (1,198) is from the hackathon overview page.
- Discrepancy: other files (`innovation.md`, `judges.md`, `users-uiux.md`) appeared in `round4/` during this run from parallel work. I didn't read or change them.
