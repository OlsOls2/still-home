# r14-users: SIMULATED user panel (round 14)

Everything below is a SIMULATED proxy judgment from reading the frozen PDF, SKILL.md, conversation.md, tonight-check.md, room-recall.md, incident-paths.md, edge-cases.md and gallery-1 to gallery-4. No real users were consulted, and nothing ran on a NAS.

## 1. Verdict
SIMULATED: 4 of 5 proxies would finish the first proof and trust it. The quote-only tone, "nothing is saved" and the honest weakest-proof lines all land well.
The main way users drop off: the burglary pack ends as Markdown files that point at NAS paths. "Your claim pack is ready" (gallery-3) is not something you can send yet, and nothing brings anyone back next month.

## 2. Simulated personas (all SIMULATED)

**P1 (SIM). UK family, 40k phone photos, both partners' phones back up to the NAS.** First try: "the kids' baby photos" as the one thing they'd hate to lose. Confused by: the opener only works for objects ("What's the one thing you'd hate most to lose?"), and the edge case covers only "not found". The laptop is on one partner's account and the TV photos are on the other's: "I can only see files in your own NAS account, plus shared folders you can open." Trust: "seen at home 11 of 12 months" feels uncanny in a good way. Abandon risk: a family with 40k photos hits "at most 30 per category" and "not processed this run". Comes back? Maybe, if reminded.

**P2 (SIM). US renter, modest tech skills.** First try: "am I underinsured". Confused by: "Proof Score 83%" (a score of what?), "Save prompt 3 of 5 · Tag [n] photos", "a file fingerprint (SHA-256)". Their receipts live in Amazon order emails: "save the PDF anywhere on the NAS". Trust: the policy is quoted with clause numbers, and "not advice". Abandon: 5 save prompts for an album and tag they never asked for. Comes back? Unlikely without a nudge.

**P3 (SIM). Burgled last week, stressed.** First try: "We were burgled, laptop and phone gone". Trust: the fast lane is excellent. It is sorry once, gives a checklist, "To block now: IMEI", "Tell your insurer by Fri 27 Nov (clause 8.1)", and names the weakest proof plainly. Confused by: "If you kept a copy of your inventory, its fingerprint starts **[first 8]**… Say "yes, save, it matches"". Also "Before you send it, fill in the lines marked "you add"". Abandon: they don't know how to get 01-claim-letter to the insurer. "Exact menu names: pending NAS validation", and the exhibits are "original NAS paths" an insurer cannot open. Comes back? Yes, to add proof ("add proof"), if the first send worked.

**P4 (SIM). Privacy-conscious homelabber.** First try: reads disclosures and the probe. Trust: positions are compared and discarded, there is no face or plate recognition, and "Nothing leaves your NAS" is shown only when it's true. Confused by: how the Skill knows which model is selected. No catalog step checks this. Abandon: no machine-readable export (CSV/JSON) and no external timestamp anchor. They know a SHA-256 on their own box proves little, and the disclosures admit it. Comes back? Yes, as a tinkerer, if there's a monthly schedule.

**P5 (SIM). Older user with low vision, screen reader or large text.** First try: types "make a list of my valuables". Trust: "words before symbols", short sentences, one question at a time. Confused by: ISO dates in chat ("last at home 2026-10-18", "Tonight Check · 2026-10-23"), which break the voice rule "in chat, human dates". Also the coded replies "2 yes", "5 split", "4 wrong", and the ■ – ○ ? month strip if it is shown. Abandon: 5 separate NAS save dialogs. Comes back? Only if someone sets it up for them.

## 3. Findings (SIMULATED severity)
- **High. The claim pack can't be sent as it stands.** conversation.md "Pack saved" / incident-paths.md: "Exhibits point at original paths; copies are offered after the pack." A sendable folder costs "[k + 2] save prompts", and the hand-over route is "pending NAS validation". Gallery-3 shows "Your claim pack is ready." Confidence: high.
- **High. The sentimental first answer isn't handled.** tonight-check.md asks "the one thing you'd hate most to lose". Common answers (photos, a pet, grandma's ring with no receipt) get no template that redirects to an insurable item. Confidence: medium-high.
- **Medium. Household photos on other accounts or shared spaces are missed.** The catalog's search-picture has `range-share` and search-screen has `storage-type personal-shared`, but the Skill uses neither (grep shows 0 hits). This hits Room Recall hardest. Confidence: medium (what the parameters mean is pending NAS validation).
- **Medium. ISO dates in chat contradict the Skill's own voice rule.** conversation.md voice rule vs the Sam examples and the gallery. Confidence: high.
- **Medium. Nothing brings users back.** "A monthly run is offered only if UGOS can schedule a Skill." Otherwise "Next month, ask me…". The receipts album is the only pull back. Confidence: high.
- **Low. Fingerprint jargon in the burglary path.** The optional "it matches" step costs a stressed user effort for nothing. Move it after the pack. Confidence: medium.
- **Low. Inconsistent wording for the inventory copy.** incident-paths.md says "the copy you emailed yourself"; conversation.md says "If you kept a copy of your inventory".

## 4. Single highest-upside change (SIMULATED panel consensus)
**Make "Claim pack ready" mean "ready to send": a self-contained Hand-over folder by default.** The Quick pack would copy the evidence files into Claim-[date]/evidence and save one letter that includes the schedule of loss and a numbered exhibit list. It would close with exactly one tested sentence on how to download or share the folder from the UGREEN app (recorded on test day as a real menu path). Pair it with a "send-ready check": every exhibit is a copy, no "you add" line is left except name/address/policy number, and fingerprints match.
- Why: it turns the strongest moment (P3) from "a draft on my NAS" into an email attachment. It also gives the Round 2 video a real end state (the folder opened on another device) that judges can test.
- Effort: about 1 day of SKILL.md, conversation and validation edits. Test day must confirm whether `cpmv` takes several `src` values or a folder. If it does, copies cost 1 prompt; if not, be honest: "4 + k" prompts, with the "4 replies" headline kept and the prompt count restated.
- Risk: the save-prompt headline grows. Mitigation: announce copies as a single block, and keep "Quick pack, links only" as the opt-out.

## 5. Urgent fixes (before 2026-11-16 07:45 GMT)
1. Add a sentimental/uninsurable answer template: "Photos can't be valued, but I can check the thing they're on. What item would cost most to replace?"
2. Use human dates in every chat example and the gallery ("Sun 18 Oct"); keep ISO dates for files.
3. Probe/Step 1: add a `range-share` / `storage-type personal-shared` attempt, marked pending NAS validation.
4. Burglary: move "it matches" out of reply 4 and into an after-pack offer.
5. Q10 in the PDF: name "how you send the pack to your insurer" as pending NAS validation.

## 6. Unknowns
- Real UGOS save-dialog UX, and whether 5 dialogs feel like 5 taps or 5 interruptions.
- Whether a cloud model is the default on the iDX6011 Pro (this changes P4 and the "Nothing leaves your NAS" line).
- Whether household-account photos are reachable at all.
- What a real insurer accepts (Markdown vs PDF).
- All persona reactions are simulated, not observed.
