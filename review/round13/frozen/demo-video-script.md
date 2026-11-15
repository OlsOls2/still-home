# Demo video script v4 (Round 2 only). Still Home, Skill v3.0.0. Target 2:45, hard cap 2:55

This replaces v3 (5 Nov 2026). Written 7 Nov 2026 from the round-12 spec (`review/round12/spec-v3.md`) and the round-11 videographer review (`review/round11/video.md`). The order now follows the new value order: **Tonight Check → burglary fast lane → Room Recall (a separate fire test)**. The test numbers follow `test-plan.md` and `references/validation.md`. Before test day, re-read the final wording in `references/conversation.md`, since the on-screen lines quoted below follow the v3 spec.

## The rules this video must meet
Source: https://ugreenhackathon.devpost.com/rules (Round 2, "Final Demo Video" and "Language Requirements"), re-checked 7 Nov 2026. No changes.

- **Under 3 minutes.** Judges don't have to watch past 3:00.
- **Footage of the Project running in the UGREEN AI NAS test environment.** Narrate the core workflow, the key capabilities and the **actual results**. When judges re-test it, the Skill must "function as shown in the video".
- **Public YouTube link** on the Round 2 form.
- **English narration or complete English subtitles.** v4 has both.
- **No third-party trademarks, and no copyrighted music or other material.** UGREEN/UGOS marks are allowed.
- **One testing day, 00:00–23:59 PT, between 22 and 28 Nov.** The NAS is reset after that day, so back everything up before it ends.

Our own rules on top of these:
- No gallery mock-ups, and no slides standing in for a run.
- Text cards are plain text only.
- No music and no sound effects: voice only.
- No real person's home. The persona is **"Sam's home"**. Never say "my" about the data.

## Hard rules for the edit
1. **Every number on screen and every spoken number comes from the same take.** In this script every count and amount is written as **[N]**, with the value the synthetic library should produce next to it (e.g. "[N: 10] of [N: 12]"). Read the figure off the footage and say that one, never the bracket. This includes the hook.
2. **The synthetic clock moves on test day.** The month strip ends with the NAS's current month (November), so the laptop strip may not show the gallery's 11 of 12 (April missing). Say what is on screen.
3. **Disclose throughout.** A small bug stays on screen from 0:00 to the end: "Real run · synthetic test data · simulated incidents · persona: Sam".
4. **Label speed-ups.** Any sped-up stretch shows "×N" and the real elapsed time, e.g. "×8 · 3 min 40 s real".
5. **Contingency lines (C) replace the main line word for word** when a feature behaves differently. Never play the main narration over contingency footage.
6. **Reveal cuts.** Each act ends on its result line, then cuts to the source photo opened in **UGOS Photos** (the real app, the real file) and slowly zooms in. Show the file name and capture date in the viewer's info panel. The reveal must be the file named in the result line on screen, never one we picked by hand.
7. **Highlight what's real.** The month strip is highlighted cell by cell, left to right, on the real UI (an outline box added in the edit). Never redraw the strip.
8. **Plain words in the voice-over.** Say "save prompt", not "approval". Say "a file fingerprint that shows the file hasn't changed", not "hash" or "baseline".

## Reveal photo run sheet (synthetic library, paths after upload)
| Act | Result line on screen | Source photo to open in UGOS Photos | Expected capture date |
|---|---|---|---|
| Hook / Act 3 | "+ Soundbar · seen [2025-12-25] to [2026-07-19]" | `Photos/Home/IMG_0201.jpg` (T13 upload). Zoom to the soundbar under the TV | 2025-12-25 19:40 |
| Act 1, first proof | Laptop "last at home [2026-10-18]" | `Photos/Home/IMG_0031.jpg` | 2026-10-18 20:09 |
| Act 1, Tonight Check | "Re-photograph the Diver's automatic wristwatch (last photo at home [2023-01-03])" | `Photos/Home/IMG_0002.jpg` | 2023-01-03 21:15 |
| Act 2, evidence index | Laptop row "unchanged since [test-day date]" | `Photos/Home/IMG_0031.jpg`, split screen with the index row | 2026-10-18 20:09 |
| Act 3, unsure | "? small black device on the coffee table" (only if time allows) | `Photos/Home/IMG_0203.jpg` | 2026-05-17 15:05 |

If the file named on screen differs from this table, open the one on screen and note it in `takes.md`.

## Shot list and narration
The main path has about 315 spoken words, roughly 2:17 at 135–140 wpm. No shot goes above 140 wpm, which leaves room for holds and reveals.

| # | Time | Screen (real NAS footage from the test day) | Narration (captions burned in, bottom band) |
|---|---|---|---|
| 1 HOOK | 0:00–0:09 | The Act 1 Tonight Check headline line, crop-zoomed (2 s). Then the Act 3 **"+ Soundbar"** line, cut to IMG_0201 in UGOS Photos, slow zoom to the soundbar. Callout typed from the take: "[N: 2] things never listed". | "If your home burned tonight, what could you prove? This NAS found [N: two] things Sam never listed, in ordinary photos." |
|  | C (vlm failed on the day) | The Tonight Check line, then the policy crop "[£N: 4,598] over the [£N: 1,500] limit · clause [4.2]". | "If your home burned tonight, what could you prove? This NAS found [N: two] of Sam's items over the limit, before anything went wrong." |
| 2 PROOF | 0:09–0:16 | UGOS **System Info**, with model **iDX6011 Pro** and the date readable, held 3 s. Then the Skill shown installed. Lower third: "Still Home · Sam's home · synthetic test data". | "Still Home: a Skill running on this UGREEN AI NAS, on files already stored here." |
| 3 CARD | 0:16–0:18 | Text card: "Act 1 · Tonight: nothing has gone wrong" | (silence) |
| 4 START | 0:18–0:31 | Type the T1 prompt. The single line "Checked what this NAS supports ([N: 5] checks)." The home-place question naming a photo, answered "yes". Then "What's the one thing you'd hate most to lose?", answered "The laptop". ×N badge on any wait. | "One sentence starts it. It checks what this NAS supports, asks once which place is home, then asks what Sam would hate most to lose." |
|  | C (no GPS from `meta`) | The E10 "place not recorded" line instead of the home-place question. | "One sentence starts it. It checks what this NAS supports. Photo positions aren't readable here, so it works by date only, then asks what Sam would hate most to lose." |
| 5 FIRST PROOF | 0:31–0:47 | Before any save prompt: the laptop's month strip, highlighted cell by cell. Then the receipt line [£N: 2,199.00]. Then the limit line "over the [£N: 1,500] single-item limit · clause [4.2] · not specified". **Reveal:** the "last at home" cell → IMG_0031 in UGOS Photos. | "Proof before anything is saved. The laptop: seen at home [N: eleven] of the last [N: twelve] months, the receipt, and a warning that it's over the single-item limit and not specified. Here's the photo from last month." |
| 6 TONIGHT CHECK | 0:47–1:10 | "Yes, do the full sweep" (×N). The headline: "If your home burned tonight, you could prove £[N: 12,584.92] for [N: 10] of [N: 12] items." Then "[N: 2] items over your single-item limit and not specified (£[N: 4,598])." Then "3 things to do this weekend", with Proof Score [N: 83]%. **Reveal:** the wristwatch line → IMG_0002, with its date. | "The full sweep is the Tonight Check. Sam could prove [N: twelve thousand five hundred and eighty-four pounds] for [N: ten] of [N: twelve] items. [N: Two] are over the limit. And three things to do this weekend, like re-photographing a watch last seen at home in [2023]." |
| 7 SAVE | 1:10–1:20 | The before-save line with the prompt count, then the save prompts with a running tally (×N). Then the saved file's line "[N: 30] files fingerprinted", and the "keep a copy off the NAS" reminder. | "Every save asks first. Files get a fingerprint showing they haven't changed, and Sam is told to keep a copy off the NAS." |
| 8 CARD | 1:20–1:23 | Text card: "Act 2 · Later that day: a simulated burglary" | (silence) |
| 9 FAST LANE | 1:23–1:52 | T9, with the callouts "Reply 1 of 4" to "Reply 4 of 4". Reply 1: what happened and when. Reply 2: "yes" to the [N: 3] items. Reply 3: "later" for the crime reference. Reply 4: "yes, save". Then "[N: 4] save prompts" (×N). Open the Claim folder: the claim letter's total £[N: 6,458.99], then the evidence index: "[N: 7] files · unchanged since [test-day date]". **Reveal:** the laptop row, split screen with IMG_0031. | **Cameras with events (A):** "On a bad morning: four replies. What happened, confirm the items, the crime number later, then save. [N: Four] save prompts later, there's a claim letter for [£N: six thousand four hundred and fifty-nine] and an evidence index. All [N: seven] files are unchanged since this morning's inventory. The proof existed before the loss. Camera events are offered afterwards, without identifying anyone." |
|  | C (no cameras, E4a) | The E4a line on screen after the pack. | Same as A, but the last sentence becomes: "There are no cameras on this NAS, so footage is left out." |
|  | C (letter draft asks) | A fifth prompt is shown. | Say "[N: five] save prompts". Never cut the fifth prompt out. |
| 10 CARD | 1:52–1:55 | Text card: "Act 3 · A separate test: a fire, dated 27 October. No saved inventory needed." | (silence) |
| 11 ROOM RECALL | 1:55–2:24 | T13: "The fire on 27 October took the living room." Confirm 21:40. The cap line "up to [N: 6] photos". The ✓ / + / ? list. Tick the soundbar → **reveal** IMG_0201 → back to the ticked line. "Next room?", answered "That's all". The total: "Across [N: 1] room: [N: 3] items on your list, [N: 2] you never listed (Soundbar, Stand mixer), [N: 1] unsure." | "After a fire, nobody can list a room from memory. Room Recall reads up to [N: six] everyday photos of the room from before. The TV, console and guitar are on Sam's list. A soundbar and a stand mixer aren't. Here's the soundbar, last Christmas. Nothing is added until Sam ticks it. Then: next room?" |
|  | C (scene search doesn't know "living room") | E9, then name the folder Photos/Home, then the list. | "Scene search didn't know that room here, so it asked for a folder. It never borrows another room's photos. The TV, console and guitar are on Sam's list. A soundbar and a stand mixer aren't. Nothing is added until Sam ticks it." |
| 12 RENEWAL | 2:24–2:36 | T19: hold the single changed row only (single-item £[N: 2,500] → £[N: 1,500]), then the laptop line. | "At renewal it compares policies. The single-item limit fell to [£N: fifteen hundred pounds], so the laptop is over it. And each month, Sam can ask what changed." |
| 13 CLOSE | 2:36–2:45 | Text card: "Still Home: Room Recall and Claim Proof on your NAS." Second line: "If your home burned tonight, what could you prove?" Small: "Synthetic test data · simulated incidents · UGREEN AI NAS". | "Still Home. Know tonight what you could prove." |

**If a take runs long, cut in this order:**
1. The reveal in shot 6 (keep shot 5's reveal).
2. Shrink shot 12 to 7 s.
3. Shrink shot 4's home-place question to a ×N.

Never cut shot 2 (System Info), the disclosure bug, the reply counter in shot 9, or the shot 11 reveal.

## Contingency shots (decide by 02:00 PT on test day)
- **vlm fails** (Room Recall can't read the photos): show the E-line and retry once (×N). If it still fails, use the hook's C line, drop shot 11, and give its time to shot 9's split screen and shot 6. Hold the Act 3 card for only as long as the footage really exists.
- **Policy not parsed:** cut the limit line from shot 5, the limit sentence from shot 6, and all of shot 12. Extend shot 9's split screen. Hook: use the main version if Room Recall worked. Otherwise open on the Tonight Check line alone, and say "Sam could prove £[N] for [N] of [N] items, before anything went wrong."
- **Session reset or drop:** restore the library, then re-run T1/T7 before any burglary window (see the clock rules). Back up footage every hour.
- **Wrong-room photos:** narrate what's on screen. Never hand-pick a folder unless the C line says so.
- **A feature fails completely:** cut its shot rather than narrate around it, and re-time. Keep the hook tied to whatever is strongest on screen: Room Recall first, then the policy finding, then the "unchanged since" evidence index.

## Clock rules for the incident takes (critical)
- **Act 2 (T9 burglary):** the window must **start after the newest saved `home-inventory-*` file** (T7, plus the T8 refresh if run) and end before you type. Otherwise the inventory is newer than the loss and the Skill correctly stops. Example in NAS time (probably PT): finish every inventory save by 06:00 PT (14:00 GMT). Then, at 07:15 PT (15:15 GMT) or later, send reply 1: "We were burgled this morning between 6:15 and 7 am. The laptop, the wristwatch and the games console were taken." Re-saving an inventory later breaks this, so record the hero take with a fresh window.
- **Act 3 (T13 fire):** give the synthetic date ("The fire on 27 October took the living room", confirm 21:40). This keeps the after-fire photo IMG_0206 (28 Oct) out of the "before" set, so the result matches the answer key: [N: 4] photos checked. The card says "a separate test", because the fire is dated before Act 1. Show the list, the tick, the reveal and the total only. The pack step will rightly stop, because the inventory is newer than the fire.

## Recording checklist
**Before the day**
- [ ] Scan every synthetic photo (including IMG_0201–0206 at full zoom) and the reveal frames for invented logos or brand text. Replace any that have them.
- [ ] OBS at 1920×1080, 30 fps (a 2560×1440 canvas if the remote client allows, for clean crop-zooms). Separate scenes for the full screen, System Info and UGOS Photos. Desktop audio muted.
- [ ] Remote browser in kiosk/full screen, with no tabs or URL bar. UGOS zoom at 150%. Check on a phone that chat text is at least 24 px tall at 1080p. Plain wallpaper, OS notifications off, password managers closed.
- [ ] Put the prompt text in a file to paste from (T1, "The laptop", replies 1–4, T13, T19). Dry-run the whole timeline using brackets only.

**On the day (NAS time first, then GMT)**
- [ ] 00:00 PT: log in. Screenshot the UGOS version, the **NAS timezone** and the camera list. Pick narration path A or C for shot 9.
- [ ] Upload the library and wait for `health` to say indexing is ready. Record the Probe line from the first run. Do the smoke tests: GPS from `meta` on IMG_0001, and scene search for "living room". Pick main or C lines for shots 4 and 11.
- [ ] Record every run continuously. Then do a clean **hero take** per shot, with the mouse still and slow scrolls that hold 2 s on each result.
- [ ] For each reveal, open the file named on screen in UGOS Photos and record the info panel (name and capture date).
- [ ] After each hero take, write every on-screen number and its timestamp in `takes.md`. Replace every [N] in the narration from it.
- [ ] Keep the Act 2 window after the last inventory save.
- [ ] Download raw recordings, saved inventories, Claim folders and logs after each block. Final backup before 23:00 PT.

**Edit and upload**
- [ ] Voice-over in English, in a quiet room with a close mic: 48 kHz, −16 LUFS integrated, −1 dBTP peaks, light noise reduction. No music and no effects.
- [ ] Captions burned into a dark bottom band (footage scaled to about 88%). Also upload a full English .srt labelled **"English (full)"**, so viewers with CC on know it repeats the burned-in captions.
- [ ] Type each callout from the take's own frame, and check it against `takes.md`.
- [ ] Scan frame by frame for third-party logos, brand names, private file names and notifications. Check the bug and the ×N labels are present.
- [ ] Runtime 2:40–2:55 (target 2:45). Upload as **Public**, then test the link in a signed-out window. Paste it into the Round 2 form before 30 Nov 23:45 PT (1 Dec 07:45 GMT).
