# Round 12 · Copy and video script for v3.0.0 (7 Nov 2026)

Follows `review/round12/spec-v3.md`. Inputs: round11 `video.md`, `users.md`, `research.md`, and `repo/round2/synthetic-library/headline-numbers.json`. Every number used is taken unchanged from headline-numbers.json. The old versions are in `review/round12/backup/pre-v3.tgz` and `review/round11/frozen/`.

## Files written
| File | What changed |
|---|---|
| `out/about-short.md` | About 210 words of body text. Opens with "I build small web tools for a living." and then the hero question. The order is Tonight Check → Room Recall → Claim pack (4 replies, 4 save prompts) → limits/renewal → Proof Check. Covers owners and renters, UK and US. How I built it: Probe (5 checks), five UGOS agents, catalog 0/0/0, every save asks. The Testing line is a placeholder. The Limits line comes last. |
| `out/about.md` = `repo/proposal/devpost-about.md` (identical) | Full About (~1,560 words) rewritten to the v3 positioning, with the same placeholders. Uses the persona "Sam", plain words ("save prompt", "file fingerprint (SHA-256) that shows the file hasn't changed"), the model line, the off-NAS copy, and renter move-in/out marked as planned and not built. |
| `out/about.json` | A JSON string of about.md, same format as before. |
| `out/tagline.txt` (new) | The tagline, exactly as in the spec (177 characters). |
| `out/captions.txt` | Thumbnail plus 4 gallery captions for the new gallery plan, each 120–135 characters and ending "Synthetic data." |
| `repo/round2/demo-video-script.md` | v4 video script. |

## Placeholders Olly must fill in
- `## Why I care`: **[OLLY: 2–3 sentences in your own words…]**, in both about-short.md and about.md. Deliberately not written for him.
- Testing: "[N] of [N] perfect fixtures pass, [M] of [M] flawed caught ([K] checks)", in both files. Use the final counts from the scorer worker.

## Tagline
If your home burned tonight, what could you prove? Still Home answers from the photos and receipts already on your NAS, recalls what was in each room, and builds the claim pack.

## Captions (the file names are slots, so rename them to match the image worker's output)
- thumbnail.png: If your home burned tonight, what could you prove? Still Home answers from the photos and receipts on your NAS. Synthetic data. (127)
- gallery-1-tonight-check.png: Tonight Check, day one: Sam could prove £12,584.92 for 10 of 12 items, plus 3 things to do this weekend. Synthetic data. (120)
- gallery-2-room-recall.png: Room Recall after a fire, room by room: 3 items on Sam's list, 2 never listed (soundbar, stand mixer), 1 unsure. Synthetic data. (128)
- gallery-3-burglary-fast-lane.png: Burglary: 4 replies and 4 save prompts make a Quick pack for £6,458.99, with all 7 files unchanged since the inventory. Synthetic data. (135)
- gallery-4-seen-at-home-renewal.png: Laptop seen at home 11 of 12 months. At renewal the single-item limit fell from £2,500 to £1,500, so it's now over. Synthetic data. (131)

## Video script v4: summary
- **Three acts**, each opened by a text card:
  - Act 1 "Tonight: nothing has gone wrong": Probe line → "one thing you'd hate most to lose" → first proof → Tonight Check → save.
  - Act 2 "Later that day: a simulated burglary": a fast lane with an on-screen counter for the 4 replies, then 4 save prompts.
  - Act 3 "A separate test: a fire, dated 27 October. No saved inventory needed": the Room Recall walk-through. This fixes the backwards dates (video.md F1).
- **Persona** "Sam's home" throughout. The word "my" never appears.
- **Numbers.** Every number is written [N: expected value] and read off the take, including the hook.
- **Reveal cuts** from the result line to the source photo in UGOS Photos:
  - IMG_0201 for the soundbar
  - IMG_0031 for the laptop (first proof and evidence index)
  - IMG_0002 for the watch
  The run-sheet table gives the paths and capture dates.
- **Contingencies:** vlm failure, policy not parsed, session reset, wrong-room photos, and a whole feature failing (all from video.md), plus no-GPS, no-cameras and fifth-prompt lines.
- **Length:** 2:45 with about 317 spoken words. No shot is above 140 wpm.
- **Compliance:** English voice-over plus a burned-in caption band and a full .srt labelled "English (full)". No music. A frame scan for third-party marks, and a logo scan of the synthetic photos. The disclosure bug stays on from 0:00 to the end.

## Judgment calls and notes
- In about-short, the catalog result is spelled out as "0 errors, 0 warnings, 0 info". Those are the checker's three summary fields (`check-lib.mjs`).
- I left out the exact counts of references and actions (previously "twelve references", "33 actions"), because the skill worker is moving detail into references and adding probe.md. Restore them once they're final if wanted.
- The full About is longer (~1,560 words) than the rivals' 1,100–1,300. Trim it if the Devpost field or the reader's patience calls for it. about-short is the safer one to paste.
- The video's on-screen lines quote the spec wording. Re-check them against the final `references/conversation.md` before test day. The skill worker was editing the references during this run, in the new `repo/skill/` path.
- The test-plan T-numbers (T1, T7, T9, T13, T19) are kept from v2.3.0. Update them if the test plan is renumbered for Tonight Check, Proof Check or the Probe.
