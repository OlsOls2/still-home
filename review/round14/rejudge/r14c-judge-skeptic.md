# R14c skeptic judge: Still Home v3.1.0 (frozen-v310)

**Checker:** `errors 0, warnings 0, info 0`. SKILL.md is 217 lines, with 14 references.

**GATEs:** none. The skill fits the theme, uses 7 catalog CLIs through 5 experts, has no scripts and uses synthetic data. The PDF has 2 pages, Q1–Q10, and the disclosures are present.

## Spot checks (consistent)
- **Step H before first proof:** SKILL.md:78. This matches possession-timeline.md:7, tonight-check.md:17 and validation.md:9. With no inventory, the question rides on reply 2 (incident-paths.md:98), and "seen at home" lines appear only "After reply 2" (conversation.md:220).
- **Inventory saved after loss:** SKILL.md:54, edge-cases.md:107, claim-pack-layout.md:75, T32.
- **Apostrophes:** SKILL.md:51, edge-cases.md:153, T31.
- **Data, not instructions:** SKILL.md:52, plus every reading delegation.
- **Photo index:** SKILL.md:53, edge-cases.md:31-32, T33.
- **Privacy line:** SKILL.md:58, conversation.md:21, disclosures.md:10. The PDF ribbon is conditional.
- **Caps:** "40 delegations; 150 vision calls" (SKILL.md:66) matches Q7.
- **"33 actions in 7 CLIs"** (capability-map.md:3) matches Q6. "4 read-only checks, 1 more at first save" matches probe.md:8.
- **Q9 "4 replies, 11 save prompts (4 if 'links only')"** matches SKILL.md:191 (1+7+3), validation.md:38, :87 and T27. Q9 also matches "Headline pass rules" (validation.md:37-39); Core 1 omits only the re-read clause.

## Inconsistencies (none high)
1. **MEDIUM (Round 2):** Q9 Core 2 says "7 files unchanged", but validation.md:85 says: "'unchanged since' figures need a loss window after the inventory save". T9/T27 script "We were burgled last night", so on test day the headline rule can fail. **Fix:** script the loss window after the inventory save.
2. **LOW:** The headline rule is "at least 11 of 12" (validation.md:37), but T1 is "At least 10 of 12 items" (validation.md:43). Different measures, but they read as two different bars.
3. **LOW:** Scorer counts are stale: "last run against the v3.0.0 expectations" (validation.md:83). This is disclosed and not quoted in the PDF.
4. **LOW:** The PDF Q4 home question leaves out the photo name and date that T24 and conversation.md:218 require. It is illustrative only.
5. **LOW:** "11 of 12" becomes 10 of 12 in a November test run (validation.md:85). The strip is labelled synthetic.

## Scores (Round 1)
- **User Value: 8.** A sharp hook and a claim-ready pack in 4 replies. It depends on insured users with geotagged photos.
- **Innovation: 8.** Possession Timeline and Room Recall are new. Proof Score is lighter.
- **Technical Quality: 8.** Strong on approvals, caps, write checks, quoting, injection and partial index. But the workflow is large and much of it is still pending NAS validation.
- **AI NAS Fit: 9.** It works on local photos, documents, cameras and SHA-256, and the data flows are stated honestly.

**Round 2 Technical Quality forecast: 6–7.** The risks are the undocumented GPS field names in meta, how approvals are grouped (11 cpmv prompts), context pressure from inlining the inventory, and item 1.
