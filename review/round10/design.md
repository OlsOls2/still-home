# Round 10: Devpost art direction (thumbnail + 4 gallery images)

Problem: v2.3.0 images read as generic AI output: flat mint ground, default DejaVu sans, a stock tick-list, a heavy black disclaimer bar.

## Concepts (img/concepts/, AI-generated, mood only, never shipped)
- **A. Editorial home** (concept-a-editorial-home.png): warm film-grain living-room photo + ivory paper UI card, serif display, 12-cell month strip. Best: emotional ("home"), distinctive, and the strip is a natural hero. Risk: the photo must not carry information. **Chosen.**
- **B. Evidence dossier** (concept-b-evidence-dossier.png): dark desk, manila folders, typed exhibit index. Strong mood, but it reads after-the-fact and grim, drowns at 300 px, and looks like a stock "case file".
- **C. Crafted product UI** (concept-c-crafted-ui.png): Linear/Things-style floating windows on stone. Clean but generic SaaS, with no sense of home. Its precision (hairlines, radius, layered shadow) was folded into A.
- **D. Gallery in direction A** (concept-d-gallery-editorial.png): hairline table, tinted dot chips, oat side card, small photo crop. Used as the gallery template.

Only generated image in the finals: img/src/photo-living-room.png (no logos, no text). Used as the thumbnail's left panel and one small crop in gallery 3. All text, numbers, strips and chips are HTML rendered by headless Chromium (mkimg_v4.py), so they are exact.

## Design system
- **Palette:** paper #F4EFE6 · card #FBF8F2 · oat #EBE3D4 · ink #1C1B19 · ink-2 #5E584E · ink-3 #766F63 · rule #D8CEBC · forest #1F4D3A (primary / "at home") · forest tint #DDE7DD · ochre #8A5A12 / tint #F2E1BE (over limit, check, gaps) · brick #9E3B26 / tint #F3D8CD (missing proof). No gradients or purple; subtle paper grain.
- **Type** (fonts/, Google Fonts OFL): Fraunces (variable, opsz 144, SOFT 30–100) for display, headline numerals and italic quotes; Inter (tabular numbers) for UI and body at 17–22 px; IBM Plex Mono for kickers (uppercase, +0.14em), dates, file names, clauses and the footer.
- **Spacing:** 1500×1000 canvas, 72 px outer margins, 8 px base unit, 24–32 px gutters between cards, 14 px card radius, 1 px hairlines, 1.5 px ink rule under table headers.
- **Status chips:** 30 px pill, 7 px leading dot in currentColor, tinted background + dark same-hue text (Matched = forest, Over limit / Check = ochre, No value proof = brick). Neutral notes sit beside them as plain ink-2 text. No tick icons.
- **Month strip:** rounded squares; filled forest = seen at home; dashed outline = no photo (ochre dashed for the April gap on the thumbnail).
- **Honest label:** 15 px Plex footer, "Illustrative mock-up · synthetic data · not a NAS screenshot", plus page number. On the thumbnail it is a small translucent tag on the photo.
- **Contrast** (WCAG): ink-3 on paper 4.3:1 (footer only), ochre on tint 4.6, brick on tint 5.0, forest on tint 7.6, mint on forest 6.1.

## Facts check (same as v2.3.0 and out/captions.txt; numbers from repo/round2/synthetic-library/headline-numbers.json)
Laptop seen 11 of 12 (Nov 2025 to Oct 2026, April empty), last at home 2026-10-18 · console 1 of 12, 2026-09-27 · watch 0 of 12, 2023-01-03 · £4,598 over the £1,500 single-item limit · £5,626.99 over £5,000 valuables · 25% of £50,000 · Proof score 83% → 92% · £6,458.99, 7 evidence files, E01–E07, NG4Z…Q6L4 · Room Recall: a separate fire test, 4 photos, soundbar + stand mixer never listed · Renewal £2,500→£1,500, £7,500→£5,000, £1,500→£1,000, £2,500→£2,000, £50→£100, 60→30 days; renews 2027-02-01, refresh from 2027-01-25. Quick pack is not shown (it was not in v2.3.0 either). The "UGREEN AI NAS Skill" line was dropped from the thumbnail (no trademarks).

## Blind critique (demanding Dribbble designer + hackathon judge)
Pass 1 issues, now fixed: the laptop was hidden behind the thumbnail card; the April gap was too faint at 300 px (now ochre dashed); a headline widow on gallery 1; a "(cl. / 4.3)" wrap; dead space between gallery 1's cards; a misaligned mono baseline on gallery 2; empty card bottoms on galleries 3 and 4; a "limit." orphan on gallery 4; footer grey below 4:1.

Final scores:
- **Thumbnail 8.5/10.** Magazine-cover calm; "Still Home" and the 12-month strip read instantly at 300 px, and the card points at the real laptop in the photo. Nit: the promise line is about 9 px tall at 300 px, legible but quiet.
- **G1 Inventory 8.5.** Clear hierarchy; the ochre £4,598 does the work. A bit text-dense for a judge skimming.
- **G2 Claim pack 8.0.** The quote headline is great; the document tabs feel real. The right-hand lower card is the least designed area.
- **G3 Still at home + Room Recall 8.5.** The strips are the best idea in the set. The sofa crop is decorative, which is fine, but could be cut.
- **G4 Renewal Watch 8.5.** Strike-through then arrow is instantly legible; the forest renewal card anchors the page.
Nothing is below 8, so no second iteration was needed.

Rebuild: `python3 mkimg_v4.py [name…]` (needs `pip install playwright && playwright install chromium`). Old images: img/backup-v2.3.0/.
