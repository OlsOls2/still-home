# Demo video script v2.1 (Round 2 only). Skill v2.1.0. Target 2:50, hard cap under 3:00

Updated 4 Nov 2026 for v2.1.0: photographed-at-home timeline, Room Recall, Renewal Watch, limits quoted from your own policy, burglary pack re-checked against the inventory. Test numbers follow `test-plan.md` (T1–T22).

Rules this has to meet (https://ugreenhackathon.devpost.com/rules, Round 2 Final Demo Video):
- **Under 3:00.** Judges don't have to watch past that.
- **Footage of the Skill running in the UGREEN AI NAS test environment only**, with narration on the core workflow, key capabilities and **actual results**. No mock-ups, no gallery images and no slides standing in for a run. Title cards are plain text only.
- **Public YouTube**, English narration or full English subtitles.
- **No third-party trademarks**, and no copyrighted music or other material. Use only the synthetic library: invented shops (Northgate Electronics, Lensbury Camera Centre and so on), unbranded products, and generic words such as "laptop", "mirrorless camera", "wristwatch", "hybrid bike", "soundbar", "stand mixer". No phone, browser, chat-app or OS logos other than UGREEN/UGOS. Go full screen to hide the browser chrome, and turn off notifications. **No music**: your own voice only. UGREEN marks are allowed.
- One testing day (00:00 to 23:59 PT). Record every take that day and keep the raw files.

**Numbers rule:** say only what the recorded run shows. The bracketed values below are what the synthetic library should produce (`synthetic-library/headline-numbers.json`). If the run shows something different, say the real figure, or fix and re-record. Never read the expected figure over footage that shows another one. If a feature doesn't work on the NAS (for example `meta` returns no GPS, or scene search doesn't know "living room"), show what it actually did (the E9/E10 fallback) or cut the segment. Don't narrate a result that isn't on screen.

| Time | Screen (real NAS footage) | Voice-over (captions on) |
|---|---|---|
| 0:00–0:08 | Plain text card, white on dark green: "Did you own it? What did it cost? Was it still at home?" | "After a burglary or a fire, the insurer asks three things. Receipts answer two of them. Your photos can answer the third." |
| 0:08–0:16 | UGOS desktop. **Hold on System Info showing the iDX6011 Pro and the date.** Lower third: "Live on UGREEN AI NAS iDX6011 Pro, test environment". Skill shown installed. | "This is Home Inventory Claim Pack, running on a UGREEN AI NAS, using photos and documents already on this box." |
| 0:16–0:30 | Assistant chat (T1). Type: "Make a list of my valuables for insurance. Receipts are in Documents/Receipts." Progress lines, then the one-time question: "Most of your item photos were taken in one place, for example [photo name]. Is that your home?" Badge: "sped up ×N". | "One sentence. It asks me once which place is home, naming a photo, never a map position, and it doesn't keep the positions." |
| 0:30–0:44 | The guitar receipt photo IMG_0021 (meaningless file name) beside its inventory row, then the lens row "? Check" with the bank statement line. | "It found this receipt by reading the text in the photo. The lens has no receipt, so it offers a bank statement line and waits for me to confirm it." |
| 0:44–1:00 | Saved summary: items, Proof Score, burglary drill. Then the policy lines with "!" and clause numbers. | "[12] items, [10] with both proofs, [£12,584.92]. With my policy it quotes the limits back: the laptop and camera are over the [£1,500] single-item limit and not specified, [£4,598] of kit. I found that before anything went wrong. It quotes the clause and gives no advice." |
| 1:00–1:16 | T16–T18 run on Photos/Timeline: the "Seen at home" strips. Zoom on the red bike strip, then the grey bike on the re-photograph list. | "Each item gets a month-by-month strip of photos taken at home. The red bike: seen at home in [11 of the last 12] months. The grey bike hasn't been photographed at home since [June 2025], so it tells me to re-photograph it." |
| 1:16–1:26 | T7: before-save message announcing the prompt count, then the approval prompts with the running tally. The integrity baseline table in the saved file. | "Nothing is written until I approve, and it tells me how many approvals first. On save it fingerprints every proof file: [30] of them." |
| 1:26–1:30 | Text card: "Later: a burglary" | (beat) |
| 1:30–1:54 | T9: "We were burgled last night. The laptop, the wristwatch and the games console were taken." It confirms "18:00 to 08:00", lists cameras with no names, announces [7] files and [12] approvals. Then the Claim folder: 01-claim-letter summary box, 02-evidence-index with "unchanged since [inventory date]". | "It checks the time window, reads the camera events without identifying anyone, and says up front: [7] files, [12] approvals. Every file is unchanged since the day I saved my inventory, so the proof was made before the loss, not after it." |
| 1:54–2:18 | T13: "The fire took the living room." Accept Room Recall. The cap line ("up to 6 photos"), then the ✓ / + / ? list. Tick the soundbar. | "Room Recall reads up to 6 of my ordinary photos of that room from the year before. TV, console and guitar are on my list. But it spots a soundbar and a stand mixer I never listed. A photo with a person is used only for dates, photos away from home or after the fire aren't used, and nothing is added until I tick it." |
| 2:18–2:36 | T19: "Compare my new policy with last year's." The "What changed" table, then the inventory lines. | "Renewal Watch compares this year's policy with last year's. The single-item limit dropped from [£2,500] to [£1,500], so my laptop and camera are now over it. It confirms the renewal date and suggests a refresh the week before." |
| 2:36–2:48 | Closing text card: "Home Inventory Claim Pack. Prove what you owned, what it cost and that it was still at home." UGREEN AI NAS. | "Proof ready before you need it. Home Inventory Claim Pack." |

Spoken words are about 350: roughly 2:20 of speech at a calm pace, leaving room for pauses on screen inside 2:48. If a take runs long, cut the 0:30–0:44 receipt segment first.

## Shot list for testing day

- System Info screen.
- T1 inventory run: home-place question, progress lines, draft review, summary and policy lines.
- T7 approval prompts and the saved file.
- T16–T18 timeline run on Photos/Timeline.
- T9 burglary run: window, cameras, prompt count, pack folder, letter and evidence index.
- T13 Room Recall run, including the tick.
- T19 Renewal Watch run.
- Spare B-roll: T11 flood (damage photos and extra costs) and one failure state, such as T21 (an approval declined) or T15 (no photos, asks for a folder).

Record at 1080p, full screen, with notifications off.

## Checks before upload

- Runtime under 3:00 (aim for 2:50).
- Every spoken number matches the footage.
- Every shot is a real NAS run from the testing day. No mock-up images.
- No third-party logo, brand, product name or music anywhere, including file names, browser tabs and desktop wallpaper.
- English captions are burned in or uploaded as a full subtitle track.
- The video is set to Public on YouTube, and the link is pasted into the Round 2 form.
