# Round 5 UI/UX panel: Home Inventory Claim Pack

## Verdict
The craft is strong: a consistent palette, symbols always paired with words, mock-up labels, calm copy. The weak spot is the first 10 seconds. Neither the thumbnail nor the top of PDF page 1 says "insurance claim after a burglary or fire" in plain words. The four headline numbers come from four different scenarios. UK jargon ("not specified", "slim pack") slows judges down.

## 1. The 60-second judge skim

- **Thumbnail:** the headline is readable at 300 px, but "it" has no subject, and neither "insurance" nor "burglary" appears. **! Limits** doesn't say what is wrong. "at home · 11 Oct" is about 7 px on a phone. → The judge should get the problem before the product.
- **PDF p1:** the KPI strip shows four unconnected facts, and three of them need jargon to read. The flow diagram repeats the Q4 dialogue. → One storyline instead (spec below).
- **Gallery:** in 1, a two-line amber headline with "not specified". In 3, two features share one frame, and "Timeline test library" adds doubt. 4 is the clearest.
- **Phone (360 px):** gallery tables fall to about 8 px, so only headlines and big numbers survive.
- **Inconsistencies (a credibility risk, cheap to fix):**
  - about-short and the live page say "ten references". The ZIP has 12, and PDF Q8 says twelve.
  - The live page says "11 perfect fixtures pass". The PDF says "112/112 checks".
  - Live captions 3 and 4 are older than captions.txt.

## 2. In-product conversation journey

**Strengths:** a pre-filled first message with the privacy promise, an empathetic incident opening, good E1–E10 empty states, and a decline path that keeps confirmed work.

**Recommendations**
1. **12–13 approvals on the worst morning of the user's year.** "Keep a running tally" has no template. Add one before each prompt: `Approval 5 of 12 · copying E04 Watch receipt. Your original stays put.` In the Step 15 announcement, give the arithmetic: "1 folder + 7 copies + 4 documents = 12 taps, about a minute." → Fewer abandon mid-pack; judges see the friction is designed for.
2. **The NAS asks for a different number of approvals than announced**: no wording exists. Add: "Your NAS asked for one more approval than I said, to save the letter draft. 13 in total." → Trust survives a count that's off.
3. **The user says the fingerprint doesn't match.** edge-cases says "say so plainly", but there is no template for the most sensitive moment. Add: "Your copy doesn't match this inventory. I'll still build the pack and note 'inventory not checked' on the cover."
4. **No resume phrase.** E5 says "pick this up later". Add: "Say 'carry on with my claim'."
5. **Inventory first message:** add "It takes a few minutes". Move the family-accounts caveat to the draft review. → A faster yes.
6. **Theft details a–f:** a reply read by position is easy to get wrong under stress. Echo the parsed answers back as labelled lines first.
7. **Jargon:** gloss "specified" on first use as "named on your policy as a high-value item".
8. **Accessibility:** good overall. Make each caption lead with the outcome, since captions double as alt text.

## 3. Highest-upside change: redesign the top half of PDF page 1

**Why:** Round 1 is judged on this PDF, and every judge reads its top 45%. One connected story beats four unrelated numbers, and it still reads on a phone.

**Spec (A4, 595 × 842 pt; current palette; DejaVu Sans)**

- **Header band** (0–78 pt, unchanged). New subtitle (11 pt bold, white):
  "After a burglary, fire or flood: proof of what you owned, what it cost and that it was still at home, from photos already on your NAS."
- **Story row** (y 92–262 pt, 42 pt margins). Three cards, 160 × 170 pt, with 13 pt gaps and green "→" arrows. Each card: an 8 pt letter-spaced caps label, a 26 pt bold figure, 10 pt body (nothing below 9 pt), and a 7 pt grey "SYNTHETIC" tag top right.
  1. **BEFORE ANY LOSS** · **83%** · "of items have a photo and a receipt" · amber: "! Laptop and camera are over your £1,500 single-item limit. Fix it now."
  2. **STILL AT HOME** · a 12-cell strip (9 pt cells, sixth a dash) · **11 of 12** · "months the red bike was photographed at home"
  3. **THE MORNING AFTER** (dark green fill, white text) · **£6,458.99** · "3 items · 7 proof files, all unchanged since inventory day · letter ready"
- **Trust ribbon** (y 272–292 pt, light green, 9 pt): "✓ Nothing leaves your NAS · ✓ Originals never moved · ✓ You approve every write · ✓ Quotes your policy, never advises"
- **Drop the flow diagram**, which Q4 already covers. That frees about 120 pt, so the Q1–Q5 body can go from 10 to 10.5 pt.
- **Q4, second Skill line:** "Last night, 18:00 to 08:00? 3 items, £6,458.99. 7 proof files, all unchanged. Ready to build: 12 quick approvals."

Re-count words after the Q4 edit.

**Second priority (thumbnail):** change the subline to "After a burglary or fire: owned, paid for and seen at home, from photos already on your NAS." Change the card row to "! 2 over limit". Drop "at home · 11 Oct".
