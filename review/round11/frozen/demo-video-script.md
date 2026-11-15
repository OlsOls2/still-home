# Demo video script v3 (Round 2 only). Skill v2.3.0. Target 2:46, hard cap 2:55

Replaces v2.1 (4 Nov 2026). Written 5 Nov 2026 after the round-5 videographer review (`video.md`). Test numbers follow `test-plan.md` and `references/validation.md` (T1–T22).

## The rules this video must meet
Source: re-checked 5 Nov 2026 at https://ugreenhackathon.devpost.com/rules (Round 2, "Final Demo Video" and "Language Requirements").
- **Under 3 minutes.** Judges don't have to watch past 3:00.
- **Footage of the Project running in the UGREEN AI NAS test environment**, with narration on the core workflow, key capabilities and **actual results**. The Skill must also "function as shown in the video" when judges re-test it.
- **Public YouTube** link on the Round 2 form. **English narration or complete English subtitles.** v3 has both.
- **No third-party trademarks, and no copyrighted music or other material.** UGREEN/UGOS marks are allowed.
- **One testing day, 00:00–23:59 PT, between 22 and 28 Nov.** The NAS is reset after that day. Back everything up before it ends.

Our own rules on top of these: no gallery mock-ups and no slides standing in for a run. Text cards are plain text only. No music: voice only.

## Hard rules for the edit
1. **Every number on screen and every number spoken comes from the same take.** Values in [brackets] are what the synthetic library should produce. Read the figure in the footage, never the bracket.
2. **The synthetic clock moves on test day.** The month strip ends with the NAS's current month (November), so the laptop strip may not match the gallery's 11 of 12 (April missing). Read what is on screen.
3. **Disclose throughout.** A small persistent bug reading "Real run · synthetic test data · simulated incidents" from 0:00 to the end.
4. **Speed-ups get labels.** Any sped-up stretch shows "×N" and the real elapsed time, e.g. "×8 · 3 min 40 s real".
5. **Contingency lines (C) replace the main line word for word** when the feature behaves differently. Never narrate the main line over contingency footage.

## Shot list and narration
Spoken words (main path): about 335, roughly 2:20 at 135–140 wpm; no shot above 140 wpm, leaving space for holds.

| # | Time | Screen (real NAS footage from the test day) | Narration (captions burned in, bottom band) |
|---|---|---|---|
| 1 HOOK | 0:00–0:10 | Cold open from the T13 hero take: the Room Recall result, crop-zoomed to the two **"+ Seen in your photos, not on your inventory"** lines (soundbar, stand mixer). The cursor ticks the soundbar. Bug shown. Callout: "2 items I never listed". | "After a fire, insurers want a list of everything in the room. My NAS found two things I never listed, in ordinary photos." |
| 2 PROOF | 0:10–0:18 | UGOS **System Info**, model **iDX6011 Pro** and the date readable, held 3 s. Then the Skill shown installed. Lower third: "Still Home: Home Inventory Claim Pack · live on UGREEN AI NAS". | "Still Home, the Home Inventory Claim Pack: a Skill running on this UGREEN AI NAS, on files already stored here." |
| 3 START | 0:18–0:32 | T1: type "Make a list of my valuables for insurance. Receipts are in Documents/Receipts." Progress lines (×N badge). The home-place question naming a photo, then answer "yes". | "One sentence starts it. It asks me once which place is home, by naming a photo, never a map. Positions are compared, then thrown away." |
|  | C (no GPS from `meta`) | E10 message: "place not recorded". | "Photo positions aren't readable on this NAS, so it says so and works by camera date only." |
| 4 PROOF FINDING | 0:32–0:46 | Crop to the guitar row matched to IMG_0021. Then the lens row "? Check" with its bank statement line, and type "confirm". | "It read the guitar receipt from the text in a photo with a meaningless name. The lens has no receipt, so it offers a bank statement line and waits for me." |
| 5 POLICY | 0:46–1:04 | The summary block (callout: "[12] items · [10] with both proofs · [£12,584.92]"). Then the policy lines with clause numbers, crop-zoomed to the laptop and camera "over the single-item limit, not named as specified" (callout: "[£4,598] of kit over the [£1,500] limit · clause [4.2]"). | "Twelve items, ten with both proofs. Then it reads my policy and quotes the limits back with clause numbers. My laptop and camera are over the single-item limit, and not specified. I found that before anything went wrong." |
| 6 SAVE | 1:04–1:16 | T7: the before-save message listing each approval and the count, the approval prompts with a running tally (×N), then the baseline table in the saved file (callout: "[30] files fingerprinted"). | "Nothing is written until I approve, and it tells me how many approvals first. When it saves, it fingerprints every proof file: thirty of them." |
| 7 STILL AT HOME | 1:16–1:32 | T16–T18 inventory of Photos/Timeline: the month strips. Zoom on the laptop strip (the item stolen in shot 9), then the grey bike on the re-photograph list. | "Each item gets a month strip of photos taken at home. My laptop: [eleven] of the last twelve months, all but April. The grey bike: not seen since June 2025, so re-photograph it." |
|  | C (no GPS) | Strips marked "?" or by date. | "Without positions it counts photos by month and never claims 'at home'. The grey bike's last photo is June 2025, so it asks for a new one." |
| 8 CARD | 1:32–1:35 | Plain text card: "Later the same day: a simulated burglary" | (silence) |
| 9 BURGLARY | 1:35–1:58 | T9: type the burglary prompt (see the timing rule below). Window confirmed. Then the camera result. The fingerprint check is answered. "Quick pack · [4] approvals" announced (5 if the letter draft asks), then prompts (×N). Open Claim folder: 01-claim-letter summary box, then 02-evidence-index crop: "unchanged since [test-day date]". | **Cameras with events (A):** "It confirms the window and lists the camera events without identifying anyone. The default Quick pack copies nothing: four approvals. Its evidence index lists all seven files by original path, each unchanged since this morning's inventory. The proof existed before the loss." |
|  | C (no cameras, E4a) | E4a line on screen. | "It confirms the window, sees no cameras on this NAS and leaves footage out. The default Quick pack copies nothing: four approvals. Its evidence index lists all seven files by original path, each unchanged since this morning's inventory. The proof existed before the loss." |
| 10 ROOM RECALL | 1:58–2:22 | T13: "The fire on 27 October took the living room." Accept Room Recall. Cap line "up to 6 photos", then the ✓ / + / ? list with the exclusion lines. Tick the soundbar (the hook footage, now in context). | "Room Recall reads up to six of my everyday photos of that room from the year before. The TV, console and guitar are on my list. A soundbar and a stand mixer aren't. A photo with a person only dates things, a holiday photo isn't used, and nothing is added until I tick it." |
|  | C (scene search doesn't know "living room") | E9, then I name the folder Photos/Home, then the list. | "Scene search didn't know that room here, so it asked me for a folder. It never borrows another room's photos. The TV, console and guitar are on my list; a soundbar and a stand mixer aren't, and nothing is added until I tick it." |
| 11 RENEWAL | 2:22–2:38 | T19: "Compare my new policy with last year's." The "What changed" table, crop to the single-item row, then the two inventory lines. | "At renewal, it compares this year's policy with last year's. The single-item limit dropped from two thousand five hundred pounds to fifteen hundred, so my laptop and camera are now over it." |
| 12 CLOSE | 2:38–2:46 | Plain text card: "Still Home: Home Inventory Claim Pack. Owned. Paid for. Still at home." UGREEN AI NAS. | "Owned, paid for, still at home. Proof ready before you need it." |

**Cutting order if a take runs long:** first shot 4 (the receipt), then shrink shot 11 to 10 s. Never cut shot 2 (System Info) or the disclosure bug.

**If a whole feature fails on the day:** cut its shot entirely rather than narrate around it, re-time, and keep shot 1 tied to whichever result is strongest *on screen* (Room Recall first choice, then the policy limits finding, then the "unchanged since" evidence index).

## Clock rules for the incident takes (critical)
- **T9 burglary:** the window must **start after the newest saved `home-inventory-*` file** (T7, and the T8 refresh if run) and end before you type. Otherwise Step 9's baseline is newer than the loss, and the Skill correctly stops. Example in NAS time (probably PT): finish every inventory save by 06:00 PT (14:00 GMT), then at 07:15 PT or later (15:15 GMT or later) type: "We were burgled this morning between 6:15 and 7 am. The laptop, the wristwatch and the games console were taken." Re-saving an inventory later breaks this, so do the T9 hero take with a fresh window.
- **T13 fire:** give the synthetic date ("The fire on 27 October took the living room", confirm 21:40). This keeps the after-fire photo IMG_0206 (28 Oct) out of the "before" set, so the result matches the answer key: [4] photos checked. Show the list and the tick only. The pack step will rightly stop, because the inventory is newer than the fire.

## Recording checklist
**Before the day**
- [x] Done in v2.2.0: the r13 e-reader is now a generic "6-inch e-reader 16GB, frontlit" and the r07/r12 and r13 merchants have generic names ("TV and Audio Outlet", "Online Bookshop Direct"), because the earlier names belonged to real companies or trademarks. Bundles rebuilt.
- [ ] OBS: 1920×1080 at 30 fps (2560×1440 canvas if the remote client allows, for clean crop-zooms). Separate scenes for the full screen and System Info. Desktop audio muted.
- [ ] Remote browser in kiosk/full screen with no tabs or URL bar, UGOS zoom 150% (test it on a phone: chat text at least 24 px tall at 1080p). Plain wallpaper. OS notifications off. Close password managers.
- [ ] Prepare the prompt text file to paste. Run a dry run of the whole timeline from the gallery numbers, with brackets only.

**On the day (NAS time first, then GMT)**
- [ ] 00:00 PT: log in, screenshot UGOS version, **NAS timezone**, camera list. Pick narration path A or C for shot 9 now.
- [ ] Upload the library, wait for `health` to say indexing is ready, then do the smoke tests: GPS from `meta` on IMG_0001, and scene search for "living room". Pick the main or C lines for shots 3, 7 and 10.
- [ ] Record every run continuously. Then do a clean **hero take** per shot, with the mouse still and slow scrolls holding 2 s on each result.
- [ ] After each hero take, write down every on-screen number and its timestamp in `takes.md`.
- [ ] Keep the T9 window after the last inventory save (see above).
- [ ] Download raw recordings, saved inventories, Claim folders and logs after each block. Final backup before 23:00 PT.

**Edit and upload**
- [ ] VO in a quiet room with a close mic: 48 kHz, −16 LUFS integrated, −1 dBTP peaks, light noise reduction, no music or effects.
- [ ] Captions: burned into a dark bottom band (footage scaled to about 88%) **and** a full English .srt uploaded to YouTube.
- [ ] Callouts are typed from the take's own frame. Check each against `takes.md`.
- [ ] Frame-by-frame scan for logos, brand names, file names and notifications. The bug and ×N labels are present.
- [ ] Runtime 2:40–2:55. Upload as **Public**, then test the link in a signed-out window. Paste it into the Round 2 form before 30 Nov 23:45 PT (1 Dec 07:45 GMT).
