# Demo video script v5 (Round 2 only). Still Home, Skill v3.1.0. Target 2:38, hard cap 2:55

Replaces v4.1 (7 Nov 2026), which is kept as `demo-video-script-v4.1.md`. Written 9 Nov 2026 from the round-14 videographer review (`review/round14/r14-video.md`, findings F1–F11, and its appendix shot list) and the v3.1.0 wording in `review/round14/impl-skill.md` ("What the PDF / About / video must now match"). Every quoted Skill line below was checked against `skill/home-inventory-claim-pack/references/conversation.md` (v3.1.0). Test-day values come from `synthetic-library/clock.py` (`--as-of`) and `headline-numbers.json`. Nothing here has run on a NAS yet.

**What changed from v4.1**
- **Shorter, with fewer beats.** 2 acts (Tonight Check, burglary fast lane) plus a short Room Recall act. The 3 text cards are gone (a corner act label replaces them), and so is the Renewal shot. Runtime goes from 2:45 to 2:38, which buys hold time (F1, F8).
- **Hook by 0:09.** It opens on a real photo and a real result line.
- **Proof it's real.** An early System Info shot, then the **AI model setting** shot, with a cloud-model narration variant that never says "nothing leaves" (F2). A File Manager split screen shows saves landing. A 15 s **scorecard** compares the scorer with the hidden answer key and shows any misses.
- **v3.1.0 wording.** Human dates in chat. The home question comes before the first proof. The probe line is "4 checks now, 1 more at your first save". The Tonight Check has the valuables line. The fast lane is "4 replies to a send-ready Quick pack", with "11 save prompts (1 folder + 7 copies + 3 documents; 4 with "links only")".
- **Test-day clock.** The library is built with `clock.py --as-of D`, so every historic date moves forward one month (F4). Incident times are absolute times in the NAS zone (F7). Room Recall no longer claims "no saved inventory needed" (F5).
- **Capture.** 2560×1440 or higher at 200% OS scaling (F10). Path C (no cameras) is the default (F6). The skill name is said as UGOS shows it (F9).

## The rules this video must meet
Source: https://ugreenhackathon.devpost.com/rules (Round 2, "Final Demo Video" and "Language Requirements"), as re-checked 7 Nov 2026 for v4.1. Re-check before the edit.
- **Under 3 minutes.** Judges don't have to watch past 3:00.
- **Footage of the Project running in the UGREEN AI NAS test environment.** It must show the core workflow, key capabilities and **actual results**. When judges re-test, the Skill must "function as shown in the video".
- **Public YouTube link.** English narration or complete English subtitles (we use both).
- **No third-party trademarks, copyrighted music or other material.** UGREEN/UGOS marks are allowed.
- **One testing day, 00:00–23:59 PT, between 22 and 28 Nov** (08:00 GMT on day D to 07:59 GMT on D+1). The NAS is reset afterwards.

Our own rules: no mock-ups or slides standing in for a run; no music or sound effects, voice only; persona "Sam's home", never "my".

## Hard rules for the edit
1. **Every number comes from the take.** Every count, amount and date is written **[N: expected]**. Read the figure off that take's footage, write it in `takes.md`, and say and caption that value, never the bracket. This includes the hook and the scorecard.
2. **The disclosure bug is always on.** Top-left, 0:00 to the end: **"Real run · synthetic test data · simulated incidents · persona: Sam"**. Top-right is the act label: "1 · Tonight", "2 · Burglary", "3 · Room Recall (separate fire test)".
3. **One hero line per beat.** Crop-zoom it so its text is at least 4% of frame height, outline it, and hold it at least 2.5 s. Everything else in the beat is a labelled ×N scroll.
4. **Label speed-ups.** Show "×N · [real elapsed] real", e.g. "×8 · 3 min 40 s real".
5. **Contingency (C) lines replace the main line word for word.** Never play main narration over contingency footage.
6. **Reveals.** Open the file named in the on-screen result line in **UGOS Photos**, with its info panel (name and capture date) visible. Never open a file we picked by hand.
7. **Plain words.** Say "save prompt", not "approval". Say "fingerprint that shows it hasn't changed", never "hash".
8. **Captions.** Burned into a dark bottom band, at most 2 lines and about 42 characters per line, timed to the voice. Also upload a full English .srt labelled "English (full)".

## Test-day clock and expected values
Build the upload library with `python3 generate.py --as-of D --zone <NAS zone>` (and the same flags for `make_photos.py`, `make_fixtures.py` and `score.py`, or set `STILLHOME_AS_OF`). All history then moves forward one month, so the 12-month counts are the same on any day from 22 to 28 Nov. Money never moves. The left column of the table is what v3.1.0 shows on the default (gallery) clock (impl-skill.md). The right column is what to expect on test day, for example D = Tue 24 Nov. Use the right column for dry runs. The screen always wins.

| Line | Default clock (PDF/About) | Test day (expect) |
|---|---|---|
| Probe | "Checked what this NAS supports: 4 checks now, 1 more at your first save." | same |
| Home question | "Most photos of your 14-inch laptop ([k] of [n]) were taken in one place, for example [photo] from [camera date]. Is that your home? yes / no / I'd rather not use places" | same, with dates moved forward one month |
| First proof, seen | "Seen at home: 11 of 12 months (Nov 2025 to Oct 2026), no photo in April 2026, last at home Sun 18 Oct" | "Seen at home: [N: 11] of 12 months ([Dec 2025] to [Nov 2026]), no photo in [May 2026], last at home [Wed 18 Nov]" |
| First proof, receipt | "Receipt: £2,199.00 · Northgate Electronics · 9 Mar 2024 · r01-northgate-2024-03-09.pdf" | "Receipt: £[N: 2,199.00] · Northgate Electronics · [9 Apr 2024] · [r01-northgate-2024-04-09.pdf]" |
| Limit | "Limit check: over your £1,500 single-item limit (clause 4.2), not specified on your policy." | same |
| Tonight Check | "Tonight Check · Fri 23 Oct" / "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items." / "2 items over your single-item limit and not specified (£4,598); your wristwatch is already specified." / "Your unspecified valuables total £5,626.99, above your £5,000 valuables limit (clause 4.4)." / "3 things to do this weekend:" / 1. lens statement line (Proof Score 83% → 92%), 2. "Re-photograph the Diver's automatic wristwatch (last photo at home 3 Jan 2023)", 3. bike receipt / "Proof Score 83%. This is how much proof you have, not a payout estimate." | Date [Tue 24 Nov]. Wristwatch "last photo at home [3 Feb 2023]". Money and percentages the same |
| Inventory save | "Save this inventory? Your NAS will show 1 folder + 1 tag + 1 tagging + 1 album + 1 document = 5 save prompts." (6 if the Receipts album is accepted) | same |
| Burglary window | "Window: Wed 28 Oct, 18:00 to Thu 29 Oct, 08:00 GMT" | "Window: [Tue 24 Nov], [14:00] to [14:45] [zone]" (the window you choose; see the clock rules) |
| Notify by | "Tell your insurer by Fri 27 Nov (clause 8.1)" | "by [Thu 24 Dec] (clause 8.1)" (window start + 30 days) |
| Quick pack | "Quick pack for £6,458.99: 01-claim-letter, 02-evidence-index, 03-incident-record, and copies of your 7 proof files in an evidence folder, ready to send." / "Your NAS will show 1 folder + 7 copies + 3 documents = 11 save prompts. … Or say "links only" for 4 save prompts and no copies." | same; folder `Claim-[2026-11-24]` |
| Pack saved | "7 of 7 files unchanged since 23 Oct" (file: "unchanged since 2026-10-23") | "[N: 7] of [N: 7] files unchanged since [24 Nov]; all [N: 7] copies match their originals." |
| Weakest proof | "That's the weakest proof in this claim, for your most valuable item here." | same |
| Room Recall | "I checked 4 photos…"; Soundbar first seen 25 Dec 2025, last seen 19 Jul 2026; Stand mixer 17 May 2026; "Across 1 room: 3 items on your list, 2 you never listed (Soundbar, Stand mixer), 1 unsure." / "Added with your tick: 1. Added without a tick: 0." | Soundbar [25 Jan 2026] to [19 Aug 2026]; Stand mixer [17 Jun 2026]; counts the same. Fire start [Mon 23 Nov, 21:40 GMT] |

## Reveal photo run sheet (test-day clock)
| Shot | Result line on screen | Open in UGOS Photos | Expected capture date |
|---|---|---|---|
| 1 Hook, 7 | "4. Soundbar (brand not visible) · first seen [25 Jan 2026], last seen [19 Aug 2026] · best photo IMG_0201.jpg" | `Photos/Home/IMG_0201.jpg` (from the `upload-for-T13/` re-upload) | [25 Jan 2026 19:40] |
| 3 First proof | "…last at home [Wed 18 Nov]" | `Photos/Home/IMG_0031.jpg` | [18 Nov 2026 20:09] |
| 7 (only if time) | Unsure line "· IMG_0203.jpg" | `Photos/Home/IMG_0203.jpg` | [17 Jun 2026 15:05] |

The soundbar is no longer "last Christmas" on the test-day clock, so the narration doesn't date it.

## Shot list and narration (main path: 293 words, 2:38)
Lines in "quotes" in the Screen column are the Skill's own v3.1.0 wording. The **bold** line is the beat's hero line.

| # | Time | Screen (real NAS footage from the test day) | Narration (captions burned in) |
|---|---|---|---|
| 1 HOOK | 0:00–0:09 | IMG_0201 open in UGOS Photos, slow push-in to the soundbar under the TV, info panel date visible (4 s). Hard cut to the Room Recall take, crop-zoomed: **"Seen in your photos, not on your inventory +"** with the Soundbar and Stand mixer rows (3 s), outlined. Callout typed from the take's total line: "[N: 2] you never listed". | "If your home burned tonight, what could you prove? This NAS found [N: two] things Sam never listed, in ordinary photos." |
|  | C (vlm failed; Act 3 dropped) | The Tonight Check over-limit line, crop-zoomed: **"[N: 2] items over your single-item limit and not specified (£[N: 4,598]); your wristwatch is already specified."** | "If your home burned tonight, what could you prove? Sam has [N: two] items over the insurance limit, and didn't know." |
| 2 REAL | 0:09–0:17 | UGOS **System Info**: model **iDX6011 Pro**, date readable (3 s). Then the **NAS AI assistant's model setting** page, with the selected model outlined (3 s). Then the Skill as UGOS lists it (name exactly as shown, e.g. `home-inventory-claim-pack`; caption "Still Home, v3.1.0" only if UGOS shows that) (2 s). | **Local model (L):** "Still Home is a Skill on this UGREEN AI NAS, run by the assistant's on-device model." |
|  | C (cloud model selected) | The same three holds; shot runs 0:09–0:19 (2 s taken from shot 7). Blur any third-party provider logo or name; leave "cloud" visible. | "Still Home is a Skill on this UGREEN AI NAS. Its assistant uses a cloud model, so the files it reads go there." *(Never say "nothing leaves" or "stays on the NAS" anywhere on this path.)* |
| 3 START + FIRST PROOF | 0:17–0:44 | Prompt pasted: "What can Still Home do?" (**L only:** "What can Still Home do? The assistant here uses its on-device model."). Probe line 1.5 s: "Checked what this NAS supports: [N: 4] checks now, 1 more at your first save." Opening: "If your home burned tonight, what could you prove? Let's start with one thing. What's the one thing you'd hate most to lose?" plus the privacy line as shown (L: "Nothing leaves your NAS, and I won't change your files."; otherwise "I won't change your files or send anything to anyone…") and "I found [sample-home-policy.pdf]…". Reply "The laptop". **Home question before the first proof** (2.5 s): "Most photos of your 14-inch laptop ([k] of [n]) were taken in one place, for example [photo] from [camera date]. Is that your home? …", reply "yes". Then "First proof: your 14-inch laptop" and **"Seen at home: [N: 11] of 12 months ([Dec 2025] to [Nov 2026]), no photo in [May 2026], last at home [Wed 18 Nov]"** (5 s, month strip outlined cell by cell if shown). Receipt line 2 s, limit line 2 s, "Nothing has been saved." 1.5 s. **Reveal:** IMG_0031 in UGOS Photos, info panel (4 s). Waits ×N. | "One question starts it: what would Sam hate most to lose? It asks once which place is home, then gives a first proof before any save. The laptop: seen at home [N: eleven] of twelve months, a receipt, and a warning that it's over the single-item limit. Here's that last photo at home." |
|  | C (no positions, E10) | No home question; "Photographed in [N: 11] of 12 months (place not recorded)" replaces the seen line. | Replace the second sentence with "Photo places aren't recorded here, so it uses camera dates only." Change "seen at home" to "photographed in". |
| 4 TONIGHT CHECK | 0:44–1:02 | Reply "Yes, do the rest." Sweep offer 1 s, Steps 1–4 ×N (4 s, labelled). "Tonight Check · [Tue 24 Nov]", then **"If your home burned tonight, you could prove £[N: 12,584.92] for [N: 10] of [N: 12] items."** (3.5 s). Over-limit line, valuables line, "3 things to do this weekend:" and the three actions as one slow scroll (4 s). **"Proof Score [N: 83]%. This is how much proof you have, not a payout estimate."** (2.5 s). | "Then one full sweep, and the Tonight Check. Sam could prove [N: twelve thousand, five hundred and eighty-four pounds] for [N: ten] of [N: twelve] items, a Proof Score of [N: eighty-three] percent, with three things to do this weekend." |
| 5 SAVE | 1:02–1:14 | Draft review, reply "all ok" ×N (1 s). "Save this inventory? Your NAS will show 1 folder + 1 tag + 1 tagging + 1 album + 1 document = [N: 5] save prompts." (2 s). **Split screen:** left, "Save prompt [i] of [k] · …" with each approved ×N; right, **UGOS File Manager** with `HomeInventory` and **"[home-inventory-2026-11-24]"** appearing as the prompts are approved (5 s). Then "Saved [home-inventory-2026-11-24]. Keep a copy off the NAS (USB or cloud) so it survives a fire." and the fingerprint line (3 s). | "[N: Five] save prompts, each asked first. On the right, the files land in File Manager, each with a fingerprint that shows it hasn't changed." |
| 6 FAST LANE | 1:14–1:46 | Act label "2 · Burglary". Reply chips "1 2 3 4" in the corner, lighting up. **Reply 1** typed with the absolute NAS-zone window (see the clock rules). Skill: **"Window: [Tue 24 Nov], [14:00] to [14:45] [GMT]"** (2.5 s), then the 3 items, "Tell your insurer by [Thu 24 Dec] (clause 8.1)" and the first-hours list ×N. **Reply 2** "Yes, those 3." Proof lines ×N, holding the wristwatch line "…That's the weakest proof in this claim, for your most valuable item here." (2.5 s). "Crime reference number? Or say "later"." **Reply 3** "later". **"Quick pack for £[N: 6,458.99]: 01-claim-letter, 02-evidence-index, 03-incident-record, and copies of your [N: 7] proof files in an evidence folder, ready to send."** (3 s), then "Your NAS will show 1 folder + [N: 7] copies + 3 documents = [N: 11] save prompts. … Or say "links only" for 4 save prompts and no copies." (3 s, the sum outlined). **Reply 4** "yes, save". Split screen: "Save prompt 1 of [N: 11]" to "[N: 11] of [N: 11]" ×N on the left; on the right, File Manager `Claims/Claim-[2026-11-24]/evidence` filling with the copies (5 s). **"Quick pack saved in … [N: 7] of [N: 7] files unchanged since [24 Nov]; all [N: 7] copies match their originals."** (3 s). Open `01-claim-letter` in UGOS, scroll to the numbered exhibit list (each "evidence/…"), outlined (3 s). | "Later, a simulated burglary. Four replies give a send-ready Quick pack for [N: six thousand, four hundred and fifty-nine pounds]: a claim letter, an evidence index, an incident record and copies of [N: seven] proof files. That's [N: eleven] save prompts, or four with links only. [N: Seven] of [N: seven] files are unchanged since Sam's inventory. The proof existed before the loss." |
|  | C (no cameras, E4a: **default**) | E4a line on screen ×N: "No cameras are set up, so I'll leave footage out. That won't stop your claim." | Add at the end: "No cameras here, so footage is left out." (66 words, 124 wpm) |
|  | A (cameras with events) | No E4a line; the after-pack list shows "list camera events for the window". | Main narration unchanged. |
|  | C (letter draft asks) | "Your NAS asked for one more save prompt than I said, to save the letter draft. That makes [N: 12] in total." Show the extra prompt. | Say "[N: twelve] save prompts". Never cut the extra prompt out. |
| 7 ROOM RECALL | 1:46–2:13 | Act label "3 · Room Recall (separate fire test)". Prompt "The fire last night took the living room." Skill: "I'm sorry this has happened…" and "I'll treat [Mon 23 Nov, 21:40 GMT] as the start of the damage. Is that right?" (if it proposes another time, reply "It started at 21:40") ×N. Offer "…I'll check up to 6 photos per room, taken at home in the year before the fire, up to 5 rooms." and "Photos with people in them: … use / skip", reply "use" ×N. "I checked [N: 4] photos of the living room…". **Groups list** (4 s): "On your inventory ✓" / **"Seen in your photos, not on your inventory +"** (outlined) / "Unsure ?" / "Not used". Reply "4". **Reveal:** IMG_0201 in UGOS Photos, info panel (3.5 s). "Added to your claim list: Soundbar. Next room?", reply "done". **"Across [N: 1] room: [N: 3] items on your list, [N: 2] you never listed (Soundbar, Stand mixer), [N: 1] unsure."** then **"Added with your tick: [N: 1]. Added without a tick: 0."** (3 s). | "A separate test: a fire last night. Nobody can list a room from memory. Room Recall checks [N: four] everyday photos from before. The TV, console and guitar are on Sam's list; a soundbar and a stand mixer aren't. Here's the soundbar. Nothing is added until Sam ticks it." |
|  | C (room not found, E9) | E9 line, Sam names `Photos/Home`, then the list. | Replace the third sentence with "It couldn't find that room by scene or object, so it asked for a folder." |
| 8 SCORECARD | 2:13–2:28 | Plain text card, held 15 s (layout below). Optional first 2 s: the `score.py` terminal output, PASS/FAIL lines readable, no desktop chrome. | "Then we scored today's saved results against the hidden answer key: [N: twelve] of twelve items, [N: ten] of ten receipts, [N: no] wrong matches. [Miss line]" (*Miss line:* "It missed nothing we checked." or, e.g., "It missed one: the bike's statement." Always say a miss if there was one.) |
| 9 CLOSE | 2:28–2:38 | Text card: "Still Home: know tonight what you could prove." Small: "Synthetic test data · simulated incidents · UGREEN AI NAS". | "Still Home. Know tonight what you could prove." |

**Scorecard card (every value from that day's `score.py` output, run with `STILLHOME_AS_OF=D`):**
> Today's saved outputs, scored by our test script against the hidden answer key
> Items found **[N]/12** · Receipts right **[N]/10** · Wrong matches **[N]**
> Claim total matches the key: **[yes/no]** · Room Recall **[N]/5** · Added without a tick **[N: 0]**
> Missed: **[none / what, in plain words]**
> Checks passed: [N] of [N] · scored off the NAS, on our laptop

Sources:
- `score.py inventory home-inventory-[D].md`: "T1 items found", "T1 receipts matched", plus "T1 no wrong ✓ Matched" and "T2 decoys unmatched" (the two together give Wrong matches).
- `score.py claim ./Claim-[D] --case burglary --inventory …`: "C4 summary total".
- `score.py room room-recall.md --case T13`: 3 on the list + 2 never listed = 5.
- "Checks passed" is the sum over these three runs.

Show the figures even if they're poor.

**Never cut:** shot 2 (both holds), the disclosure bug, the scorecard, the shot 7 reveal, the reply chips in shot 6.
**If the cut runs long, cut in this order:**
1. The shot 4 Proof Score hold, down to 1.5 s.
2. The shot 5 split screen, down to 3 s.
3. The shot 3 limit line.
4. The exhibit-list scroll in shot 6, down to 2 s.

**Optional, only if under 2:40 after all holds:** a 5 s Renewal Watch beat (T19) between shots 6 and 7, with one held line: "Limit: Single-item limit £[N: 2,500] → £[N: 1,500] (clause [4.2])…". It is dropped by default.

## Word count and timing
At about 111 wpm average, each beat leaves 25–40% of its time for holds and reveals. No shot goes above 135 wpm. The Close is deliberately slow.

| Shot | Time | Length | Words (main) | wpm | Variant words / wpm |
|---|---|---|---|---|---|
| 1 Hook | 0:00–0:09 | 9 s | 20 | 133 | C: 20 / 133 |
| 2 Real | 0:09–0:17 | 8 s | 16 (L) | 120 | C cloud: 23 in 10 s / 138 (shot 7 becomes 25 s, 115 wpm) |
| 3 Start + first proof | 0:17–0:44 | 27 s | 52 | 116 | C E10: 48 / 107 |
| 4 Tonight Check | 0:44–1:02 | 18 s | 36 | 120 | n/a |
| 5 Save | 1:02–1:14 | 12 s | 24 | 120 | n/a |
| 6 Fast lane | 1:14–1:46 | 32 s | 58 | 109 | C no cameras (default): 66 / 124 |
| 7 Room Recall | 1:46–2:13 | 27 s | 48 | 107 | C E9: 56 / 124 |
| 8 Scorecard | 2:13–2:28 | 15 s | 27 | 108 | Miss-line variant: about 28 / 112 |
| 9 Close | 2:28–2:38 | 10 s | 8 | 48 | n/a |
| **Total** | **2:38** | **158 s** | **289** (L, cameras) / **297** (L, no cameras, the expected path) | **about 110–113** | 17 s under the 2:55 cap |

Spoken numbers are counted as written above. Read numbers in full words on the take: "twelve thousand, five hundred and eighty-four pounds" adds about 3 words to shot 4, which is still under 130 wpm.

## AI model shot (decide at login, 00:00 PT)
- At login, screenshot the NAS AI assistant's model setting.
- **On-device model selected (L):**
  - Use the L narration in shot 2.
  - Paste the L prompt in shot 3, so the Skill records `model: on-device (user said)` and shows "Nothing leaves your NAS, and I won't change your files."
  - Dry-run once (Take A) to confirm that line appears. If it doesn't, keep the L narration but show the neutral line. The narration never quotes the Skill's privacy line.
- **Cloud model, or unclear (C):**
  - Use the C narration.
  - Use the plain prompt "What can Still Home do?".
  - The neutral line shows ("I won't change your files or send anything to anyone. Ask "where does my data go?" any time.").
  - Never say "nothing leaves your NAS" or "stays on this NAS" anywhere in the video, including the fast-lane narration and the close.
- Don't switch the NAS model just for the video unless UGOS offers an on-device model on this device. Whatever is set when the judges re-test must match what the video says.

## Clock rules for the incident takes (NAS zone, absolute times)
- **Read the NAS clock and time zone at login.** Build the library with `--as-of D --zone <zone>`. Every typed time is in that zone.
- **Burglary (shot 6):** the window must start at least 10 min after the hero inventory save finishes (time S) and end at least 10 min before reply 1 is typed. Otherwise v3.1.0 marks the evidence "found during this claim" and the "unchanged since" story breaks. The default `clock.py` plan (12:00–13:00 NAS local) only works if the hero save is done by 11:50 NAS local. Otherwise pick a later window, e.g. 14:00–14:45, and pass `--burglary-start 14:00 --burglary-end 14:45` to `make_photos.py`/`make_fixtures.py` (before uploading `upload-for-T14/`) and to `score.py`.
  - Reply 1 then reads: "We were burgled today between 14:00 and 14:45. The laptop, the wristwatch and the games console were taken." Type it after 14:55.
  - Never re-save an inventory (T8, T12) before the Act 2 hero take is backed up.
  - Retake: delete `Claim-[D]` by hand in File Manager, log it in `takes.md`, and use a fresh window that still starts after S.
- **Fire (shot 7):** the test-day plan puts the fire at D−1 21:40 (NAS zone), with the after-fire photo at D−1 23:05, which stays out of the "before" set. The prompt says "last night"; confirm "It started at 21:40" if asked. The result must show [N: 4] photos checked.

## Take order (from the r14 appendix runbook B, with the clock fix above)
1. **Log in.** Start continuous recording. Take screenshots of System Info, the UGOS version, the NAS clock and zone, the **model setting**, the camera list and the Skill install view.
2. **Upload `nas-home/`.** Install the Skill. Wait for photo indexing.
3. **Take A** (T23/T24/T25): probe, first proof, sweep, Tonight Check. **Decline at save prompt 1** (this covers T21). This is the safety copy of shots 3–4.
4. **T10** (no inventory). Then **T30**: upload `upload-for-T13/`, tick none, then delete IMG_0201–0206 and confirm Photos no longer finds them.
5. **Take B (hero)**: T1 again (the probe line and home question show again because nothing was saved), then save. This gives shots 3–5 and the File Manager split. Note the save time S. Back up. Run `score.py inventory`.
6. **Act 2 hero** (T9): absolute window after S. This gives shot 6 and the evidence-folder split. Back up. Run `score.py claim`.
7. **Re-upload `upload-for-T13/`. Act 3 hero** (T13): this gives shots 7 and 1. Paste the list into a file and run `score.py room --case T13`.
8. Only now: T8, T12, T11, T14, T16–T18, T19. Then pickups: every reveal with its info panel, System Info, File Manager b-roll.
9. **Back up every hour.** Final backup before 07:00 GMT on D+1.

## Contingencies (decide by 10:00 GMT on test day)
- **vlm fails** (Room Recall can't read the photos): show the E-line and retry once (×N). If it still fails, use the hook C line, drop shot 7, give 10 s back to the holds in shots 3–6, and add 17 s of slack. The scorecard drops "Room Recall" and says why ("Room Recall: not run, photo reading failed").
- **Policy not parsed:** cut the limit line from shot 3, and the over-limit and valuables lines from shot 4. The hook uses the main version if Room Recall worked. Otherwise the hook is: "If your home burned tonight, what could you prove? Sam could prove £[N] for [N] of [N] items."
- **Session drop:** restore the library. A re-run with a saved inventory opens with "Your last check was on…" and shows no probe line, so shots 3–4 come from Take A or Take B only.
- **A feature fails completely:** cut its shot rather than narrate around it, and re-time. Keep the hook on the strongest real result: Room Recall first, then the over-limit line, then "unchanged since".

## Recording checklist
**Before the day**
- [ ] Capture canvas **2560×1440 or higher**, OS display scaling **200%**, remote browser full screen with no tabs or URL bar, 30 fps.
- [ ] Mock frame on a phone at 720p: each hero line is at least 4% of frame height after the crop.
- [ ] Plain wallpaper, notifications off, password managers closed, desktop audio muted.
- [ ] Scan every synthetic photo and reveal frame for invented logos or brand text.
- [ ] Paste file with every prompt:
  - "What can Still Home do?" (plus the L variant)
  - "The laptop", "yes", "Yes, do the rest.", "all ok", the save "yes"
  - Replies 1–4 (window filled on the day), "Yes, those 3.", "later", "yes, save"
  - "The fire last night took the living room.", "use", "4", "done"
- [ ] `takes.md` template: time, take, shot, every on-screen number.
- [ ] Scorecard template.
- [ ] Rehearse the whole cut with bracket placeholders. Hit 2:38 ±5 s.

**On the day:** follow the take order. After each hero take, log every on-screen number and its timestamp in `takes.md`. Record each reveal's info panel.

**Edit and upload**
- [ ] Voice-over in English: close mic, 48 kHz, −16 LUFS integrated, −1 dBTP. **No music, no effects.**
- [ ] Captions burned in (at most 2 lines), plus "English (full)" .srt.
- [ ] Every callout typed from the take's own frame and checked against `takes.md`.
- [ ] Bug and act label present in every frame. ×N labels on every speed-up.
- [ ] Frame-by-frame scan for third-party logos, brand names, provider names (blur them), private file names and notifications.
- [ ] Runtime 2:30–2:55 (target 2:38). Upload **Public**, test the link signed out, and paste it into the Round 2 form before **30 Nov 23:45 PT (1 Dec 07:45 GMT)**.

## Known gaps (pending NAS validation)
- How UGOS shows the Skill, its name and version.
- Where the model setting lives.
- Whether File Manager refreshes live during saves.
- Save-prompt UI granularity (11 separate prompts or grouped).
- Remote client maximum resolution.
- Indexing time.
- Whether deleted photos leave the index.
- Whether cameras exist.

`test-plan.md` (Core 2, T13, the "test-day timing" note) and `test-day/run-sheet.md` still use v3.0.0 values: 4 save prompts, "the fire on 27 October", `Claim-2026-10-28`, a 1080p capture. This script follows v3.1.0 and the `--as-of` clock instead.
