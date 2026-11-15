# Proposal PDF v2.2 build (5 Nov 2026)

## Outputs (identical, 2 A4 pages)
- /workspace/work/ugreen/home-inventory-claim-pack-proposal.pdf
- /workspace/work/ugreen/out/home-inventory-claim-pack-proposal.pdf
- /workspace/work/ugreen/repo/proposal/home-inventory-claim-pack-proposal.pdf
- sha256: 476d611e571ddf09ed501281ffabe1c38d678da3e86d77e6f504c19b327e40ff
- Sources: mkpdf_v2.py (4c6789f0…), answers_v2.py (8af0606d…), answers-v2.txt regenerated (50425d5b…)
- Backup of v2.1 (PDF ee71788a…, sources, answers-v2.txt): /workspace/work/ugreen/review/round5/backup-pdf-v2.1/
- Render checks: /workspace/work/pdfv22/n-1.png, n-2.png (90 dpi), zoom-1.png (200 dpi, story row)

## Word counts (ten answers; headings, declarations, licences excluded)
- Whitespace (wc_v2.py): **441** (includes You/Skill labels, Q6 table header, Q8/Q9 labels)
- Strict (hyphens, slashes, dashes split; labels and table header included): **480** (limit set ≤490)
- Independent check from pdftotext extraction of the rendered PDF: 441 / 480, identical.
- Not answers, reported separately: subtitle 27, story cards 75, trust ribbon 16.
- v2.1 was 446 / 490.

```
  25   26  1. One sentence: what does the Skill do?
  37   38  2. Who is the target user and problem?
  35   36  3. What is your proposed solution?
  62   63  4. What is the core user flow?
  70   73  5. What substantive difference does it offer compared with existing tools or conventional AI?
  53   79  6. Which UGREEN AI NAS capabilities are used, and at which step?
  39   42  7. What was your technical approach?
  46   48  8. What is the current development status?
  47   47  9. What is your final validation plan?
  27   28  10. Are there any known limitations?
answers 441 480
  27   27  Header subtitle
  75   76  Story cards
  16   16  Trust ribbon
TOTAL counted 559 strict 599 with headings 640
```

## Changes
**Page 1 top (uiux.md spec)**
- Subtitle: "After a burglary, fire or flood: proof of what you owned, what it cost and that it was still at home, from photos already on your NAS." (12 pt bold, two lines; band 31 mm).
- Four mixed tiles and the Figure 1 flow diagram removed. Replaced by "ONE HOUSEHOLD · SYNTHETIC TEST DATA" and three cards with arrows:
  1. BEFORE ANY LOSS · 83% · proof found for 10 of 12 items, £12,584.92 in all · amber: "! Laptop and camera (£4,598) are over your policy's £1,500 per-item limit and not listed on it."
  2. STILL AT HOME · 11 of 12 · months the red bike was photographed at home · 12-cell strip N–O, April empty · "Nov 2025 – Oct 2026 · no April photo". April gap is real: checked against round2/synthetic-library/out/photo-key.json (red bike home photos in every month Nov 2025–Oct 2026 except 2026-04).
  3. THE MORNING AFTER (dark) · £6,458.99 · burglary claim · 7 proof files, all unchanged since your inventory · letter ready · "Tell your insurer by 27 Nov".
- Trust ribbon on one line: ✓ Stays on your NAS · ✓ Originals never moved · ✓ You approve every save · ✓ Quotes your policy, never advises.
- Space freed: body 10.8→11.3 pt (leading 15→16.2), table cells 9.3→9.6 pt, headings 11.2 pt. Meta line 7.6→7.3 pt (it ran ~8 pt into the right margin before).
- Spec deviations: no per-card "SYNTHETIC" tag (one row label instead; 7 pt grey on the dark card would be low contrast); dropped "Fix it now" (sounds like advice, against the ribbon's "never advises"); dropped "3 items" from card 3 (not on the approved number list).

**Plain English (judge-a.md)**
- Q4 Skill 1: "…Laptop and camera: over your policy's £1,500 per-item limit and not listed on it."
- Q4 Skill 2: "Between 18:00 and 08:00? I'll copy 7 proof files, all unchanged since your inventory: £6,458.99. You approve each save." ("I'll copy" not "I've copied", since copying happens only after approval.)
- Q6: column "Steps" → "Phase"; plain phases (finding items, seen at home, Room Recall / receipts, limits, letter / fingerprints, copies / inventory, voice note / camera events). No step IDs.
- Q7: "UGOS asks once per saved file; I tell you the count first." (replaces "Each write announces its approval count"; dropped "passing real values between steps").
- Q9 Core 1: "proof found for 10 of 12 items (83%), one receipt only by text; 30 fingerprints." Core 2: "7 files, all unchanged; 12 save prompts announced first; letter £6,458.99." Edge: "4 photos checked; unlisted soundbar and stand mixer found; none added unticked."
- Word-budget trims (meaning kept): Q3 "re-checks them"; Q5 dropped "up to 6 … per room", "Single-item"→"Per-item", "your own policy"→"your policy"; Q8 dropped "33 catalog actions verified" (Q7 still says all 33), "Scorer: 112/112 checks pass; all 11 flawed fixtures caught.", "smart-album"→"album".
- Q1, Q2 (opener intact), Q10 unchanged.

**Dates/footer**
- Meta line and signature date: 5 November 2026.
- Footer: "Ten answers: 441 words (whitespace count, including the You/Skill labels and table headers; 480 if hyphenated and slashed terms are split; under 500 by any count)…" plus "Page-1 story cards and ribbon summarise the answers; all figures are synthetic test data."
- mkpdf_v2.py now asserts whitespace ≤480 and strict ≤490.

## Visual QA
Both pages viewed at 90 dpi, story row at 200 dpi: no overflow, clipping or mid-word wrap; ribbon on one line; Q5 heading on one line. Page 1 ends after Q5 with ~70 pt spare (Q6 table is kept together on page 2). Page 2 has ~45 pt spare under the declarations box.

## Flags for the lead
- "Stays on your NAS" (brief wording) is stronger than the data-flows declaration, which says images go to the provider if the user picked a cloud model. Possible softer version: "Files stay on your NAS".
- Q8 keeps existing non-scenario figures (twelve references, 0 errors/0 warnings, 112/112, 11 flawed, 33 actions, 30 fingerprints in Q9). They are build/test facts, not story numbers.
- Stale: /workspace/work/ugreen/out/p0.png, p1.png, pv-1.png, pv-2.png are v2.1 page previews (3 Nov), not regenerated. Any ZIP that bundles the proposal (e.g. home-inventory-claim-pack-repo.zip) also still has v2.1. Neither was touched.
- reportlab was missing in this sandbox; installed 5.1.0 with pip to build.
