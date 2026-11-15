# Round 12 · Devpost images v3.0.0 (thumbnail + 4 gallery, built around the chat)

Renderer: `python3 mkimg_v5.py [name…]` (playwright + Chromium; HTML in build_v5/). Design system unchanged from round 10 (Fraunces / Inter / IBM Plex Mono; forest, ochre, brick on paper; film-grain living-room photo is the only generated image, non-informational). v4 images kept in img/backup-v4/ (the 4 old gallery PNGs were removed from img/ after backup; thumbnail.png overwritten).

## Files (1500×1000)
| File | What it shows |
|---|---|
| img/thumbnail.png | Hero question "If your home burned tonight, what could you prove?", "Still Home", Tonight Check tile: £12,584.92 · 10 of 12 items provable, 12-cell item strip (10 filled, 2 ochre dashed), Proof Score 83%, gaps 50mm lens · Hybrid bike |
| img/gallery-1-tonight-check.png | Chat: "Checked what this NAS supports (5 checks)" → "What's the one thing you'd hate most to lose?" → Sam "My laptop" → proof card (11 of 12 months, April no photo, last at home 2026-10-18; receipt £2,199.00; over £1,500 single-item limit, clause 4.2, not specified) → "Nothing is saved…" → "Yes, check everything" → Tonight Check (£12,584.92 for 10 of 12 items; 2 over limit not specified £4,598; 3 weekend actions: lens statement line 83% → 92%, re-photograph Diver's automatic wristwatch last at home 2023-01-03, receipt or statement for Hybrid bike; Proof Score 83%) |
| img/gallery-2-room-recall.png | Chat: "A fire in the living room" → 4 photos checked (thumbnail strip, crops avoid laptop/camera) → on your list 55in TV, Electric guitar, Handheld games console; 2 you never listed Soundbar (2025-12-25 to 2026-07-19), Stand mixer (2026-05-17) with empty tick boxes; 1 unsure; "Nothing is added without your tick." "Next room?" Side: Across 1 room 3 / 2 / 1; "No setup needed" |
| img/gallery-3-burglary-fast-lane.png | Sam replies labelled 1–4 of 4 (what/when, "Yes, those 3", "Later", "Yes, save"); items £2,199.00 + £3,950.00 + £309.99; Save prompt 1–4 of 4 (Claim-2026-10-28/, 01-claim-letter, 02-evidence-index, 03-incident-record) + "5 if the NAS also asks to save the letter draft"; pack: 3 items £6,458.99, 7 files "Unchanged" since 2026-10-23 (single status word), notify insurer by 2026-11-27; off-NAS copy line; Room Recall / camera events offered after |
| img/gallery-4-seen-at-home-renewal.png | Seen at home strips: laptop 11 of 12 (April gap, 2026-10-18), console 1 of 12 (2026-09-27), wristwatch 0 of 12 weakest proof (2023-01-03). Renewal Watch: £2,500 → £1,500 (clause 4.2), now over and not specified: laptop £2,199.00 + Full-frame mirrorless camera £2,399.00 = £4,598.00; valuables £5,626.99 over £5,000 (4.4, was £7,500); renews 2027-02-01, refresh from 2027-01-25 |

All numbers checked against repo/round2/synthetic-library/headline-numbers.json and spec-v3.md. No UGREEN names/logos (chat header is a generic "NAS assistant · skill: Still Home"). Every image labelled "Illustrative mock-up · synthetic data" (window bar + footer, thumbnail tag on photo). Persona "Sam". No date after 2026-11-16 except notify-by 2026-11-27 and policy renewal dates (2027-01-25 / 2027-02-01, policy test data as in v4). User-facing copy says "save prompt", not "approval".

## Accessibility
Greys darkened: ink-2 #4E483F (7.9:1 on paper), ink-3 #5C564B (6.4:1; footers, mono captions), ochre text #7A4E0E (≥5.3:1 on every tint), brick 5.0–5.9, forest 7.1–9.1, mint on forest 6.1. Dashed "no photo" outlines #8C826F (UI, ~3:1).

## QA (full size + 300 px contact sheet, build_v5/contact-300.png)
Fixed in pass 1: laptop/camera visible in Room Recall crops (would contradict the list) → re-cropped; old item-strip gaps in middle → moved to end; "4 . 2" mono spacing → Inter; √ glyph → dot; Save-prompt labels wrapping and right column overflowing → tightened; g4 bubbles not styled (CSS brace bug) → fixed; advice-like "Ask your insurer to specify…" → v4 refresh line; forest card text overflow → shortened; empty card bottoms filled with true facts (valuables limit, "Together £4,598.00").

## Blind critique (Dribbble designer + hackathon judge), final
- Thumbnail 8.5 — question reads first, £12,584.92 and "10 of 12" legible at 300 px; strip echoes the brand. Nit: sub-line small at 300 px.
- G1 Tonight Check 8.5 — finally shows the conversation; two-step columns tell the day-one story. Nit: some air under the left column.
- G2 Room Recall 8.5 — tick boxes + "Nothing is added without your tick" make consent visible; side totals scan instantly. Nit: Fraunces "3" is quirky.
- G3 Burglary fast lane 9.0 — honest turn count is the headline and is countable on screen; one status word.
- G4 Seen at home + Renewal 8.5 — strike-through £2,500 → £1,500 instant; brick weakest-proof band works. Not a chat (Sam bubbles as card prompts).
Nothing below 8.

Open: no video/proposal references updated (not in scope); other docs that cite old gallery filenames (gallery-1-inventory.png etc.) need the new names.
