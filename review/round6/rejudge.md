# Round 6 blind re-judge: Home Inventory Claim Pack v2.2.1

I judged copies taken at 17:27 GMT on 5 Nov 2026 (`/tmp/c6j/`): a 2-page PDF and a ZIP with SKILL.md plus 12 references. I checked the rules at ugreenhackathon.devpost.com/rules: four equal criteria, ties go to User Value, the ten answers must total 500 words or fewer. `check-skill.mjs` gave static-pass with 0 errors and 0 warnings, and the description is 919 characters. A 13-action spot-check against catalog 2.0.0 (parameter names, enums, effect and approval) matched every one.

## Scores (each judge scored separately first)

| | User Value | Innovation | Technical | AI NAS Fit | Total | Confidence |
|---|---|---|---|---|---|---|
| J1 UGREEN PM | 9 | 8 | 8 | 9 | **34/40** | medium-high |
| J2 Devpost, Most Creative | 8 | 8 | 8 | 8 | **32/40** | medium |
| J3 sceptical UGOS engineer | 8 | 7 | 7 | 9 | **31/40** | medium |

**J1 (PM).** A real, costly moment, told clearly on page 1. "Quotes, never advises", copy-not-move and no faces are easy for UGREEN to defend. What costs points: 12 approval taps during a burglary, and a feature list that reads as a product roadmap rather than one hero.

**J2 (Most Creative).** Inventory apps already exist. What's new is Room Recall ("things you forgot you owned") and the possession strip. Room Recall is buried as Q9's edge case, and the hero leads with a percentage when it could lead with a surprise.

**J3 (engineer).** Undocumented behaviour is handled with unusual care (fallback table, test-day check #1, one cpmv per file). But three assumptions carry a lot of weight. (a) The value format of the object-typed `ai-object-name`/`ocr-contains` affects Steps 1, 2b, 3, 10, 10b and 12b. (b) GPS field names in `meta` are undocumented, and the "at home" claim depends on them. (c) The timeline counts photos of *a* laptop, not *this* laptop, with only 2–4 VLM same-object checks. SKILL.md is 5,178 words of parent instructions. Q7 doesn't cover what the rules ask for there: inputs, permissions or approval types, and model choice.

## PDF↔ZIP consistency

These match: 33 actions, 12 references, 114/114 checks, 30 fingerprints, £6,458.99, £4,598, 83%, notify by 27 Nov, and the April gap.

Minor mismatches:
1. **Q9 Core 2 says "12 save prompts".** validation.md T9 says "12 (13 if the letter draft prompts)".
2. **The Q6 table leaves out the `file-workflow` CLI** (get-user-dir). SKILL.md lists 7 CLIs, but the table shows 6.
3. **Hero "11 of 12 months".** validation.md says that on test day in November this becomes 10 of 12. The hero sits on a PDF dated 5 Nov over a "last night" burglary, while the synthetic clock stops on 30 Oct.

## Ranked defects and exact fixes

1. **Word-limit exposure (compliance risk).** The answers come to about 440–446 words, but the page-1 hero adds 118 words that aren't counted. A strict counter gets about 560. Fix: cut the hero to numbers plus labels of 6 words or fewer (e.g. "83% · 10 of 12 items proven", "11 of 12 months at home", "£6,458.99 claim · 7 files unchanged"). Delete the amber callout, since Q4 already carries the limit line. Then state "answers plus page-1 cards: N words" with N under 500.
2. **Q7 is too thin for the rubric's Technical Quality questions.** Rewrite it in about 60 words: inputs; permissions and approval types (workflow, gateway, conditional, each announced as "i of k"); model (the NAS assistant's model, local preferred, with the run budget); errors (retry reads once, never writes, keep partial results). Trim Q5 to pay for the words.
3. **The "proof it was still at home" overclaim.** Rename it everywhere to "dated photos of it at home". Add one Q10 limitation: "a photo shows an item of that type; the Skill checks it is the same one only by colour/brand, so the user confirms."
4. **Approval friction.** Replace "12 save prompts" with the approval tally, and make sure the 13th (letter draft) is mentioned. Better still, see J1's bold change below.
5. **Q6 lacks step numbers.** Add a Step column (1–2b, 3–4, 5/5b, 7–8, 9–11, 10b, 12a, 14–15) and the `file-workflow → get-user-dir` row.
6. **Test-day check #1 is a single point of failure.** Name it first in Q8 "Pending".
7. **SKILL.md length.** Move the Renewal Watch and voice-note steps into the references to get under about 4,000 words.

## Boldest feasible change per judge (each worth a full point)

- **J1, User Value 9→10: a "3-tap claim pack".** Default the pack to the letter plus an evidence index that points at the fingerprinted originals, with no copies: 3–4 approvals instead of 12. Copying the 7 files becomes one opt-in step. The index already carries the SHA-256 values, so integrity is still provable.
- **J2, Innovation 8→9: make Room Recall the hero.** Rebuild page 1 around one image: a year-old birthday photo of the living room, with a soundbar and stand mixer circled, captioned "Your photos remember what was in the room: 2 things you forgot, found after the fire." Move Room Recall from "edge case" to Core 2 in Q9, with burglary as Core 1 and inventory as the edge case. Retitle Q1 to match.
- **J3, Technical 7→8: cut scope to the core.** Drop Renewal Watch and voice notes from v2.3, and list them in Q8 as "deliberately deferred". Make the theft camera path optional, behind one line. In exchange, add a written "first-hour test-day script" in validation.md: the five checks run in order (object-value format, meta GPS names, scene search, create-album, cpmv dst), each with its pass result and the fallback that switches on if it fails.

## Verdict
The entry is a strong Finalist candidate. Mean: **32.3/40**. Under the tie-break it is helped by User Value (8–9). The main risks, the uncounted hero words and a thin Q7, are quick fixes.
