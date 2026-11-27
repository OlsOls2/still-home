# Judge B, Round 17: Still Home v3.2.0 (product and innovation lens)

Design only; no NAS results yet.

| Criterion | Score | Confidence |
|---|---|---|
| User Value | **7** | Medium |
| Innovation & Differentiation | **7** | Medium |
| Technical Quality | **6** | Low (nothing run on a NAS) |
| AI NAS Fit & Validation | **8** | Medium on fit, low on validation |

**Overall:** a strong finalist, borderline podium. It can reach Most Creative only if the NAS run shows the possession strip and the Room Recall "never listed" reveal live.

## User Value: 7
- **Strong:**
  - The problem is real and costly: insurers ask for proof of ownership and value.
  - "If your home burned tonight, what could you prove?" turns a chore into a day-one answer. You get provable £, items over the single-item limit and not specified, three weekend jobs, and a Proof Score that shows what each job adds.
  - Nothing is saved without a yes, and gaps are stated honestly.
- **Weak:**
  - It needs a library most people don't have: GPS-tagged photos of valuables, and receipts saved as PDFs. Most receipts live in email or Amazon, not on a NAS.
  - The first save takes 6 save prompts and a burglary pack 11. Heavy for a burglary morning.
  - The Proof Score (items with both proofs ÷ items) is a checklist count, not insight.

## Innovation & Differentiation: 7
- **Not differentiated:**
  - Finding "laptop" in photos with dates and a map (Google Photos and Apple Photos already do this).
  - Reading receipts (ChatGPT, Google Lens).
  - Room-by-room claim inventories: Encircle is exactly this, built for insurers. Sortly, Nest Egg and insurer apps already do AI item capture.
- **Genuinely new:**
  1. The inventory is built **retroactively** from photos already taken. Every competitor needs a new capture session.
  2. A **possession timeline**: "seen at home 11 of 12 months, last at home [date]". It joins photo location (EXIF) with a check that each photo shows the same object. No consumer tool shows this.
  3. **Room Recall**: it lists objects seen in the background of everyday photos as on your list, never listed or unsure, and adds nothing without a tick.
  4. Receipts are checked against the policy's quoted limits.
  5. A file fingerprint (SHA-256) taken before the loss and re-checked in the claim pack.
- The combination is novel; no single piece is. If the strip or Room Recall fails on the day, this falls to about 5.

## Technical Quality: 6
- **Good:**
  - Every delegation is written out in full, with apostrophes quoted safely.
  - File text is treated as data, and test T31 covers a prompt-injection attempt.
  - Hard caps, partial results when a cap is hit, reads retried but never writes, a save check after unclear writes, and `-2` on a folder name clash.
- **Risks:**
  - SKILL.md is 29 KB, with about 250 KB of dense, bracket-filled references, for a NAS model that may be small. The team's own v3.3.0 test found small models struggled to reach the headline.
  - Up to 30 delegations and 60 vision calls per run; time unknown (gate G1 allows a 30+ minute sweep).
  - The probe, content-ref and the save-prompt pattern are all unvalidated.
  - The "at home" cell is about 110 m, so in flats it can mean next door.

## AI NAS Fit & Validation: 8
- This is a natural NAS job: years of photos, receipts and policies already sit there. A cloud chat AI can't reach them; the local vs cloud privacy wording is honest.
- Seven CLIs and five experts each do real work.
- Validation is a plan, not evidence: the Results table is empty.

## Round 1 delivery
- Delivered: Tonight Check, first proof, Room Recall, the 4-reply fast lane, the same figures.
- **Mismatch:** the proposal promised "4 save prompts (5 if the letter draft asks)" for the burglary pack. v3.2.0 shows 11 (12), and only 4 with "links only". Judges will notice.

## Memorable to a tired judge
One through-line:
1. The laptop's 12-month strip with its one missing month.
2. The same fact in the claim letter: "Seen at home 11 of the 12 months before the loss".
3. The close: "The proof existed before the loss."

Add the soundbar Sam never listed. The rest is noise in a 3-minute video.

## Single highest-upside change
**Let Room Recall run before any loss, and offer it on the default path.** Today the most original feature needs the judge to act out a fire.
- Add a no-disaster trigger: "What's in my living room that I never listed?"
- Offer one room right after the Tonight Check: "found [2] things you never listed".

This puts the best Innovation evidence in every judge's first five minutes. Low risk: mostly a trigger and wording change.

## Urgent fixes
1. **Fix the save-prompt mismatch with Round 1.** Either make "links only" the default (4 prompts, as the proposal said) and offer copies as the option, or explain the 11 plainly in the docs and video.
2. **Add measured timings to quick-start.md** after the test day.
3. **Add a 3-line judge script** (prompts, replies, expected result) to quick-start.
4. If the strip renders badly in UGOS chat, use the words-only line and don't fight the layout live.
