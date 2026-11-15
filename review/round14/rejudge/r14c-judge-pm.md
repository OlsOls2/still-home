# R14c Judge — UGREEN PM skim (Still Home v3.1.0)

Read only RULES.md, the 2-page PDF (text and page images) and SKILL.md.

**Gate: PASS** (high confidence). It fits the theme, is clearly an AI NAS solution and runs through registered experts. The disclosures are complete.

| Criterion | Score | Rationale | Conf. |
|---|---|---|---|
| User Value | 9 | A real, painful moment ("Nobody can find it that morning") with a payoff I can see: £4,598 in items over the limit, and a claim pack. Owners and renters, UK and US. | High |
| Innovation & Differentiation | 8 | Proving ownership from photos already on the NAS ("Seen at home 11 of 12 months") is new. Room Recall is new too but barely shown. Q5 sets it against apps that need filming or uploads. | Med-high |
| Technical Quality | 8 | Caps, a read-only probe, announced save prompts, quoting and injection rules, a save check before any retry, and SHA-256 kept honest. Dense, but disciplined. | Medium |
| AI NAS Fit & Validation | 8 | Local photo index, vision, docs, cameras and storage, with photo positions kept inside the photo expert's task. A clear on-device privacy line. Measurable pass rules. Nothing has run on a NAS, but Round 1 doesn't score that. | Med-high |

**Total 33/40. Top 30: YES** (~90%). **Top 3: plausible, not secure** (~40%). Polish and value are top-tier. Friction and feature sprawl are what hold it back.

## Top 3 remaining weaknesses

1. **Approval friction in the hero scenario.** Q9 says "4 replies, 11 save prompts (4 if "links only")". To a PM, 11 approvals for someone who was burgled last night undercuts "fast lane". The SKILL even budgets "1 folder + [N] copies + 3 documents (+1 per name clash)".
2. **The title feature is barely visible.** The title says "Room Recall and Claim Proof", but Room Recall gets one sentence ("Room Recall lists a lost room from everyday photos") and no visual. Page 1 shows Tonight Check only. "Proof Score 83% → 92%" is never defined.
3. **Feature sprawl and jargon.** The description names Tonight Check, Room Recall, Quick claim pack, Proof Check, Renewal Watch, home labels and Proof Score. The SKILL uses "Spine", "E8" and "Step 2b". Small count mismatch: "33 actions, 7 CLIs" against "orchestrates five registered experts" and a 5-row table. Also, "send-ready Quick claim pack" sits next to "Sending the pack … unvalidated".

## Single highest-upside change

Fix the burglary path's approval story. Batch the Quick pack writes behind one announced approval ("Save prompt 1 of 1 · claim folder, 3 documents, 8 copies"), or make "links only" (4 prompts) the default. Then rewrite Q9 Core 2 as the user outcome: "4 replies, 1 approval, a send-ready pack". If UGOS really does need one approval per write, say that in one clause and lead with the 4 replies. This lifts User Value (the tie-breaker) and Technical Quality at once. If there's room left, add a single line defining Proof Score.
