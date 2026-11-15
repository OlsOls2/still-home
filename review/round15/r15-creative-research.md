# R15 · Researcher + Most Creative judge (r15-creative-research)

## 1. Verdict
Innovation **7/10** as things stand. Insurance claim packs are a crowded niche in this field (at least 4 public look-alikes), so the claim pack and the fingerprints score as table stakes. **Room Recall** and **seen at home / last at home** are the only parts nobody else has. Round 2 gains come from **showing** those two parts in the video, not from building anything new. No Round 1 gate found.

## 2. Findings

**(a) Competitors.** The official gallery is **unpublished** ("The hackathon managers haven't published this gallery yet", https://ugreenhackathon.devpost.com/project-gallery, 15 Nov). The projects below are public Devpost pages that say "Submitted to UGREEN Hackathon 2026". Nobody knows yet whether they make the final 30. I read pages 1–5 in full. Pages 6–8 are from search excerpts only (**unverified**).

| # | Project | What it does | Better than Still Home | Worse |
|---|---|---|---|---|
| 1 | Claim-ready Evidence Pack, https://devpost.com/software/claim-ready-evidence-pack | Builds a claim folder from camera events, before and damage photos, and receipts | Leads with the camera timeline. Simple story | Only works after a loss. No limits, no possession dates, no Room Recall |
| 2 | Claim Evidence Pack, https://devpost.com/software/claim-evidence-pack-for-ugreen-ai-nas | Policy clauses, receipt totals and a "missing evidence" list (flood) | Policy extraction carries clause, file and page. Strong "refuses to guess" message | Only works after a loss. No inventory, no photo timeline |
| 3 | Claim Kit, https://devpost.com/software/claim-kit-er04h3 | Builds a room-by-room inventory before a loss, with a gap list | Strict rules for linking a photo to a receipt (the two-TV case) | Close to our Tonight Check, but no policy limits, no seen-at-home months, no recall after a loss |
| 4 | Splits, https://devpost.com/software/splits-ruc9py | Puts race photos in order, using the finish clock to correct camera times | Very original evidence reasoning. Real data (55 photos) | Small audience |
| 5 | Lingo Night, https://devpost.com/software/lingo-night | Turns your film library into a language course | Uses many NAS capabilities. Charming demo | A broad bundle of features. Uses a cloud subtitle service |
| 6 | omni-claim-guardian (GitHub, **unverified**), https://github.com/kevin9327/UGREEN_AINAS2026 | Incident and contract claim dossier with surveillance, OCR and contracts | Pulls from more domains | Uses identity and number-plate recognition, a privacy risk we deliberately avoid |
| 7 | LeaseDiff (**unverified**), https://devpost.com/software/leasediff-ai-nas-security-deposit-auditor | Challenges deposit deductions using move-in photos | A clear "fight back" story | Overlaps our planned renter record |
| 8 | Photo Backstory / Missing Moments (**unverified**), https://dev.to/kuyacarlo/we-almost-forgot-about-the-ugreen-hackathon-we-shipped-anyway-m8i, https://devpost.com/software/missing-moments | Reads handwriting on old photos / plans photos for a family gathering | Warm "memories" ideas that fit a Most Creative prize | Thin on what's built |

- **High · Innovation is diluted.** Entries 1–3 mean "claim pack" alone wins no novelty points. Our About copy already concedes "fingerprints and limit checks are … not the novelty" (about.md, "How it differs"). Confidence: high.
- **Medium · The video undersells the timeline.** Script v5 shot 3 says the strip is outlined "if shown". But the Skill only shows the strip when the user asks for it (possession-timeline.md L27), so the strip as written will never appear. The one visual nobody else has is missing from the cut. Confidence: high.
- **Medium · The two unique parts never connect on screen.** Act 1 shows "seen at home" in chat. Act 2 scrolls the exhibit list in the letter, not the laptop's item block, which carries "Seen at home: 11 of 12 months before the loss · last at home …" (claim-pack-layout.md L93). Confidence: high.
- **Low · Cameras.** Path C (no cameras) is the right default. Entry 1 owns cameras, so our camera features add no innovation points. Don't spend video time on them.

**(b) Innovation score: 7/10.** It rises to 8–8.5 if Round 2 footage clearly shows Room Recall finding unlisted items (already the hook) plus the before-the-loss proof chain below.

## 3. Highest-upside feasible improvement: the "before-the-loss proof chain"
Make the video follow one item, the laptop, across the acts:
1. **Shot 3:** after the seen line, Sam replies with the existing ask, "show the strip". Hold the 12-cell strip with the gap month outlined (4 s).
2. **Shot 6:** replace the exhibit-list scroll with the laptop's item block in `01-claim-letter`: "Seen at home: [11] of the 12 months before the loss · last at home [18 Nov]" sits beside the receipt and "unchanged since [24 Nov]" (3 s). Then cut back to IMG_0031 for 1 s.
3. **Narration:** "Months before the burglary, the NAS already knew the laptop was at home. The proof existed before the loss." The second sentence is already in v5.

This is the only time on screen where all three sources meet in one line: photo months and place, receipt, and the unchanged copy. No competitor produces that line. Room Recall stays the hook.

- **Effort:** about 1 hour of script edits. Pay for the time by trimming the shot 3 limit line and the exhibit scroll.
- **Risk:** low. It uses existing features and wording. Unknown: whether UGOS chat renders the strip legibly. If not, fall back to the words only.
- **Before 21 Nov without a NAS:** yes, script edits only.

**"Last Seen" framing:** worth it **as narration only**. Round 1 copy and the Skill already say "last at home" (about.md, conversation.md L67, the claim letter), so it is consistent and isn't a new feature. Don't rename the strip, the outputs or the docs. Avoid "witness evidence": it is legally loaded, it overclaims (the About says a fingerprint "isn't proof to an insurer on its own"), and the term never appears in Round 1.

## 4. Urgent fixes
None for Round 1. For Round 2: script v5 shot 3 needs the explicit "show the strip" reply, otherwise the outline instruction can't be met.

## 5. Unknowns
- The finalist list (21 Nov).
- Whether the projects marked unverified above actually submitted.
- How UGOS chat renders the strip.
- How many of the 2,680 participants submitted (the gallery is hidden).
