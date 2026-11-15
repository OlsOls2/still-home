# r14-uiux: UI/UX specialist review (round 14)

Scope: frozen PDF (both pages viewed), 5 gallery images, conversation.md, tonight-check.md. Font sizes are approximate (pdftotext bboxes).

## 1. Verdict
The chat design is strong and humane. It gets to a first proof after one reply, words come before symbols, it never auto-adds anything, and the error states are calm. Page 1 of the PDF sells *User Value* well.
Page 1 undersells *AI NAS Fit* and *Innovation*, though. "Why this needs a NAS" and "it saw things you never listed" are only asserted, never shown. Card 3 also leads with an internal metric ("save prompts") rather than a benefit.

## 2. Findings

**F1 · high · PDF p1 hero ribbon and cards.** Page 1 never says the data stays local. The ribbon reads "✓ Reads before saving · ✓ Originals never moved · ✓ Quotes, never advises". The voice rule's strongest NAS line, "Nothing leaves your NAS", appears nowhere on p1. The NAS experts (photo index, document AI, cameras) first show up in the Q6 table on p2. A 2-minute judge scoring AI NAS Fit (25%) may never reach it. Confidence: high.

**F2 · high · PDF p1 card 3 and gallery 3 headline.** "4 replies + 4 save prompts, burglary" and "4 replies and 4 save prompts to a claim pack" measure effort in an invented term. Judges don't know the term, and the arrows chain a fire step into a burglary step. Outcome: User Value is clear in 3 seconds or not at all. Confidence: high.

**F3 · medium · PDF p1 card 1.** "£12,584.92 provable · 10 of 12 items", then the squares (10/12), then "Proof Score 83%" (10/12 again). That is one fact shown three times. It costs words the page needs for F1. Confidence: high.

**F4 · medium · gallery 2 (Room Recall).** The thumbnails show a sofa, a sideboard and a plant, with no visible soundbar or stand mixer. "2 you never listed" is the product's most innovative claim, but the picture doesn't back it, and a close-looking judge sees an empty claim. Confidence: medium (thumbnails are small).

**F5 · medium · conversation.md vs tonight-check.md.** The same messages have two templates. First-proof close: "Nothing has been saved. Want the same for everything else?…" vs "That's one item. Want me to do the same for everything?…". Proof Check: conversation.md prints "Gone 12 months without a photo: none new." while tonight-check.md says "Each line appears only when it has something in it." Live Round 2 tests would show drifting copy. Confidence: high.

**F6 · medium · conversation.md breaks its own voice rules.** "Never promise a time" vs the save tally "4 save prompts, **under a minute**". "In chat, human dates" vs "last at home 2026-10-18", "Tell your insurer by 2026-11-27" (elsewhere "by Fri 27 Nov") and gallery 3's ISO window. ISO dates read as machine output to a distressed user. Confidence: high.

**F7 · medium · burglary reply-1 message.** It holds the window, a numbered item list, the question, the privacy line, 4 numbered first-hours steps and an optional IMEI line. With two numbered lists, a reply like "1, 3" is ambiguous on a phone, and the question is buried. Gallery 3 drops the steps, so it is cleaner than the real copy. Fix: question last, steps as bullets or a second message. Confidence: medium.

**F8 · low · PDF type and legend.** The meta line and Q4 month initials are about 5–6 pt, and the "–" April cell has no legend (gallery 1 has one). The disclosure box is about 7 pt. Body text (~11 pt), contrast and the Q8 colour + symbol + word treatment are good. Confidence: medium.

**F9 · low · gallery on phone and copy.** At 375 px only the headlines survive; the mono labels drop to about 3 px. Gallery 2's opener "Sorry this happened. Which room…?" apologises before the user has said anything, and it differs from the fire Start template. Confidence: medium.

Keep: first proof after 1 reply; "Nothing is added without your tick"; the "Not used" photo list; error states E1–E10 that each end with a next step; "all ok" replies. About 12% of p1 is empty space, which is room for §3.

## 3. Highest-upside feasible improvement
**Make page 1 a word-neutral visual story that shows what the NAS does, using an image instead of more words.**

1. Use the empty p1 space for a synthetic photo with labelled boxes, plus a 3-node flow: "Photos (ug-photo) → Receipts & policy (ug-document) → Claim pack, on your NAS" (about 12 counted words).
   - The photo could be img/src/photo-living-room.png (boxes: laptop, camera, with camera dates). Better: a synthetic photo with a visible soundbar, boxed "Soundbar · not on your list". That proves the Innovation claim and fixes F4.
2. Fund those words without breaking the 490 cap:
   - Cut the duplicate "10 of 12"/"Proof Score" from card 1 (F3).
   - Merge Q1/Q3's restatement of the cards (Q3 repeats Q1 almost line for line).
   - Rewrite card 3 as "Claim pack · £6,458.99 · 3 documents, nothing sent" (F2).
3. Change the ribbon to "✓ Nothing leaves your NAS (on-device model) · ✓ Reads before saving · ✓ Quotes, never advises" (F1). Keep the cloud-model caveat already in the data-flow box.

Outcome: in 10 seconds a judge sees NAS photo AI turning everyday photos into proof. That moves AI NAS Fit and Innovation, and p1 stands out among text-heavy PDFs.

Effort: about 3–4 h in the existing ReportLab script, plus a recount and a re-check of the checker. Risk: low-medium. The word recount must stay ≤490, and the boxes must be captioned "illustrative, synthetic" so nothing implies a NAS result.

## 4. Urgent fixes (before 16 Nov 07:45 GMT)
1. Card 3 and the gallery 3 headline: replace "save prompts" with a benefit (F2).
2. Put "Nothing leaves your NAS" (with the on-device model) on p1 (F1).
3. ZIP: delete "under a minute" and make the chat date examples human-readable (F6). Make tonight-check.md defer to conversation.md wording, or align the two first-proof and Proof Check templates (F5). These are ZIP edits, so re-run check-skill.mjs afterwards.
4. Add a legend to the Q4 strip ("– no photo"), and raise the month initials and meta line to ≥7 pt (F8).

## 5. Unknowns
- How UGOS's chat renders the 12-cell month strip, numbered lists and bold (fixed-width is not guaranteed). Pending NAS validation.
- Whether UGOS shows its own approval dialogs in a way that matches "Save prompt i of k".
- Whether Round 1 judges view the Devpost gallery at all.
- Whether the synthetic library contains a photo where the soundbar is actually visible. I did not open photos-base.
