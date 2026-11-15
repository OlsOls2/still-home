# Round 12 · Skill core (v3.0.0): SKILL.md, conversation, capability map, changelog

Worker scope: `repo/skill/home-inventory-claim-pack/SKILL.md`, `references/conversation.md`, `references/capability-map.md`, `references/changelog.md`. Spec: `review/round12/spec-v3.md`.

## Result
- **SKILL.md: 2,994 words** (`wc -w`; it was 4,296). Description: 945 characters. It names Still Home, Tonight Check, Room Recall, owners and renters, UK and US.
- **Checker** (`node uliya-skill-kit/scripts/check-skill.mjs repo/skill/home-inventory-claim-pack`): **static-pass, 0 errors / 0 warnings / 0 info**. The other worker's probe.md, tonight-check.md, room-recall.md, homes.md and validation.md were already there when I ran it, so no link warned.
- There are 16 delegations in SKILL.md and 16 in capability-map.md. The action names are unchanged from catalog 2.0.0. **No new catalog action** was added, and there is still no scheduler action in the catalog.

## SKILL.md structure (spec order)
1. Probe: one read-only photo-agent delegation that matches probe.md (sofa or the item's word, page-size 10, meta field names only). The user sees one line.
2. Step 0: loads HomeInventory and Still Home/[label], the inventory's SHA-256 and any policy files.
3. **First proof**: Step 2b for one item, plus one find and one extract or qa. No writes.
4. The sweep, Steps 1–4. Step 5 (policy and renewal) is labelled supporting.
5. **Step 6 Tonight Check** as the headline, then Steps 7–8 (save prompts and an off-NAS reminder).
6. Proof Check.
7. Incident steps: Step 9 **fast lane** (4 replies + 4 save prompts, 5 if the letter asks), Step 10, 10b **Room Recall walk-through**, Step 11 (fingerprints re-checked during the save), Steps 12–15.

Other changes in SKILL.md:
- Plain words throughout: "save prompt", the fingerprint is explained, and there is a model line.
- 5 "pending NAS validation" labels are kept.
- Step numbers are kept, so validation and the other references still line up. Step 12 now covers both cameras and the damage path.

## Delegations moved to capability-map.md
These moved, with their text unchanged, into the new section "Delegations referenced from SKILL.md":
- receipt photos (Step 3) and receipt images (Step 4)
- the policy questions (Step 5)
- folder, tag and album (Step 8)
- targeted search and the document search (Step 10)
- cameras ×3 and damage ×2 (Step 12)
- the letter (Step 14)
- copies

The only edit is the letter's camera line, which now reads "Camera events: not reviewed in this pack".

New capability-map rows: Probe, First proof, Monthly Proof Check (no catalog scheduler), Several homes, and the fast-lane counts. The step columns now include P, F and PC.

## conversation.md
New sections, in order:
- Probe line
- Opening: the question comes first, in 2 short paragraphs
- First proof, with a Sam example that matches tests/transcripts/first-proof-perfect.md
- Tonight Check (fixture numbers)
- Inventory save with 5 or 6 save prompts
- Proof Check (matches proof-check-perfect)
- The full **fast-lane transcript**, with the 4 replies and 4 save prompts marked, the "asks for more" line for 5, and the after-pack offers
- Room Recall walk-through (matches room-recall-walkthrough-perfect)
- Which-home and home-label prompts
- The renter condition record as deferred
- Wording sets with £/$ and contents/personal property

The theft details template now appears only after the pack, on request.

## Discrepancies for the lead
1. **Claims folder.** homes.md says the default is `Claims` in the home folder, but the fast-lane fixtures write to `HomeInventory/Claim-2026-10-29`. SKILL.md just defers to homes.md.
2. **Policy consent in the first proof.** T24 says "yes to the policy found by name", but first-proof-perfect.md has no yes. The opening gives an opt-out ("say 'skip policy'"), and the first-proof qa runs unless the user declines. Pick one rule.
3. **Missing transcript lines.** The fast-lane fixture leaves out the first-hours checklist and the per-item proof lines that incident-paths.md and conversation.md include. The reply and prompt counts are the same either way.
4. **Order.** Proof Check sits before Incident mode in SKILL.md, after Step 8, to keep the step numbers. The spec lists it after the fast lane.
