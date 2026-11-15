# Round 5 · Judge A: Home Inventory Claim Pack (simulated, internal only)
Rules, resources and updates re-fetched 5 Nov 2026 ~16:35 GMT. No rule changes; the only update is a Community giveaway. Deadline still 15 Nov 23:45 PST (16 Nov 07:45 GMT). Round 1 judges see only the PDF and ZIP. FAQ: list every AI tool used; write the idea and PDF answers in your own words.
Checker (`check-skill.mjs`, catalog 2.0.0): **0 errors, 0 warnings**. Spot-checked actions are all in the catalog. ZIP: SKILL.md (31 KB) + 12 Markdown references.

## Scores (out of 10)
| Criterion | Score | Confidence | Rationale |
|---|---|---|---|
| User Value | **8.0** | Med-high | A sharp, emotional problem: proving ownership after a burglary. Inventory mode and Renewal Watch give a reason to use it before any loss, so it isn't a once-a-decade tool. Against it: "12 approvals" for a 7-file pack reads as friction, and the target user ("insured households") is very broad. |
| Innovation & Differentiation | **8.0** | Medium | Inventory apps exist (Sortly, Encircle), so the core isn't new. New: the "still at home" 12-month timeline, Room Recall from everyday photos, and limit checks quoted from your own policy. Expect a skeptic to ask whether the matching can tell your red bike from any red bike. |
| Technical Quality | **8.0** | Medium | The orchestration is serious: 32 delegations, run budgets, resumable runs, all five status states, copy-only writes with SHA-256 re-verification, no face recognition. Risks: it's long and complex (≈22.7k words across the package), and none of it has run on a NAS. |
| AI NAS Fit & Validation | **8.5** | Med-high | It uses the local photo AI index, OCR, document extract and reconcile, surveillance events and on-box hashing. Privacy story is coherent. The validation plan is concrete, with 2 core cases and 1 edge case with numeric pass marks. |
| **Total** | **32.5/40** | | Likely a finalist (my estimate: top ~15–20%), not yet a lock for the top 5. Tie-break on User Value is solid but not the strongest point. |

## Gate and credibility risks
- **Theme gate:** passes easily.
- **Inconsistency, urgent:** `about-short.md` says "One SKILL.md plus **ten** references". The PDF Q8 and the ZIP have **twelve**.
- **Word-count claim:** the PDF states "446". My extraction of Q1–Q10 gets about **464** (it counts the You/Skill labels and the table header). That's still under 500, but an exact number that's wrong invites doubt.
- **Jargon a non-UK, possibly ESL judge won't parse in 60 seconds:** "not specified" (a UK insurance term), "Slim pack", "12 approvals", "Proof Score 83%" (never defined in the PDF), and step IDs "10b, 12a, 12b" in the Q6 table that mean nothing without SKILL.md.
- **Process residue:** `references/changelog.md` line 13 says "(round-4 user and UX review)", and the AI disclosure mentions "simulated judge reviews". Disclosure is right; "round-4" just signals heavy AI iteration.
- **Density/legibility:** the PDF renders cleanly with good type size. Page 1 hero, flow diagram and Q1–Q5 get the idea across in about 30 seconds. Gallery mock-ups are legible and honestly labelled.

## What would make it top tier vs dismissed
- **Top tier:** a judge comes away with one plain line, "it proves your stuff was still at home and finds what you forgot to list after a fire", and trusts the numbers.
- **Dismissed as:** "an over-engineered checklist with 12 approval pop-ups", with the timeline matching seen as unreliable and the jargon unexplained.

## Single highest-upside improvement (before 16 Nov 07:45 GMT)
**Plain-English pass on PDF page 1 and Q9, wording only.** Effort ~1 hour plus re-render; low risk if it stays under 500 words. Targets User Value (the tie-break) and the 60-second read.
- Hero tile 1: "of kit over the £1,500 single-item limit, not specified" → "**over your policy's £1,500 per-item limit and not listed on it**".
- Q4 second Skill line → "Skill: "Between 18:00 and 08:00? I've copied 7 proof files, all unchanged since your inventory. Claim total £6,458.99. You approve each save.""
- Q6 table: change the Steps column to plain phases ("inventory", "receipts", "timeline", "Room Recall", "claim pack") instead of 10b/12a/12b.
- Q9 Core 1: "Proof Score 83%" → "**proof found for 10 of 12 items (83%)**".
- Footer: "446 whitespace-separated words" → "**Under 500 words (about 450–490 depending on how names are counted)**".

## Other urgent fixes
1. `about-short.md`, "How I built it": "plus ten references" → "**plus twelve references**".
2. `references/changelog.md` line 13: "(round-4 user and UX review)" → "**(user and UX review)**". The checker should still pass; re-run it and confirm, then re-zip.
3. Optional, Q5 or Q7: one clause on why "12 approvals": "UGOS asks once per saved file; I announce the count first so there are no surprises." This turns friction into a trust point.

## Unknowns
- Whether `search-picture` time filters use capture date or upload date. (Skill re-dates from metadata.)
- How reliably the VLM's "same object?" check works, and whether indoor photos carry GPS often enough for the "at home" timeline to hold up.
- Whether a 31 KB SKILL.md fits the NAS assistant's context comfortably. The kit sets no limit.
- Whether AI-assisted drafting of the PDF text is penalised under the "own words" advice.
