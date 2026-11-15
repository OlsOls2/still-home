# Round 3 UI/UX review: Home Inventory Claim Pack

Reviewers: Designer 1 (conversation and agent UX), Designer 2 (visual and information design).
Date: 30 Oct 2026. Nothing in the entry was edited. Renders I looked at: both PDF pages (re-rendered at 100 dpi from `/workspace/work/ugreen/home-inventory-claim-pack-proposal.pdf`, which is byte-identical to `out/`), the four images at full size, the thumbnail at Devpost card size (333×222, pulled from the live page), and the live gallery. The live gallery and thumbnail match `img/*.png` exactly.

---

## 0. Priority list (do these in this order)

| # | Severity | Area | Fix | Effort |
|---|---|---|---|---|
| P1 | High | PDF / gallery / About | **The numbers don't agree.** PDF Q4 says "23 items, 18 matched (£6,240), 2 above limit, 3 need proof: camera lens, bike, ring". Gallery 1 shows 6 items, 3 matched, £8,548, 3 above limit, to-do: lens and bike. validation.md says 12 items, 10 with receipts, and lens + bike have no proof. Pick one synthetic scenario (the validation library) and use it everywhere. Judges who read closely will spot the mismatch, and it costs trust in a submission whose pitch is "never invents values". | 15 min |
| P2 | High | Skill (conversation) | **The Skill has no user-facing voice.** SKILL.md is all orchestration. It has no templates for the start, progress, confirmation, summary or error messages, so the parent model will improvise. It may show the 11-column table in chat or leak jargon (`waiting_approval`, `cpmv`, `fileId`, "SHA-256") to someone who has just been burgled. Add `references/conversation.md` (templates in §1.3) plus one pointer line in SKILL.md. | 1 h |
| P3 | High | PDF | **Page 2 is about 75% blank, and there is no picture of the flow.** A judge skimming for 30 seconds sees ten equal-weight Q&A blocks. Use the space for one flow diagram (§2.1.3) and a small labelled mock-up of the claim-pack cover sheet. Keep figure text to 35 words or fewer, and trim the answers to about 470 words so a strict reader who counts figure text still lands under 500. | 2 h |
| P4 | High | Skill (conversation) | **Approval fatigue in Incident mode.** "About two prompts per file" means about 35 platform prompts for 8 items with photo and receipt each, landing on a stressed user. State the exact count up front, group the work into one consent moment, and ask the tech owner to check whether cpmv accepts several sources per call (it might cut the prompts sharply; I have not verified this). | 30 min wording; tech check separate |
| P5 | Med-High | Gallery | **Mock-ups aren't labelled as mock-ups.** Gallery 1 says "Sample output on synthetic data. Every value comes from a real photo or receipt." That contradicts itself, and it reads like real run output. Add a fixed badge to every image: "Illustrative mock-up · synthetic data · not a NAS screenshot". | 15 min |
| P6 | Med | Claim pack output | **What the insurer sees is three raw Markdown files and two folders.** It has no cover sheet, no exhibit numbering and no link from each item to its proof. Respec it as numbered files, add an evidence index with exhibit IDs, and lay items out so they paste straight into an online claim form (§2.3). | 1 h (references only) |
| P7 | Med | Thumbnail / Devpost | The headline "Burgled at 1am. Claim pack ready by breakfast." over-promises: it needs an inventory built in advance and about 35 approvals. It is also flippant about a traumatic event. The box sub-labels can't be read at card size. The live tagline says "tamper-evident" while the PDF and Skill say "integrity record". Use one term everywhere ("verifiable" or "integrity-checked"). | 30 min |
| P8 | Med | Accessibility | Proof status is shown by colour alone (green, amber, red). The amber text measures 3.16:1 against white and the match green 4.31:1, both under WCAG AA (4.5:1). Pair every status with a word and a symbol (✓ Matched, ? Check, ✕ No proof) and darken the amber to #8A5A00 or darker. | 15 min |
| P9 | Low-Med | Gallery 3 | "Five agents" is a list of internals. Replace it with a 4-step "Ask → Check → Approve → Pack" story that shows the two human checkpoints, with agent names as small captions. That keeps the capability-use signal judges want and adds the trust story. | 45 min |
| P10 | Low | PDF typography | The italic green headings at 11.5 pt sit too close to the 10.5 pt body. Switch to upright bold small caps with more space above (§2.1.4). | 10 min |

Constraint check on everything proposed below: the ten answers stay at or under 500 words, everything is in English, there are no third-party trademarks (merchant names in the mock-ups are invented), and every visual carries a mock-up label. One note for the owner: the PDF's AI-tools disclosure names "Hark". That is a required disclosure, not branding, so I would keep it, but it is the only non-UGREEN product name in the PDF.

---

## 1. Designer 1: conversation UX

### 1.1 What works
- The safety stance is excellent and easy to explain: it never invents values, never identifies people, copies instead of moving, and confirms before writes. The state handling (`waiting_user`, `waiting_approval`, partial results "18 of 23 matched") is more disciplined than most entries.
- Graded proof status (matched / possible match / no proof found) is the right mental model for users. It is honest without being alarming.
- Defaults are well chosen (categories, the Claims folder, 00:00–23:59 when only a day is given) and the timezone is confirmed in one line, not asked as a question.
- Possible matches are never accepted silently. That is the right confirmation pattern.

### 1.2 Problems, by moment in the journey

**Onboarding / start**
1. Inventory mode lists five inputs (categories, receipts folder, photos folder, policy PDF, save location). Even with "ask only what's needed", nothing tells the model to ask **one** question with the defaults pre-filled. Expect a 5-question opener.
2. The policy PDF is asked up front. It is optional and the most confusing ask. Move it to **after** the draft, when the user can see why it matters ("3 items are over £1,500. Want me to check them against your policy?").
3. There is no privacy reassurance at the start, though that is the product's best feature. One clause fixes it: "Everything stays on this NAS."

**Incident mode tone**
4. Step 9 starts by asking "What happened (burglary, flood, fire, accidental damage, other)". The trigger phrase already says it ("we were burgled last night"). Rule: never ask what the user's first message already answered. Infer the type and the day, then confirm both in one line.
5. Items are "named by the user or picked from the saved Home Inventory". A stressed person under-recalls. Show the saved inventory **grouped by room or category as a numbered checklist** and let them reply "1, 4, 7". Use recognition, not recall.
6. Nothing acknowledges the event, and nothing mentions the crime/incident reference, which the letter leaves blank. One calm sentence of acknowledgement plus "if you have a police reference, send it any time and I'll add it" is factual, not insurance advice, and it saves a blank field.

**Progress during long jobs**
7. Steps 1–4 can take minutes (up to 400 receipts, OCR in 200-file batches). The Skill gives no instruction to tell the user anything between delegations. Add a rule: after each completed read step, send one line with real counts and the step number ("Step 2 of 4: found 31 receipts, reading them now"). Never show a percentage the platform does not report.

**Confirmation before writes**
8. Step 6 presents an 11-column table in chat. That is unreadable on a phone and hostile to screen readers. Lead with **exceptions only** (possible matches, serials to check, no-proof items), numbered so the user can reply tersely, then offer "show all rows". The full table belongs in the saved file.
9. Step 7 says "Approval may be requested for the tag and again per batch of files". That is vague and anxious. Say exactly what changes, what doesn't, and how many prompts to expect.
10. Step 13: about two prompts per file is the biggest UX risk in the entry (P4). Announce the exact count, explain that each prompt is a safety check, and present it as one decision with a running tally ("Copying 6 of 16…").

**Results summary**
11. The Step 8 and Step 13 finishes are lists of facts. Lead with the outcome, then the **next action**, then details. Explain the manifest hash in human terms ("a fingerprint of the evidence list; keep a copy off this NAS so anyone can check nothing changed") and never say "SHA-256" without a gloss in chat.

**Error / empty states**
12. edge-cases.md is complete as logic but written for the model, not the person. Each state needs (a) what happened in plain words, (b) what still worked, (c) one suggested next step, offered as a choice. Templates for the top five are in §1.3.6.

**Accessibility and language**
13. Show status in words plus a symbol, never colour alone. Keep ISO dates in files (good for insurers and machines), but in chat show human dates with the ISO date where it matters: "Sat 31 Oct, 01:12 GMT".
14. Plain English, roughly a reading age of 9: "read from the photo" instead of "OCR", "fingerprint" instead of "hash", "copy" instead of "cpmv". Sentences under 20 words. No exclamation marks, no "unfortunately", no "Great news!"
15. Numbered replies ("reply 1, 3 or all") help motor-impaired and voice users. Every table in chat needs a list fallback.

### 1.3 Message templates (exact wording, British English)

Placeholders in `[brackets]` take real values from the step results, following the Skill's existing convention. Text in *italics* is guidance, not output.

#### 1.3.1 Start

**Inventory mode (first run)**
> I'll build a home inventory from the photos and receipts already on this NAS. Everything stays on the NAS, and I won't change, move or rename any of your files.
>
> I'll look for electronics, jewellery and watches, bikes, instruments, cameras, and large appliances or furniture, and search your home folder for receipts.
> Shall I start with that? You can also tell me a receipts folder or extra categories.

**Inventory mode (refresh run, previous inventory found)**
> Your last inventory was saved on [date, e.g. 12 Sep 2026] with [n] items. I'll look for anything new since then and flag anything I can't see any more. Start now?

**Incident mode**
> I'm sorry this has happened. I'll pull together what your insurer will ask for: proof you owned each item, what it cost, and a timeline. Nothing will be sent anywhere. You stay in control of every step.
>
> I'll look at [incident day, e.g. last night: Fri 30 Oct, 18:00 to Sat 31 Oct, 08:00 GMT]. Is that the right window?
> *(If no inventory is saved, use error 3 in §1.3.6 instead of continuing.)*

**Item picker (Incident mode, after the window is confirmed)**
> Here's your saved inventory. Reply with the numbers of anything taken or damaged, for example "1, 4, 7". You can add things that aren't listed.
>
> **Living room:** 1 TV · 2 Games console · 3 Soundbar
> **Study:** 4 14-inch laptop · 5 Mirrorless camera · 6 50mm lens
> **Bedroom:** 7 Diver's watch · 8 Ring
> **Hall / garage:** 9 Hybrid bike
> *(Group by the room or category in the saved inventory. If there are no rooms, group by category.)*

#### 1.3.2 Progress (one line per completed read step; real counts only)

> Step 1 of 4: found [n] photos that look like valuables. Grouping photos of the same item.
> Step 2 of 4: identified [n] items, including [n] serial numbers read from labels. You'll check these at the end.
> Step 3 of 4: found [n] receipts and order screenshots. Reading dates and prices. This is the slow part for large folders.
> Step 4 of 4: matched [n] items to receipts. Putting the draft together.

Incident mode:
> Checking cameras for [window]: [n] cameras found, [n] events recorded. I won't identify anyone in the footage.
> Copying evidence: [k] of [n] files done.

Rules: no percentages or time estimates unless the platform returns them. If a step is still running after a long wait, say "Still reading receipts: [n] done so far" only when a real count is available.

#### 1.3.3 Confirmation

**Draft review (Step 6, exceptions first)**
> Your draft inventory is ready: **[n] items, [n] with a matching receipt ([total per currency])**. A few things need you before I save it:
>
> **Is this the right receipt?**
> 1. Stick vacuum: [merchant], [date], [price]. Reply "1 yes" or "1 no".
>
> **Serial numbers I read from photos (please check against the item or box):**
> 2. 14-inch laptop: [serial]
> 3. Hybrid bike: [serial]
>
> **No receipt found yet:** 50mm lens, hybrid bike. If you can find the receipt or order email, save it to the NAS and I'll pick it up next time.
>
> The other [n] rows look complete. Reply "show all" to see them, or "save" when you're happy.

**Before tagging, the album and saving (Step 7–8)**
> Ready to save. This will:
> • add the tag "insured-item" to [n] photos and [n] receipts (the files themselves aren't changed)
> • create an album called "Home Inventory"
> • save the inventory as [path/filename]
>
> Your NAS will ask you to approve each of these, about [k] prompts in total. Go ahead?

**Before building the claim pack (Step 13)**
> Here's what I'll put in the claim pack, in a new folder [Claims/Claim-YYYY-MM-DD]:
> • copies of [n] photos and [n] receipts (originals stay exactly where they are)
> • the claim letter you approved
> • the camera timeline ([n] events)
> • an evidence list with a fingerprint of every file, so your insurer can check nothing was changed
>
> For your safety the NAS asks you to approve each folder and each copy, about [k] prompts. You can stop at any point and I'll keep what's done. Start?

#### 1.3.4 Final inventory summary (end of Inventory mode)

> Your home inventory is saved: **[path/filename]**
>
> ✓ [n] items with photo and receipt ([total per currency])
> ? [n] items to check ([names])
> ✕ [n] items with no receipt yet ([names])
> [If policy given:] ! [n] items are above the £[limit] single-item limit in your policy ([clause]): [names]. Your policy may need these listed separately. Check with your insurer.
>
> The "Home Inventory" album and the "insured-item" tag will help you find these files again.
> **Next step:** save receipts for [names] to the NAS. I'll update the inventory whenever you ask.

*(The policy line quotes the clause and points to the insurer without advising. That is consistent with "quoted, not interpreted".)*

#### 1.3.5 Claim pack completion

> Your claim pack is ready: **[Claims/Claim-YYYY-MM-DD]**
>
> It covers **[n] items ([total per currency])**: [n] with photo and receipt, [n] with photo only, [n] with no proof found.
> All [n] copies match their originals. [If any failed: "[n] files didn't copy: [names]. Nothing else is affected. Want me to retry those?"]
>
> **Before you send it, fill in:** your name and address, policy number, police reference *(and anything else left blank)*.
>
> **Keep this somewhere other than the NAS** (email it to yourself or write it down):
> Evidence fingerprint: `[full manifest SHA-256]`
> It lets anyone confirm later that the evidence list hasn't changed.
>
> Camera clips are linked, not copied, and the links expire. If your insurer asks for footage, export the clips from your camera app soon.
>
> I haven't sent anything to anyone. When you're ready, start with the file `01-claim-letter`.

#### 1.3.6 Top 5 error / empty states

**E1. No item photos found (or photo index not ready and fallback empty)**
> I couldn't find photos of valuables on this NAS[, and photo search is still indexing]. Nothing has been changed.
> The quickest fix: take a photo of each valuable, plus a close-up of any serial label, and save them to a NAS folder. Then tell me the folder and I'll start again.
> Want me to search a specific folder instead?

**E2. No receipts found**
> I found [n] items but no receipts or order screenshots yet. I can still save the inventory with photos and dates, which already helps prove ownership.
> Receipts often sit in email. Save or forward them to a NAS folder and I'll match them next time.
> Save the inventory as it is, or wait while you add receipts?

**E3. No saved inventory (Incident mode)**
> I can't find a saved home inventory, but I can still help. Two options:
> 1. Tell me what was taken and I'll look for photos and receipts of those items now.
> 2. Build a full inventory first. It takes longer but covers everything.
> Which would you like? *(Reply 1 or 2.)*

**E4. No cameras / cameras offline / no events in the window**
> No camera events were recorded between [start] and [end] [cameras: "[n] cameras were offline" / "no cameras are set up"]. That's common and won't stop your claim.
> I'll note "no camera footage available" in the letter. Want me to check a wider time window instead? I'll only do that if you say so.

**E5. Approval declined, copy failed or fingerprint mismatch**
> *Declined:* No problem. Nothing was written for that step. Your confirmed list is safe, and you can pick this up later.
> *Failed / mismatch:* [n] of [n] files copied correctly. [Name] didn't copy cleanly, so I've marked it as failed in the evidence list rather than include a copy I can't vouch for. Your original is untouched. Want me to try that file again?

*(The next two would be E6–E7: an unreadable policy PDF ("I couldn't find a single-item limit in that document, so I've left policy flags off. Nothing else changes.") and more than 200 camera events ("There may be more events than I can list at once. I'll check the window in smaller parts.").)*

### 1.4 Proposed addition to the Skill (for the tech owner; not applied)
- New file `references/conversation.md`, about 400–600 words. Contents: the voice rules (§1.2 items 13–15), the templates above in compact form, and three rules: never ask what the first message answered; show exceptions before full tables; announce the approval count before every write batch.
- One line in SKILL.md under Workflow: "Word every user-facing message using [references/conversation.md](references/conversation.md)."
- Re-run the official checker afterwards. References are allowed by the standard, but confirm it stays at zero errors and zero warnings.
- Mention it in PDF Q7 or Q8 at no extra word cost, e.g. replace "references (matching, claim pack, edge cases, validation, disclosures)" with "references (matching, claim pack, conversation, edge cases, validation)".

---

## 2. Designer 2: visual and information design

### 2.1 Proposal PDF

#### 2.1.1 Critique
- **30-second test: partial pass.** The title and subtitle land. After that comes a uniform wall: ten green italic headings, ten paragraphs of the same weight, no figure, and no number that stands out. The strongest hooks (claim pack in minutes, nothing invented, every file verifiable, stays on the NAS) are buried mid-paragraph in Q3, Q5 and Q7.
- **Density and balance.** Page 1 is full to the margin. Page 2 holds four lines of Q10 and the disclosures, then about 75% white space. The space is there; it is just in the wrong place.
- **Hierarchy.** Heading 11.5 pt bold italic against body 10.5 pt is too small a jump, and italic hurts scanning. The meta line ("UGREEN Hackathon 2026 … Skill: home-inventory-claim-pack") wraps awkwardly, leaving an orphan "home-inventory-claim-pack".
- **No flow diagram.** This is a two-mode, five-agent pipeline with two human checkpoints. A diagram explains it in 3 seconds where Q3, Q4 and Q6 take 60.
- **Q6 is a list that wants to be a table** (capability → where used). Same words, much faster to scan.
- **Consistency.** Q4's numbers clash with the gallery and validation.md (P1). Q5 says "fingerprints every claim file so insurers can verify nothing was altered". That is fair, but the Devpost tagline goes further ("tamper-evident"). Use one term.
- **Word budget.** 488/500 leaves no room. Trim to about 470 so the figure text (≤35 words) can't push a strict counter over.

#### 2.1.2 Redesign spec (A4, 2 pages, same generator, ReportLab)

**Page 1**
1. **Header band** (full width, 22 mm, deep green #0B5D3B, white type)
   - Title: **Home Inventory Claim Pack** (20 pt bold)
   - Promise line (11 pt): **"After a burglary, flood or fire, your NAS already holds the proof. This Skill packs it for your insurer."**
   - Meta line (8 pt, 80% white), forced onto one line: `UGREEN Hackathon 2026 · Round 1 · Automate Your Workflow · Skill: home-inventory-claim-pack`
2. **At-a-glance strip** (3 equal tiles, 14 mm high, pale green #E8F3ED, figure text, about 15 words total):
   - **Uses what's already there**: photos · receipts · cameras
   - **Never invents a value**: every price from a receipt
   - **Every file verifiable**: SHA-256 evidence list
3. **Q1–Q5**, single column. Each heading is upright bold small caps, green, 10 pt, 8 pt space above, with the number in a green circle or as plain "01". Body 10 pt / 13.5 pt leading, #1E1E1E. Q4 is styled as two short **chat bubbles** (user right-aligned in grey, Skill left-aligned in pale green). Same words, no extra count, and the flow becomes visible.

**Page 2**
4. **Figure 1: flow diagram**, full width, about 55 mm tall (concept in §2.1.3). Caption: "Figure 1. How it works (illustrative)."
5. **Q6 as a 2-column table**: *NAS capability* | *Used for*, 5 rows (Photos, Files, Documents, Knowledge, Surveillance). Use the existing Q6 words.
6. **Q7–Q10**, single column, same styles. Q9's "Core 1 / Core 2 / Edge" become three bullets with bold leads. Same words.
7. **Figure 2 (optional, if space allows): claim-pack cover-sheet thumbnail**, 45 mm wide, floated right of Q9/Q10, with a diagonal "ILLUSTRATIVE MOCK-UP · SYNTHETIC DATA" ribbon. It shows the cover sheet from §2.3.
8. **Footer box** (0.4 pt grey rule, 8 pt): word count line, entrant, licences, data flows, AI tools disclosure, declaration. Unchanged text.

Measured fit: about 470 answer words at 10/13.5 pt fill roughly 1.25 pages of the text column. With the header band, tile strip and Figure 1 it fits two pages with roughly 15 mm to spare, without Figure 2. Render and check the overflow before adding Figure 2.

#### 2.1.3 Single-glance flow diagram concept (Figure 1)

One horizontal band, left to right. Two lanes share the same right-hand output.

```
 ┌───────────────────┐     ┌────────────────┐   ✓ YOU CHECK   ┌──────────────────┐
 │ ALREADY ON YOUR NAS│ ──▶ │ INVENTORY MODE │ ───────────────▶ │  HOME INVENTORY  │
 │ Photos · Receipts  │     │ match items to │                 │ priced · tagged  │
 │ Policy · Cameras   │     │ receipts       │                 └────────┬─────────┘
 └───────────────────┘     └────────────────┘                          │ after a loss
                                                                        ▼
                           ┌────────────────┐   ✓ YOU APPROVE  ┌──────────────────┐
                           │ INCIDENT MODE  │ ───────────────▶ │   CLAIM PACK     │
                           │ add camera     │                  │ letter · proof · │
                           │ timeline       │                  │ fingerprints     │
                           └────────────────┘                  └──────────────────┘
          🔒 Stays on the NAS  ·  nothing invented  ·  originals never moved
```

- Figure text is about 33 words. Keep it at 35 or fewer.
- Boxes: white with a 1 pt green outline. Output boxes are solid green with white text. The two checkpoints are amber pill labels ("✓ You check", "✓ You approve"), which shows the human-in-the-loop design in a single glance.
- The lock line runs along the bottom as a 7.5 pt grey caption.
- Draw it with ReportLab shapes (vector, crisp when printed) rather than a raster PNG. Use no emoji glyphs in the PDF; draw a simple padlock or use plain text, because emoji can render as tofu boxes in some PDF viewers.
- Use no agent names in the figure. They are already in Q6 and Q7.

#### 2.1.4 Colour and typography

| Role | Spec |
|---|---|
| Primary | Deep green #0B5D3B (7.95:1 on white) for the header, headings and output boxes |
| Surface | Pale green #E8F3ED for tiles and bubbles |
| Text | #1E1E1E body; #555555 meta/captions (7.5:1) |
| Status | ✓ Matched #0B5D3B · ? Check #8A5A00 (≥5.5:1, replaces the current 3.16:1 amber) · ✕ No proof #B42318. Always with word and symbol |
| Type | Helvetica (built in; no font licence question). Title 20 pt bold; headings 10 pt bold small caps, tracked +0.5; body 10/13.5; tables 9/12; footer 8/10.5 |
| Margins | 18 mm sides, 14 mm top and bottom; one column of about 174 mm |

#### 2.1.5 Copy changes (stay at or under 500; current 488)

- **Q4 (align with validation library; ~60 words, same as now):**
  "Make a list of my valuables for insurance." It replies: "12 items found; 10 matched to receipts (£[sum from the answer key]); [n] above your policy's £1,500 single-item limit; 2 need proof: camera lens, bike." The user confirms rows and approves saving. Later: "We were burgled last night." It confirms the window, lists affected items, drafts the letter and, after approval, builds the Claim folder.
  *(The owner fills the total and the over-limit count from the synthetic answer key. Do not invent them.)*
- **Q1 (value-led; 25 → 27 words):** "It turns photos, receipts and camera events already on your NAS into a priced, receipt-linked home inventory and, after a loss, a claim pack insurers can verify."
- **Trims to buy margin (about −20 words):**
  - Q7: cut "so experts need no shared context" (−6).
  - Q9: "On the synthetic library, scored automatically:" → "Auto-scored on the synthetic library:" (−2). Also "passes if no value is invented" → "pass if nothing is invented" (−1).
  - Q2: "Users save receipts to a NAS folder; the Skill does the rest." → "Users just save receipts to the NAS." (−5).
  - Q8: "an auto-scorer reporting pass/fail per test" → "a pass/fail auto-scorer" (−3).
  - Q5: "It never invents values or identifies people." Keep it. It is the best line in the document. Consider moving it to the end of Q1 if the word count allows.
- Re-count with the generator's own `wc` line after editing. Aim for 465–475.

### 2.2 Thumbnail and gallery

#### 2.2.1 Thumbnail (Devpost card, rendered at 333×222)
- **Legible at card size:** the headline, the title and the four checklist lines. **Not legible:** the box sub-labels ("item + serial", "date + price", "incident time"), about 7 px. The footer line is marginal.
- **The headline is a problem** (P7). "Claim pack ready by breakfast" implies a one-shot overnight result. In practice it needs a pre-built inventory and many approvals, and judges reward credibility. The tone is also light for a burglary.
- **The story skips the inventory step**: Photos → Claim Pack looks like a single jump.
- **Spec v2 (1500×1000, same palette):**
  - Headline (64 pt bold, two lines, left-aligned): **"Prove what you owned."** / sub (40 pt, green): **"Your claim pack, from proof already on your NAS."**
  - Visual: three input icons (photo, receipt, camera) → one folder icon with a check-shield, stacked vertically on the left so it reads like a document. No small sub-labels; icons only, each with a 1-word label at 36 pt or larger.
  - Bottom strip (32 pt): "UGREEN AI NAS Skill · stays on your NAS · nothing invented"
  - Minimum text size is 32 px at 1500 wide, which is about 7 px at 333 wide. Better: keep every word at 36 px or larger.
  - If the owner wants to keep the hook energy, a safer variant: **"Burgled? Your proof is already on your NAS."**

#### 2.2.2 Gallery sequence (3 images): the story from problem to trust

| Slot | Now | Proposed |
|---|---|---|
| 1 | Inventory draft table | **Inventory mode (mock-up).** Same table, but: badge "Illustrative mock-up · synthetic data · not a NAS screenshot" top-right; remove "Every value comes from a real photo or receipt"; add a 48 px synthetic item thumbnail per row (the photo *is* the proof); status as "✓ Matched / ? Check / ✕ No proof"; serials shown "NG4Z…Q6L4 · check"; the watch receipt gets a year like the others; the vacuum row shows a yes/no chip ("Right receipt? Yes / No"); the summary line uses the canonical numbers (P1); the amber footer goes darker (#8A5A00). |
| 2 | File tree + 2 manifest lines | **Claim pack (mock-up), "what your insurer receives".** Left two-thirds: cover sheet (§2.3) as a paper page with drop shadow. Right third: the evidence index excerpt with an exhibit column and a **✓ copy matches original** column (the current image omits the match column, which is the whole point). Times with zone ("01:12–01:47 GMT"). Folder date earlier than the submission date (e.g. Claim-2026-10-18), or a neutral placeholder. A future date makes it look like an imagined run. |
| 3 | List of five agents | **How it works: you stay in control.** Four steps in a row: **1 Ask** ("We were burgled last night") → **2 Check** (pick items, confirm receipts) → **3 Approve** (each copy approved on the NAS) → **4 Pack** (letter, proof, fingerprints). Under each, an 18 pt grey caption with the agents used (photo-agent, file-agent…). Footer: "Read-only cameras · nobody identified · originals never moved". |

Gallery type: headings 54 pt bold (keep), body at least 30 pt (the current 28 pt is fine on desktop but small on mobile). Every image carries the same mock-up badge, which matches the Skill's honesty pitch.

### 2.3 Claim pack output: what the insurer sees

#### 2.3.1 Critique of the current layout (claim-pack-layout.md)
- Three peer Markdown files plus two folders, with no entry point. An insurer or the user doesn't know where to start.
- The letter's item table and the manifest don't connect. Nothing says "the laptop's proof is receipts/r01… and photos/IMG_0011".
- The manifest is technical only (paths, sizes, hashes). An insurer needs **what each file proves**.
- A Markdown pipe table opened in a plain viewer is hard to read. Most UK home claims are also filed through an **online form plus uploads**, so the user will copy item details field by field. Per-item blocks paste far better than table rows.
- Hashes are truncated in the gallery. They must be full in the real file, or they can't be checked.

#### 2.3.2 Spec (references only, same capabilities, no new writes)

Folder `Claim-YYYY-MM-DD/`, with numbered filename hints so they sort in reading order:

| File | Purpose |
|---|---|
| `01-claim-letter` | The entry point. It starts with the cover summary below, then the letter. |
| `02-evidence-index` | Human index plus integrity table (the current manifest, extended) |
| `03-incident-timeline` | As now, times with zone |
| `photos/`, `receipts/` | Copies, names unchanged |

**Cover summary (top of 01-claim-letter)**
```
CLAIM SUMMARY: prepared [YYYY-MM-DD] from the policyholder's own records
Incident:      Burglary · [YYYY-MM-DD HH:MM] to [HH:MM] [TZ]
Police ref:    ________          Policy no: ________
Items:         [n] items · total [amount per currency] (receipt prices)
Proof:         [n] photo + receipt · [n] photo only · [n] no proof found
Evidence:      [n] files, each fingerprinted (see 02-evidence-index)
Camera events: [n] events recorded (see 03-incident-timeline) / none available
```

**Items section (in the letter): one block per item, sorted by price, highest first**
```
1. 14-inch laptop, [brand/model if confirmed]
   Serial: [user-confirmed only, else "not available"]
   Bought: [YYYY-MM-DD] from [merchant] for [price currency]
   Last photographed at home: [YYYY-MM-DD]
   Proof: E01 receipt · E02 photo · E03 serial label
```
*(This keeps every field the letter structure requires, as item blocks instead of a table. The tech owner should decide whether to keep a table as well.)*

**02-evidence-index**
Part A, *for the reader*: Exhibit | Item | What it shows | File
`E01 | 14-inch laptop | Purchase receipt, date and price | receipts/r01-….pdf`

Part B, *integrity record*: Exhibit | Copied path | Original path | Size | Original modified | SHA-256 (full, monospace) | Copy matches original (✓ / ✕ FAILED)
Footer: "Created [date]. Anyone can re-check any file with a standard SHA-256 tool. Fingerprint of this list: kept separately by the policyholder."
*(The manifest's own hash is computed after saving, so it can't appear inside the file. The completion message delivers it, as the Skill already does.)*

Exhibit IDs are the cheapest clarity win in the whole pack. They come from the file list file-agent returns, so the Skill invents nothing.

---

## 3. Devpost About (about.md / live page)
- It reads well and its structure is sound. Changes:
  - Tagline: replace "tamper-evident" with "verifiable" (or "integrity-checked") to match the PDF and Skill.
  - Add one sentence under "What it does" about the conversation design once §1.3 exists: "It asks one question at a time, shows only what needs your decision, and tells you exactly how many approvals to expect."
  - Testing: make the numbers match the PDF exactly (12 items, 10 receipted, 2 without proof).
  - Add an image caption convention: "Illustrative mock-ups on synthetic data."

---

## 4. Files
- This report: `/workspace/work/ugreen/review/round3/uiux.md`
- Scratch renders (mine, not entry files): `/workspace/work/uiux_r/` (p-1.png, p-2.png, thumb300.png, live_*.png)
- Entry files read, none modified: the PDF, `repo/proposal/answers.py` and `mkpdf.py`, SKILL.md and all references, `img/*.png`, `mkimg.py`, `out/about.md`, the live Devpost page, and the uliya-skill-kit references (safety-and-approval, completion-and-errors). The kit has no conversational-UX guidance, so the templates here are my own proposal, built on the kit's state model.
