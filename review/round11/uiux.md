# Round 11 · UI/UX specialists (conversational-AI UX + visual/brand)

**Verdict.** The visual identity is the best in the field we've seen: calm, premium, and the month strip is a memorable signature. But the gallery never shows a chat, and the real burglary journey is about 11 user turns plus 4 approvals, far more than the "one sentence → pack" story the proposal tells.

## Findings

| # | Sev | Location | Evidence | Conf |
|---|---|---|---|---|
| 1 | High | img/*.png | None of the 5 images shows the UGOS assistant chat. The Skill *is* a conversation; judges never see it. | High |
| 2 | High | SKILL.md Step 9–15; conversation.md | Burglary path as written: confirm window → a burst of up to 5 messages (first hours, To block now, picker, a/b/c/d/e/f details, fingerprint question, policy offer) → cameras "all or choose?" → pick events → Room Recall offer → people use/skip → after photo → tick → Step 13 decisions → letter "ok" → pack go/copies → 4 approvals. About 11 replies, the morning after a break-in. | Med-High |
| 3 | High | proposal p1 §4 | "Overnight? Quick pack: … 4 approvals" squeezes about 10 turns into one. Judges who re-test will notice. | High |
| 4 | Med | conversation.md "Inventory fingerprint check" | A distressed user is asked to compare 8+8 characters against an email they may not have sent. It adds a turn early and isn't needed to build the pack. | High |
| 5 | Med | First-run inventory | The first value shows up only after 4 read steps (minutes). Then come review, three offers and up to 6 approvals. No early "aha". | High |
| 6 | Med | Opening message | 3 paragraphs; question mid-paragraph, caveat after it. | High |
| 7 | Med | gallery-3 | One image mixes two incidents: burglary strips on the left, "A fire in the living room · A SEPARATE TEST" on the right. "Separate test" reads like QA jargon. | High |
| 8 | Med | gallery-2 | Status labels don't match: "Verified" on E01–E03, "Fingerprint matched" on E04–E07. Chat says "unchanged". Pick one word. "Camera 2 events, on request" is jargon. | High |
| 9 | Low | gallery-1/4 headlines | "£4,598 of kit … not specified" uses UK insurer jargon. US/CN judges won't know what "specified" means. | Med |
| 10 | Low | footers, "Positions are never saved" | Mid-grey mono text at about 4.4–4.7:1 contrast. Barely AA at small size. | Med |

Keep: the voice rules, the approval tally and the kind error states E1–E10.

## Single highest-upside improvement: a "60-second first proof" hero, shown as chat

**Journey.** Default first run proves *one* item before the full sweep:
> **You:** Make a list of my valuables for insurance.
> **Assistant:** I'll start with your most valuable thing so you can see what proof looks like. What is it? (for example "laptop") Nothing leaves your NAS, and I won't change your files.
> **You:** laptop
> **Assistant:** **14-inch laptop: seen at home in 11 of the last 12 months** (not April). Receipt found: £2,199, 3 Mar 2025. **Limit:** that's above your £1,500 single-item limit (clause 4.2) and not named on your policy. Shall I do the same for everything else? It takes a few minutes, and nothing is saved until you approve.

About 3 read calls, zero writes. Add a matching **burglary fast lane**: after the window is confirmed, send *one* message with the picker and a one-line details prompt. Default to "all cameras" and the Quick pack with no copies. Move Room Recall, the fingerprint check and the policy offer to *after* "Your claim pack is ready". Target: **4 replies + 4 approvals**.

**Gallery: replace or add (1500×1000, same palette).**
- **G0 "The conversation"**: a phone-width UGOS chat frame (generic, no device trademarks). User bubble "We were burgled last night: laptop, watch, console." Assistant bubble with the window line, "Approval 2 of 4 · saving 01-claim-letter", and a native-looking Approve / Decline prompt. On the right, the resulting Claim-2026-10-28 folder. Caption: "4 replies, 4 approvals. Nothing sent."
- **G1b "First proof in a minute"**: the 3-bubble exchange above, with the laptop strip rendered inline in the assistant bubble.
- **G3 split**: (a) burglary strips only. (b) Room Recall as a chat result: bubble lists "3 Soundbar · 4 Stand mixer", the user replies "3, 4", and a confirmation follows.

Effort: about 1 day (spec edits, 2–3 mock-ups, fixtures re-run). Risk: low–medium. Mock-ups must quote conversation.md word for word and stay labelled; update the T9/T13 fixtures.

## Urgent fixes (under 1 hr each)
1. Proposal §4: show the honest turn count ("4 replies, 4 approvals"), or change the flow so it's true.
2. gallery-2: use one status word ("Unchanged ✓") everywhere. Change "Camera … on request" to "2 camera events, footage kept".
3. gallery-3: drop "A SEPARATE TEST". Title the right panel "After a fire (another example)".
4. Opening message: question first, caveat as a final short line. Two sentences plus a question.
5. Move the fingerprint check after the pack is ready, worded as optional.
6. Darken footer and caption grey to at least 6:1.

## Unknowns
- How UGOS renders approval prompts and chat markdown. Turn counts are inferred from the spec.
- Whether one-item vision + timeline really takes about 60 s on the NAS.
- Whether judges re-test cold or with an inventory.
