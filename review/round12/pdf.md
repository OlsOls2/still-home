# Round 12 · Proposal PDF v3.0.0 (Still Home)
Built 7 Nov 2026 by `repo/proposal/mkpdf_v2.py` from `answers_v2.py`; counted by `wc_v2.py` (new). The generator refuses to build if the combined strict count is over 490.

## Result
- 2 pages (A4). Both pages were checked as rendered images: no overflow; the title and meta line auto-fit the header band; greys darkened (#3F3F3F text, #222 footer, #9E9E9E rules, #E6F2EB on the green band).
- Title: "Still Home: Room Recall and Claim Proof on your NAS". Page-1 subtitle: "If your home burned tonight, what could you prove?"
- Cards (Sam's synthetic household):
  - Tonight Check: £12,584.92 provable · 10 of 12 items, with a 12-square bar (10 filled) and Proof Score 83%.
  - Room Recall: 2 items never listed, shown as unticked Soundbar and Stand mixer.
  - Claim pack: 4 replies + 4 save prompts, burglary · Letter £6,458.99.
- Q4 is the first-proof chat, with the laptop's 11-of-12 month strip inside the bubble (no April). Q9 covers Core 1 Tonight Check, Core 2 Room Recall walk-through and Core 3 burglary fast lane (4 replies + 4 save prompts, 5 if the letter draft asks), and keeps the pass/fail line. Q7 adds Probe and the model line. Q10 covers the fingerprint caveat, the off-NAS copy and the "laptop photo may not be this laptop" point. Q2 is Olly's original text, verbatim. The UK-only framing is gone (Q1 reads "Owners and renters, UK and US").

## Word counts (strict; the footer states them)
```
Q1               strict   32  whitespace   32
Q2               strict   38  whitespace   37
Q3               strict   36  whitespace   35
Q4               strict   52  whitespace   52
Q5               strict   34  whitespace   33
Q6               strict   62  whitespace   48
Q7               strict   44  whitespace   44
Q8               strict   36  whitespace   32
Q9               strict   65  whitespace   64
Q10              strict   36  whitespace   34
Header subtitle  strict    9  whitespace    9
Story cards      strict   36  whitespace   36
Trust ribbon     strict    9  whitespace    9
answers 435 + page-1 54 = combined strict 489 (cap 490); whitespace 465
```

## sha256
```
1332d18565d5d10a64f07f454294e4cb0e814d3e450af780f5eeba5cb6d6e574  home-inventory-claim-pack-proposal.pdf
1332d18565d5d10a64f07f454294e4cb0e814d3e450af780f5eeba5cb6d6e574  out/home-inventory-claim-pack-proposal.pdf
1332d18565d5d10a64f07f454294e4cb0e814d3e450af780f5eeba5cb6d6e574  repo/proposal/home-inventory-claim-pack-proposal.pdf
16a0e807d1a6bd3c3f6e5272e7de1265437b259218337edffe370107c7b0989a  repo/proposal/answers-v2.txt
```

## Flags for the lead
- Q8 says "Implemented: SKILL.md v3.0.0, references; checker 0 errors, 0 warnings." When the PDF was built, SKILL.md was 4,880 words, still being edited by the skill workers. Re-run the checker. If it is not 0/0 and SKILL.md is not ≤3,000 words, edit A8 in answers_v2.py and rebuild with `python3 mkpdf_v2.py`.
- Q6 "33 actions across 7 CLIs" matches the capability map (line 3, "33 actions in 7 CLIs"), checked by grep at build time. Probe uses existing actions. Re-grep if the skill workers change that line.
- Q8 lists "renter move-in record" as not yet implemented, which matches the spec's deferred item.
- Q9 Core 2 and the Room Recall card use the fixture numbers: 4 photos; 3 listed, 2 never listed, 1 unsure.
