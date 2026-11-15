# r14-judge-creative: independent judge, Most Creative lens (Innovation & Differentiation)

Reviewed: frozen PDF, ZIP, RULES.md. Checker re-run: 0 errors, 0 warnings. Competitor pages opened 2026-11-09.

## 1. Verdict
Strong, very rigorous finalist on User Value and Technical Quality, but **not yet a Most Creative pick**. Its headline novelty ("reads the photos you already took, finds things you never listed") is already shipped by cloud tools, and Q5 misdescribes the market. The parts that really are new (months seen at home, zero-capture/zero-upload, camera fusion) are there but buried.

**Scores (Round 1 lens):** User Value **8**/10 (conf. high) · Innovation **6**/10 (conf. medium-high) · Technical Quality **8**/10 (conf. medium: excellent design, nothing has run) · AI NAS Fit **8**/10 (conf. medium-high).

## 2. Findings

**F1: high. PDF Q5 claims a difference that the market has already closed.** Evidence: "Inventory apps need typing, and chat AIs can't see your files. Still Home reads the photos you already took, finds things you never listed." In 2026 dozens of apps don't need typing: Preloss (video walkthrough, AI itemises; https://preloss.app/), ReEmber, WHIG, Identithing. Pulling items out of the backgrounds of old photos is Bevel's main pitch: "Upload them to Bevel and our tools will extract the items from the backgrounds" (https://www.bevelmade.com/, free, 3M+ items). ProofList does the same: "identifies the items visible in the background" (https://proof-list.com/use-cases/fire-loss-inventory). A judge who knows the market reads Q5 as naive. Confidence: high.

**F2: high. Other "smart" parts are matched too.** Preloss already does coverage-gap checks against policy limits, receipt/serial OCR, a claim ZIP, and SHA-256 hashes "anchored in the Bitcoin blockchain". So the fingerprints, policy limit check and claim pack are **conventional**, not differentiators. They are execution quality. Confidence: high.

**F3: medium (positive, under-sold). What is genuinely new:**
(a) **Possession Timeline**: "seen at home k of 12 months" built from EXIF date plus a home GPS cell that is then discarded (possession-timeline.md). None of the tools I checked answers the insurer's third question, "was it still there?", from passive photo history.
(b) **Zero capture and zero upload, before any loss**: capture apps need a walkthrough, and Bevel/ProofList need you to upload family photos to a cloud after the loss. Only a NAS can sweep a household's whole photo archive privately on day one (Tonight Check).
(c) **Camera events joined to inventory proof** (Step 12, ug-surveillance).
(d) Proof Check monthly deltas: the inventory keeps itself up to date.
Q5 mentions (a) in eight words and (b) and (c) not at all.

**F4: medium. The headline invites "your NAS burned too".** "If your home burned tonight" plus a NAS in that home is an objection judges will raise straight away. The only answer is in Q10 ("keep an off-NAS copy") and in SKILL.md's reminder. The catalog has no backup or sync action (checked capability-catalog.json), so the Skill can't solve it itself. The proposal needs to frame this, not hide it. Confidence: high.

**F5: low. Proof Score** ("items with both proofs ÷ all items") is a renamed coverage metric. Good UX, but not an invention. **F6: low.** The month strip is the most distinctive image in the entry, but it is small and unexplained in PDF Q4. **F7: Round 2 risk.** 33 actions, the probe, save-prompt counts and Room Recall vision are all pending NAS validation. Creativity judged on a real NAS rewards one signature moment that works more than breadth. Confidence: medium.

## 3. Highest-upside feasible improvement: make "Last seen at home" the signature, fused from photos and cameras
**Change:** reposition the entry from "AI inventory from your photos" (crowded) to **"your NAS has been a witness for years: it can show each item was still at home, and when it was last seen"**. Then add one new mechanic that no cloud app can copy:
- For each claimed item, combine the **last photo at home** (existing Step 2b) with the **last camera snapshot in which vision sees the item**. Use ug-surveillance `event-timeline` (it has `room`/`location` parameters) to get events before the incident, then `event-evidence` snapshots (purpose export_request), then `vision-vlm` "is [item] visible?". If the snapshot comes back as a NAS file path, the result reads "Last seen at home: 27 Oct 21:12, living-room camera; last photo at home 18 Oct". For a burglary, comparing snapshots before and after gives candidates to confirm as stolen (user ticks, as now).
- Rewrite Q5 (stay word-neutral, since you're at 489/490): "Capture apps need a walkthrough; photo tools need your family photos uploaded after the loss. Still Home needs neither: from photos and cameras already on the NAS it shows each item at home month by month, and when it was last seen." Make the month strip plus "last seen" the hero visual in Q4 and the Round 2 video's key moment.

**Why it wins Most Creative:** it gives a new kind of evidence (presence over time, with a time narrowed down) instead of an AI list. It only works on a NAS (private photos plus local cameras plus local vision). It's demoable in 20 seconds, and the test plan already stages a camera incident.
**Effort:** 1–2 days of Markdown and PDF work, using only catalog actions that are already mapped.
**Risk:** medium. `event-evidence` may return a reference rather than a file path (already flagged in capability-map.md). The test NAS cameras may be absent. Indoor snapshot vision quality is unknown. The photo-only fallback keeps it safe, and it must be stated as "pending NAS validation".

## 4. Urgent fixes (before 2026-11-16 07:45 GMT)
1. Replace Q5's false "inventory apps need typing" (F1). Highest priority for Innovation.
2. Answer the fire-survival objection in one clause (Q7 or Q10): the inventory is a small text file meant to go off the NAS, and photos stay where they are (F4).
3. Stop relying on SHA-256 or the policy check as signs of novelty anywhere (F2). Keep them as trust features.

## 5. Unknowns
- Whether a niche app already shows month-by-month "seen at home" (none found; search not exhaustive).
- Whether `event-evidence` returns a snapshot path that `vision-vlm` can read; whether the test NAS has cameras.
- How judges weigh breadth against one signature moment. All runtime behaviour is unvalidated.
