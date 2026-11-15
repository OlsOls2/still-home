# Round 13 judges: fresh blind pass (Still Home v3.0.0)

Checker: `static-pass`, 0/0/0, 16 files. Description 945/1,024 chars. PDF 489/500 words (entrant's strict count). Rules: https://ugreenhackathon.devpost.com/rules.

**Gate (all three judges): PASS.** One completeness flag: the rules' Q9 asks for **"two core test cases and one edge case"**. The PDF lists Core 1/2/3 and **no edge case**. validation.md has one ("T10 Edge, no inventory"), but the PDF never mentions it.

## J1: UGREEN PM
UV **9.0** · Innov **8.0** · Tech **8.0** · Fit **8.5** → **8.4** (confidence high/med)
- **Why:** The "If your home burned tonight" check gives value on day one, which fixes the usual problem that nobody opens insurance tools. The first proof before any save, the 3 weekend jobs and the 4-reply fast lane are strong product flow. It uses photos, documents, files, knowledge and cameras, so it shows off the whole NAS.
- **Flags:** "It needs no setup" (About) vs SKILL.md "Setup: photo AI indexing and the document agent". Proof Score is just 10/12, so it may read as a relabelled ratio.
- **Verdict:** top 3 for cash (Silver or Bronze). Among about 25 claim entries, it stands out on polish and the day-one framing.
- **Change:** Make the Q9 edge case "burglary, no inventory ever made" (T10, £2,508.99). That proves the no-setup claim and fills the missing rule item.

## J2: Most Creative
UV **8.5** · Innov **8.5** · Tech **7.5** · Fit **8.0** → **8.1** (med)
- **Why:** Two ideas are new in this category. Room Recall finds items you never listed in incidental photos. The 12-month "seen at home" strip turns photo dates into evidence that you owned something. Renewal Watch is a smart extra. Receipts, a letter and a hash index are standard in rival entries.
- **Flags:** The PDF hero leads with £, not the novel parts. Room Recall gets one line in Q5.
- **Verdict:** Most Creative contender. It only gets dismissed if a rival does photo-based room reconstruction better.
- **Change:** Make the hero a before-fire photo with its tickable object list. Move £12,584.92 second.

## J3: skeptical UGOS engineer
UV **8.0** · Innov **7.5** · Tech **7.0** · Fit **8.0** → **7.6** (med)
- **Why:** Disciplined. The delegations are self-contained, the action list checks against catalog 2.0.0 (33 actions, 7 CLIs), it reads before it writes, it has run budgets, a 5-check Probe with fallbacks and "never retry a write", SHA-256 claims stay modest, and cloud vs local data flows are disclosed.
- **Flags:**
  1. About 228 KB of Markdown (conversation.md is 36 KB). That is a context-load risk, and nothing addresses it.
  2. Matching depends on `ai-object-name` with plain text plus vision-vlm "same object?" checks.
  3. The 384 checks are self-scored synthetic fixtures, and the scorer isn't shipped.
  4. "4 save prompts" is a pending-NAS prediction used as a headline number.
- **Verdict:** finalist. Top 3 only if testing day goes cleanly. Dismiss risk: medium.
- **Change:** Add a 5-action "minimum path" Tonight Check that survives Probe checks 1 and 3 failing, and name it in Q7.

## Panel
Mean **8.0** (8.4 / 8.1 / 7.6). User Value (tiebreak) averages 8.5. Consensus: finalist, credible top-3 or Most Creative. Most urgent fix: **Q9 edge case**.

## Inconsistencies (exact text)
1. **Q9 labels.** The PDF has "Core 2, Room Recall walk-through" and "Core 3, burglary fast lane", and no edge case. validation.md has "T9 Core 2, burglary" and "T10 Edge, no inventory".
2. **Watch over the limit, not counted.** Gallery 3 shows "Diver's automatic wristwatch £3,950.00", which is above the "£1,500" limit. Gallery 1 says "2 items over your single-item limit, not specified £4,598", and gallery 4 counts only the laptop and camera. This is right only because the watch is specified (validation.md: "specified items (4.3) with the wristwatch"), and no public artifact says so. It reads as an arithmetic error.
3. **"No setup".** About: "It needs no setup." Gallery 2: "NO SETUP NEEDED". SKILL.md: "Setup: photo AI indexing and the document agent".
4. **Renewal timing.** Gallery 4 has "RENEWS 2027-02-01" beside "Did my new policy change anything?". The caption says "At renewal… so it's now over." It is unclear the renewal already happened (the period started 2026-02-01).
5. **Aggregate limit appears only once.** Gallery 4: "Unspecified valuables (£5,626.99) are now over the £5,000 limit (clause 4.4)". That is missing from the Tonight Check in gallery 1, the thumbnail and the PDF.
6. **Save prompts.** About: "4 replies and 4 save prompts", no qualifier. The PDF, gallery 3 and SKILL.md add "(5 if the letter draft asks)".
7. **Checker line.** PDF Q8: "0 errors, 0 warnings". About: "(0 errors, 0 warnings, 0 info)".
8. **People in photos.** Gallery 2: "A photo with a person is used only for dates." SKILL.md 10b: "ask once to use or skip photos with people".
9. **Track.** "Automate Your Workflow" is defensible, though Room Recall leans toward "Bring Memories to Life". Not an error.

Consistent across all artifacts: £12,584.92 · 10 of 12 · 83% → 92% · £2,199.00 · 11 of 12 (April gap) · 2026-10-18 · £6,458.99 = 2,199 + 3,950 + 309.99 · 7 files unchanged since 2026-10-23 · notify by 2026-11-27 · soundbar and mixer dates · 33 actions / 7 CLIs / 5 agents.
