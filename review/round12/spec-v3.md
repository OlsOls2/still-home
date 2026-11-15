# Still Home v3.0.0: shared spec (round 12). Every worker follows this exactly.

Inputs: council reports in review/round11/ (judges.md, uiux.md, users.md, research.md, video.md).
Official rules: https://ugreenhackathon.devpost.com/rules. Four equal criteria: User Value, Innovation & Differentiation, Technical Quality, AI NAS Fit & Validation. Ties go to User Value. Prizes are overall (Gold $20k, Silver $10k, Bronze $6k) plus 2 × Most Creative ($5k, top Innovation). Deadline 2026-11-16 07:45 GMT.

## Why we are changing
- All three judges: the engine is strong, but the entry leads with the wrong moment. A burglary claim happens about once a decade, so User Value is the lowest score, and User Value breaks ties.
- Room Recall is unique among 25 rival claim/inventory entries. One rival is literally titled "Home Inventory Claim Pack".
- No gallery image shows the chat. The real burglary journey is about 11 replies plus 4 approvals, while the PDF implies 1 exchange.
- It reads UK-only and gives no reason to come back.

## New positioning (use these words)
- Devpost title: **Still Home: Room Recall and Claim Proof on your NAS**. The Skill folder and slug stay `home-inventory-claim-pack`. The Skill display name is "Still Home".
- Tagline (Devpost, ≤200 chars): "If your home burned tonight, what could you prove? Still Home answers from the photos and receipts already on your NAS, recalls what was in each room, and builds the claim pack."
- Hero question: **"If your home burned tonight, what could you prove?"**
- Order of value:
  1. **Tonight Check** (day one, useful with no disaster).
  2. **Room Recall** (after a loss, from everyday photos, no setup).
  3. **Claim pack** (the safety net).
- Policy limits and renewal stay as supporting features.
- Works for owners and renters, UK and US (£ or $, "excess" or "deductible", "contents" or "personal property"; the US wording already exists in conversation.md). Examples use the UK synthetic library.

## Feature changes (Skill)
1. **Probe (first run, reads only, about 5 calls):** before anything else, the Skill silently runs the 5 "first hour" checks:
   - photo-search value format
   - meta GPS field names
   - scene search returns
   - document-write approval granularity, inferred from the first write
   - create-album `ocr-contains`

   It picks fallbacks per result and records them in the inventory record's `capabilities` section. The user only sees one line: "Checked what this NAS supports (5 checks)." Pending NAS validation.
2. **First proof in about 60 seconds (no writes):** the first question is "What's the one thing you'd hate most to lose?" The Skill finds it, then shows:
   - the seen-at-home strip (laptop: 11 of 12 months, no April photo, last at home 2026-10-18)
   - the receipt (£2,199.00)
   - the limit check: over the £1,500 single-item limit, clause 4.2, not specified

   Then it offers the full sweep. "60 seconds" stays pending NAS validation, so say "first proof before any save" in docs.
3. **Tonight Check (renamed burglary drill, now the headline result of the sweep):**
   - "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items."
   - "2 items over your single-item limit and not specified (£4,598)."
   - "3 things to do this weekend:"
     - confirm the statement line for the 50mm f/1.8 prime lens (Proof Score 83% → 92%)
     - re-photograph the Diver's automatic wristwatch (last photo at home 2023-01-03)
     - save a receipt or statement for the Hybrid bike
   - Proof Score 83%.
4. **Room Recall walk-through:** after a fire or flood, the Skill goes room by room ("Next room?") and ends with a total: "Across 1 room: 3 items on your list, 2 you never listed (Soundbar, Stand mixer), 1 unsure." It works with no prior inventory (no setup). Nothing is added without the user's tick. Fixture numbers are unchanged: 4 photos checked; on the list 55in TV, Handheld games console, Electric guitar; never listed Soundbar (seen 2025-12-25 to 2026-07-19) and Stand mixer (2026-05-17); 1 unsure.
5. **Burglary fast lane:** 4 user replies and 4 approvals to a Quick pack:
   - reply 1: what happened and when
   - reply 2: confirm the 3 items
   - reply 3: crime reference, or "later"
   - reply 4: "yes, save"

   The fingerprint check runs during the save. Room Recall, the policy offer and camera events come after the pack, as offers. Honest count: 4 replies + 4 approvals (5 if the letter draft asks).
6. **Proof Check (come back monthly):** "What changed since my last check?" reports only the deltas: new purchases to photograph, items gone 12 months without a photo, and the Proof Score change. If UGOS can schedule a Skill, the Skill offers a monthly run (pending NAS validation). Otherwise the user asks.
7. **Homes:** an optional home label (for example "Flat", "Mum's house"), so one NAS can hold several inventory folders under `Still Home/<label>/`. The default is a single home with no label asked. Renters: the move-in/move-out condition record is listed as **deferred**. Do not build it.
8. **Plain words:**
   - "fingerprint" becomes "a file fingerprint (SHA-256) that shows the file hasn't changed"
   - "approval" becomes "save prompt" in user-facing copy
   - say where the inventory survives: "keep a copy off the NAS (USB or cloud) so it survives a fire; Still Home reminds you after each save"
9. **Model:** "Uses the NAS assistant's selected model; a local model keeps photos on the NAS."
10. **SKILL.md ≤3,000 words.** Move detail into references. The checker must report 0/0/0.

## Honesty rules
- No runtime results are claimed; everything that runs on a NAS is "pending NAS validation".
- All images are mock-ups on synthetic data, labelled as such. Synthetic persona: **"Sam"**, never "my laptop".
- Keep every number exactly as in headline-numbers.json.
- No UGREEN logos or trademarks in images.
- No date after 2026-11-16 except test-data notify-by dates.
- Never claim a fingerprint on the user's own NAS proves anything to an insurer by itself. It shows the file is unchanged since the inventory date. Encourage an off-NAS copy.
