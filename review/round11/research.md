# Round 11 Research: rules, rivals, winner patterns
Compiled Sat 7 Nov 2026, 11:15–12:10 GMT. Data: `round11/scan/` (`parsed.json` = 153 public UGREEN project pages, `html/` raw pages).

## Verdict
Our niche now has **25 visible claim/inventory entries** (of ~153); Room Recall is our only truly unique hook, yet it is buried (Q9 edge case, Q5 second).
All prizes are overall, not per track. Make Room Recall the headline to win a finalist slot and the Most Creative prize.

## Official facts (rules page, accessed 7 Nov 11:20 GMT: https://ugreenhackathon.devpost.com/rules)
- **Deadline:** 15 Nov 23:45 PT = **16 Nov 07:45 GMT**. Finalists 21 Nov; Round 2 22–30 Nov (one NAS day, iDX6011 Pro); winners about 6 Dec.
- **Round 1 judging:** a pass/fail viability gate, then **four equally weighted criteria**: User Value; Innovation & Differentiation; Technical Quality; AI NAS Fit & Validation. Up to **30 finalists**. Judging "may utilize… automated AI-driven analysis"; humans decide.
- **Round 2:** fresh scores from the working Skill, a video under 3 minutes and the docs, plus whether Round 1 ideas "were delivered".
- **Ties:** User Value breaks them.
- **Prizes (all overall, none per track):** Gold $20k, Silver $10k, Bronze $6k, and **2 × Most Creative $5k**. Most Creative = top Innovation scores; one prize per project.
- **Exposure:** strong projects can be released on the Skills Hub (UGREEN LinkedIn).
- **UGREEN's page** (https://ai.ugreen.com/pages/ugreen-hackathon): "You don't need to build the most complicated Skill." It mentions a Round 1 video, but the rules say none is required.
- **Field:** 1,497 participants (829 on 30 Oct). Gallery unpublished.

## Findings
**F1. HIGH. Niche saturation is worse than on 30 Oct.** 25 claim/inventory/insurance Skills found (12 on 30 Oct), plus warranty cousins. Expect 1–2 to reach the final. *Confidence: high (lower bound).*

**F2. HIGH. Someone else uses our exact name.** https://devpost.com/software/home-inventory-claim-pack-o7twhs is titled "Home Inventory Claim Pack". Our ZIP name is identical. Several other pairs share names too. Judges may confuse us. *Confidence: high.*

**F3. HIGH. Room Recall is unique.** No rival lists a lost room's contents from everyday photos (all-page text search). Each rival inventories valuables or has the user name the lost items. The pain is real: a claims VP had never seen a claimant with a pre-loss list (https://www.insurancejournal.com/news/national/2014/08/18/337870.htm). *Confidence: high.*

**F4. MED. Policy-limit checks are not unique.** Claim-Ready kc431p flags sub-limits ("jewelry exceeds the theft sub-limit"). ClaimReady also checks item limits. Only we diff renewals.

**F5. MED. Strongest rivals.**
- ClaimReady (claimready-tfrdxo): sealed append-only pack, computes the policy deadline.
- Home Inventory Keeper (home-inventory-keeper): broadest scope.
- Homeproof (homeproof-2n1rgy): real-photo dry run that found "12 holes".
- Homeproof (homeproof-vnhgat): warm first-person story.
- Claim-Ready (claim-ready-kc431p): checks sub-limits.
- Claim Evidence Pack (claim-evidence-pack-suif27): handles parcel and deposit cases.
- claim-ready (claim-ready-t5keyv): written by an insurance advisor, has a video.

Likely finalists from outside the niche: Remember When (remember-when-q30zui), Foreman (foreman-9en7qy, has a video), uFinder, Goodnight Today, Eighteen.

All slugs are at devpost.com/software/<slug>. Our About runs 239 words; ClaimReady, Homeproof and Home Inventory Keeper run about 1,100–1,300. *Confidence: medium (pages only).*

**F6. MED. Past winners point the same way.**
- **Gemini API 2024** (ai.google.dev/competition): Jayu, the deepest showcase of the sponsor's tech; Vite Vere, autonomy for one vulnerable group.
- **Alexa Multimodal 2019:** Loop It, the purest showcase of the newly promoted APL feature.
- **Gemini Live Agent 2026:** ORION, one vivid high-stakes scenario.

The pattern: show off the sponsor's new capability (local vision AI over a years-deep private photo library), build around one scenario, and make the stakes clear. Room Recall hits all three. *Confidence: medium-high (official blog excerpts).*

## Single highest-upside improvement
**Lead with Room Recall: "the list you can't write from memory."**
- **Tagline and PDF subtitle:** "After a fire, Still Home lists what was in the room, from photos you took for other reasons."
- **Q1:** keep the inventory sentence and add the Room Recall clause.
- **Q5:** open with Room Recall plus the Enservio line.
- **Q9:** promote Room Recall to **Core 2**. Keep the burglary pack as Core 1 and make the edge case "no photos of the room in 12 months, so it says so and adds nothing".
- **Hero gallery image:** the Room Recall tick-list.

Why: it ties Innovation and AI NAS Fit to what only an AI NAS can do, and gives Round 2 a 20-second wow shot.

**Effort:** 3–5 h (text plus one image, within the 500-word limit by trimming Q6/Q7). **Risk:** Round 2 must deliver it. VLM room listing is unvalidated, so frame it as "candidates you confirm, never added unticked" and state a target such as "finds ≥ X of Y fixture items".

## Urgent fixes (before 16 Nov 07:45 GMT)
1. **Fix the name clash (F2).** Make the PDF and Devpost title read "Still Home" first, and drop or alter the "Home Inventory Claim Pack" subtitle (e.g. "Still Home: proof your things were there"). Rename the skill only if the checker re-run is cheap.
2. **Devpost About.** Add about 120 words in Olly's voice: a "Why this isn't another claim pack" paragraph naming the three hooks, plus a Room Recall walk-through.
3. **Keep the track.** It has no prize effect.

## Unknowns
- Whether there are track quotas (the rules say "highest-scoring").
- The true entry count; rival PDFs are not public.
- Whether Round 1 judges read the About or gallery.
- Room Recall accuracy on the real NAS.
