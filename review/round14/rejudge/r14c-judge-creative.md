# R14c judge: Most Creative (Innovation & Differentiation)

Read only: RULES.md, frozen-v310 proposal PDF, references/room-recall.md. I assumed the market already has walkthrough apps, background-object photo apps (Bevel, ProofList) and Preloss (limits, receipts, SHA-256).

## Scores
| Criterion | Score | Rationale | Confidence |
|---|---|---|---|
| **Innovation & Differentiation** | **6/10** | Room Recall (listing objects in the background of old photos) and limit checks already exist in Bevel, ProofList and Preloss. What is new is the **possession timeline** ("seen at home 11 of 12 months", worked out from place labels) and the **camera events**. Both are mentioned but neither leads the pitch. The burglary before/after comparison is a good idea, but it is buried in a reference file. | Medium-high |
| User Value | 8/10 | "Find your protection gap tonight" plus a gap figure (£4,598 over limit) is concrete and urgent. The tick-to-add rule earns trust. | High |
| Technical Quality | 7/10 | Strict orchestration: capped delegations, a search fallback chain, the E9 error, read-only until approval, and person handling in photos. Several steps depend on behaviour still to be checked on the NAS (scene search vocabulary, the `ai-object-name` format). | Medium |
| AI NAS Fit | 8/10 | Years of local photos, local cameras, the on-device model and five experts are all used. This only works on a NAS, not on a phone. | High |

## Is Q5 honest and convincing?
> "Walkthrough apps need rooms filmed; photo-scan apps need uploads; UGOS search finds pictures. Still Home works day one from years of photos on your NAS: months each item appears in your home photos, which you confirm, plus camera events and your policy's clauses."

**Mostly honest, not convincing.**
- "Photo-scan apps need uploads" is a thin difference. A judge who knows Bevel or ProofList will see that the core idea (objects in old photos) is the same, and that a camera-roll scan barely counts as an upload.
- "Your policy's clauses" is already Preloss territory.
- Q5 lists four features but never names the one claim that no competitor can make.
- Q5 also doesn't mention Preloss, so any judge who knows Preloss will spot the overlap straight away.

## Single bold change
**Make "Last Seen" the headline: proof that the item was in your home just before the loss.** For each lost item, the Skill would combine:
- its monthly possession strip, with
- the latest sighting before the incident from the home security cameras (`event-timeline` / `event-evidence` on ug-surveillance) or the newest home photo.

Then it states one line, for example: *"Laptop: in your home photos 11 of 12 months; last seen on the study camera 9 Nov 18:42, 3 h before the break-in. Receipt £2,199."*

Phone apps and Preloss can show that you once *bought* or *photographed* something. Only a NAS that holds both years of photos and your own cameras can show you *still had it at that address on the day*. That is the question insurers actually push on.

To make the change:
1. Rewrite Q5 around this claim and name the competitors directly ("Bevel/ProofList find objects; Preloss checks limits; only Still Home proves it was still home").
2. Use a Last Seen card as the page-1 hero, not the Proof Score.
3. Move the before/after burglary comparison into Q3.

The words for this can come from trimming Room Recall copy that duplicates what's already on the market. This one change would move Innovation from 6 to about 8 or 9 and make the entry the clear Most Creative pick.
