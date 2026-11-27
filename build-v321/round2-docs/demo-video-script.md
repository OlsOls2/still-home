# Demo video script v6 (Round 2). Still Home, Skill v3.2.1. Target 2:44, hard cap 2:50

**Version and dates.** Final Skill Package: **Still Home v3.2.1**. One assigned testing day D between **28 Nov and 4 Dec 2026 (PT)**, 00:00 to 23:59 PT = 08:00 GMT on D to 07:59 GMT on D+1; the NAS is reset afterwards, so nothing can be re-shot. Public YouTube link in the Round 2 form before **6 Dec 2026, 23:45 PT (07:45 GMT, Mon 7 Dec)**. Every date on screen is read from the take; the expected dates come from the D build (`--as-of D`), never from this script. Nothing here has run on a NAS yet.

**What changed from v5.2**
- **Result in frame 1.** The hook opens on a real Room Recall result, not a push-in.
- **First prompt = quick-start.** The video types "If my home burned tonight, what could I prove?", the first line of the judge script in `quick-start.md`, so judges re-test exactly what they watched.
- **The strip comes from the saved file.** The 12-month strip is shown from the saved `home-inventory-[D]-part2` file in File Manager, which always carries it; there is no "show strip" reply and no chat strip.
- **v3.2.1 flow on screen.** The Tonight Check for the first 4 items arrives on its own, then "more"; the burglary pack is 4 save prompts (links only), with nothing drafted or written before "yes, save"; the pack is "ready for you to check and send".
- **Shot 3 slimmed** (fewer screen changes), callouts that repeat captions dropped, the bug shrunk to one line, the scorecard cut to 3 lines.
- **Capture checklist and fallback cut** below.

## The rules this video must meet
Source: https://ugreenhackathon.devpost.com/rules (Round 2, "Final Demo Video" and "Language Requirements"), with the dates from the Devpost update "Judging Extended - New Winner Announcement Date". Re-check before the edit.
- **Under 3 minutes.** Judges don't have to watch past 3:00.
- **Footage of the Skill running on the assigned UGREEN AI NAS during the testing day**, showing the core workflow, key capabilities and **actual results**. The Skill must "function as shown in the video" when judges re-test.
- **Public YouTube link.** English narration and complete English subtitles.
- **No third-party trademarks, copyrighted music or other material**, in the frames **and** in the YouTube title, description, thumbnail and chapter names. UGREEN/UGOS marks are allowed.

Our own rules: no mock-ups or slides standing in for a run; no music or sound effects, voice only; persona "Sam's home", never "my" (except the optional real-room insert, which is labelled as Olly's own room). **Never fake:** no re-typed results, no lines spliced between takes without a hard cut and act label, no laptop or harness footage passed off as the NAS.

## Hard rules for the edit
1. **Every number and date comes from the take.** Written here as **[N: expected]**; read the figure off that take, log it in `takes.md`, and say and caption that value.
2. **Bug, always on, one line, top-left:** "Real NAS run · synthetic data · simulated incidents". Top-right act label: "1 · Tonight", "2 · Burglary", "3 · Room Recall (separate fire test)". Backup takes get their own label.
3. **One hero line per beat**, crop-zoomed so its text is at least 4% of frame height, outlined, held at least 2.5 s. Everything else is a labelled ×N scroll. No callout that repeats the caption.
4. **Label speed-ups:** "×N · [real elapsed] real".
5. **Contingency (C) lines replace the main line word for word.** Never play main narration over contingency or backup footage.
6. **Reveals:** open the file named in the on-screen result line in UGOS Photos with its info panel visible; never a file picked by hand.
7. **Plain words:** "save prompt", "fingerprint that shows it hasn't changed", "last seen at home". No legal-evidence terms.
8. **Captions** burned into a dark bottom band, at most 2 lines of about 42 characters; plus a full English .srt "English (full)".
9. **Blur third-party marks**, including the AI model's brand or product name on both paths; keep "on-device"/"local" or "cloud" readable.
10. **Privacy:** never show a position, coordinates, a map or a street. The Skill only says "at home", "elsewhere" or "place not recorded".

## Expected values (read from the D build, then from the take)
Money and percentages never move with the clock. Dates come from `headline-numbers.json` of the D build (keys named). The screen always wins.

| Line | Expected on day D (D build key) |
|---|---|
| First prompt | "If my home burned tonight, what could I prove?" (path L adds: "The assistant here uses its on-device model.") |
| Opening | "If your home burned tonight, what could you prove? Let's start with one thing. What's the one thing you'd hate most to lose?" plus the privacy line as shown |
| Home question | "Most photos of your 14-inch laptop ([k] of [n]) were taken in one place, for example [photo] from [camera date]. Is that your home? yes / no / I'd rather not use places" |
| First proof, seen | "Seen at home: [N: 11] of 12 months ([window]), no photo in [month], last at home [date]" (`first_proof.seen_at_home_months`, `.months_without_photo`, `.last_at_home`, `.strip_window`) |
| First proof, receipt | "Receipt: £[N: 2,199.00] · Northgate Electronics · [date] · [file]" (`first_proof.receipt_file`) |
| First-4 Tonight Check | "Tonight Check · [D] · first 4 of 12 items" / "If your home burned tonight, you could prove £[N: 9,447.00] for [N: 4] of [N: 4] items." / "Say "more" to check the other [N: 8]." / the Room Recall line |
| Tonight Check (all 12) | "Tonight Check · [D]" / "If your home burned tonight, you could prove £[N: 12,584.92] for [N: 10] of [N: 12] items." / "[N: 2] items over your single-item limit and not specified (£[N: 4,598]); your wristwatch is already specified." / 3 actions, action 1 "(Proof Score [N: 83]% → [N: 92]%)" / "Proof Score [N: 83]%. This is how much proof you have, not a payout estimate." (`tonight_check.*`) |
| Inventory save | "… = [N: 6] save prompts." (7 with the Receipts album; 5 if content-ref works) |
| Strip in the saved file | `home-inventory-[D]-part2`, "Seen at home" row for the 14-inch laptop: "seen at home in [N: 11] of the last 12 months · not seen in [month] · last at home [YYYY-MM-DD] · months: ■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■" (`first_proof.strip`) |
| Burglary window | "Window: [D], [start] to [end] [zone]" (the window chosen on the day; clock rules) |
| Notify by | "Tell your insurer by [window start + 30 days] (clause 8.1)" (`fast_lane.notify_by`) |
| Quick pack | "Quick pack for £[N: 6,458.99]: 01-claim-letter, 02-evidence-index and 03-incident-record, with your [N: 7] proof files listed where they are on your NAS. It will be ready for you to check and send once you add your name, address and policy number." / "Your NAS will show 1 folder + 3 documents = [N: 4] save prompts. … Or say "with copies" …" |
| Pack saved | "[N: 7] of [N: 7] files unchanged since [D]" |
| Letter, laptop block | "Seen at home: [N: 11] of the 12 months before the loss · not seen in [month] · last at home [YYYY-MM-DD]" (`incidents.burglary_with_inventory.seen_at_home_before_loss`) |
| Room Recall (fire) | "Across [N: 1] room: [N: 3] items on your list, [N: 2] you never listed (Soundbar, Stand mixer), [N: 1] unsure." / "Added with your tick: [N: 1]. Added without a tick: 0." Fire start [D−1, 21:40 NAS zone] |

Checked on 27 Nov: a D = 28 Nov build gives laptop 11 of 12, no photo in May 2026, last at home 18 Nov, receipt file r01-northgate-2024-04-09.pdf, notify by 28 Dec. A December D does not build yet (test plan §1).

## Shot list and narration (expected path: local model, no cameras; about 300 words, 2:44)

| # | Time | Screen (real take) | Narration |
|---|---|---|---|
| 1 HOOK | 0:00–0:08 | **Frame 1:** Room Recall crop, outlined: **"Seen in your photos, not on your inventory +"** with the Soundbar and Stand mixer rows (3 s) → IMG_0201 in UGOS Photos with its info panel (3 s) → lower third "Still Home · Skill on UGREEN AI NAS" (2 s) | **L:** "If your home burned tonight, what could you prove? This NAS found [N: two] things Sam never listed." **Cloud:** "…Still Home found [N: two] things Sam never listed." |
|  | C (Room Recall not usable) | Frame 1: the full Tonight Check headline, outlined: **"If your home burned tonight, you could prove £[N: 12,584.92] for [N: 10] of [N: 12] items."** | "If your home burned tonight, what could you prove? Sam could prove [N: twelve thousand, five hundred and eighty-four pounds]." |
| 2 REAL | 0:08–0:16 | System Info, **iDX6011 Pro** readable (3 s) → the assistant's model setting, brand blurred, "on-device"/"local" outlined (3 s) → the Skill as UGOS lists it, name and version exactly as shown (2 s) | **L:** "Still Home is a Skill on this UGREEN AI NAS, run by its on-device model." **Cloud:** "Still Home is a Skill on this UGREEN AI NAS. Its assistant uses a cloud model, so the files it reads go there." |
| 3 FIRST PROOF | 0:16–0:40 | Quick-start prompt typed: "If my home burned tonight, what could I prove?" → opening question (2.5 s) → "the laptop" → home question and "yes" (2 s) → **seen-at-home line** (5 s) → receipt line (2 s) → "Nothing has been saved." (1.5 s) → IMG_0031 reveal with info panel (3 s). No limit line, no chat strip | "Sam types one question. Still Home asks what Sam would hate to lose, checks which place is home, then gives a first proof: the laptop, seen at home [N: eleven] of twelve months, with its receipt. Nothing is saved yet. Here's its last photo at home." |
| 4 TONIGHT CHECK | 0:40–1:00 | Sweep ×N (labelled) → the first-4 Tonight Check ×N, 1.5 s, "Say "more" to check the other 8." outlined → "more" → full Tonight Check: **headline** (3.5 s) → over-limit line (2.5 s) → actions, pausing on "(Proof Score 83% → 92%)" (2 s) → Proof Score disclaimer (2.5 s) | "After four items, a first Tonight Check arrives on its own. Sam says more. For all twelve: [N: twelve thousand, five hundred and eighty-four pounds] provable for [N: ten] items, [N: two] over the limit, and three things to do this weekend." |
| 5 SAVE + STRIP | 1:00–1:16 | "… = [N: 6] save prompts." (2 s) → split screen, save prompts left, File Manager right with `HomeInventory` filling (4 s) → **`home-inventory-[D]-part2` open on the laptop's Seen at home row**, the "–" month outlined (4 s) → "Keep a copy off the NAS (USB or cloud) so it survives a fire." (2 s) | "[N: Six] save prompts, each asked first. In the saved file, the laptop's twelve-month strip: one month with no photo at home. And a reminder to keep a copy off the NAS." |
| 6 BURGLARY | 1:16–1:52 | Act label "2 · Burglary". Reply chips "1 2 3 4" lighting up. Reply 1 with the absolute window → **"Window: [D], [start] to [end] [zone]"** (2.5 s) → items, notify-by and first-hours list ×N → "Yes, those 3." → proof lines ×N, holding the wristwatch "weakest proof" line (2.5 s) → "later" → **Quick pack line** with "ready for you to check and send" (3 s) and "1 folder + 3 documents = [N: 4] save prompts" outlined (2 s) → "yes, save" → split screen, "Save prompt 1 of [N: 4]" to "[N: 4] of [N: 4]", `Claims/Claim-[D]` filling (3 s) → **"[N: 7] of [N: 7] files unchanged since [D]"** (2.5 s) → `01-claim-letter`, the laptop's item block, **"Seen at home: [N: 11] of the 12 months before the loss · … · last at home [date]"** outlined (3 s) | "Later, a simulated burglary. Four replies give a Quick pack for [N: six thousand, four hundred and fifty-nine pounds]: a claim letter, an evidence index and an incident record, ready for Sam to check and send. Four save prompts, and nothing written before the yes. In the letter, the laptop: last seen at home on [N: date], beside its receipt, unchanged since Sam's inventory. No cameras here, so footage is left out." |
|  | A (cameras with events) | No E4a line | Drop the last sentence. |
|  | C (letter draft asks) | "Your NAS asked for one more save prompt than I said, to save the letter draft. That makes [N: 5] in total." Show the extra prompt | Say "[N: Five] save prompts". Never cut the extra prompt out. |
| 7 ROOM RECALL | 1:52–2:18 | Act label "3 · Room Recall (separate fire test)". "The fire last night took the living room." → start and window confirm ×N → offer and "use" ×N → "I checked [N: 4] photos…" → **groups list** (4 s) → "4" → IMG_0201 reveal (3.5 s) → "Added to your claim list: Soundbar. Next room?" → "done" → **total line** and "Added without a tick: 0." (3 s) | "A separate test: a fire last night. Nobody can list a room from memory. Room Recall checks [N: four] everyday photos from before. The TV, console and guitar are on Sam's list; a soundbar and a stand mixer aren't. Here's the soundbar. Nothing is added until Sam ticks it." |
|  | Optional real-room insert (only with a real-room result; 10 s taken from the shot 7 holds) | Label "My own living room (real photos)". The Room Recall total line from the second NAS user, positions never shown, faces blurred | "On my own living room, on this NAS: [N] of [N] things found from everyday photos, [N] I rejected." |
| 8 SCORECARD | 2:18–2:34 | Plain 3-line card, held 16 s (below) | "We scored today's saved results against the hidden answer key: [N: twelve] of twelve items, [N: ten] of ten receipts, [N: no] wrong matches. [Miss line]" (*"It missed nothing we checked."* or the miss in plain words) |
| 9 CLOSE | 2:34–2:44 | Text card: "Know tonight what you could prove." Second line: "The proof existed before the loss." Small: "Synthetic test data · simulated incidents · UGREEN AI NAS" | "Still Home. Know tonight what you could prove. The proof existed before the loss." |

**Scorecard (3 lines, every value from that day's `score.py` output for the D build):**
> Items **[N]/12** · receipts right **[N]/10** · wrong matches **[N]**
> Claim total matches the key: **[yes/no]** (£[N: 6,458.99])
> Room Recall **[N]/5** · added without a tick **[N: 0]** · missed: **[none / what]** · real minutes: Act 1 **[m]**, Act 2 **[m]**, Act 3 **[m]**

Show the figures even if they are poor.

**Never cut:** shot 2, the bug, the scorecard, the shot 3 seen-at-home line, the shot 5 strip from `-part2`, the shot 6 letter line, the shot 7 reveal, the closing line.

## Word count and timing
About 300 words at about 110 wpm on the expected path; every shot stays under 135 wpm. Shot 1 about 17 words (8 s), 2 about 15 (8 s), 3 about 45 (24 s), 4 about 38 (20 s), 5 about 30 (16 s), 6 about 70 (36 s), 7 about 48 (26 s), 8 about 27 (16 s), 9 14 (10 s). Read numbers in full words on the take.

## AI model shot (decide at login; gate G0)
- Screenshot the assistant's model setting at login. Blur the model's brand, product name and provider logo in every frame; keep "on-device"/"local" or "cloud" readable.
- **On-device (L):** L lines in shots 1–2; the L variant of the first prompt, so the Skill can show "Nothing leaves your NAS, and I won't change your files."
- **Cloud or unclear (C):** cloud lines; the plain first prompt; never "nothing leaves your NAS", "stays on this NAS" or "This NAS found".
- Whatever is set when judges re-test must match what the video says.

## Clock rules for the incident takes (NAS zone, absolute times)
- Read the NAS clock and zone at login; build with `--as-of D --zone <zone>`; every typed time is in that zone.
- **Burglary (shot 6):** the window starts at least 10 min after the hero save S and ends at least 10 min before reply 1 is typed, or the evidence reads "found during this claim". Default plan D 12:00–13:00 NAS; if S runs late, use 14:00–14:45 and rebuild with `--burglary-start 14:00 --burglary-end 14:45`. Reply 1: "We were burgled today between [start] and [end]. The laptop, the wristwatch and the games console were taken." On a PT NAS, pick a window so reply 1 is typed by 18:30 GMT (gate G3).
- **Fire (shot 7):** D−1 21:40 NAS zone; the after-fire photo (D−1 23:05) stays out of the "before" set.

## Take order and gates
Follow the run sheet's schedule and gates G0–G5 exactly; if the run sheet and this script ever disagree on order or gates, the run sheet wins on the day.

## Capture checklist
- [ ] Capture at **2560×1440, 200% scale, 30 fps**, high-bitrate local recording; remote browser full screen, no tabs or URL bar.
- [ ] **A second backup recorder** running the whole day.
- [ ] Mark each take in `takes.md` with NAS time and GMT, and show the NAS clock once per take.
- [ ] Take order: G0 shots → Take A (decline) → T10 and T30 → Take B → Act 2 → Act 3 → pickups (reveals with info panel, File Manager, `-part2` open on the laptop row).
- [ ] **Two clean passes of every hero line.**
- [ ] Back up **hourly** to the laptop, an external drive and a private cloud folder.
- [ ] Download every output and the chat; check sha256 and run `score.py` off the NAS.
- [ ] Record room tone; voice-over 48 kHz, −16 LUFS integrated, −1 dBTP. No music, no effects.
- [ ] Notifications off, plain wallpaper, password managers closed; scan every frame for third-party logos, model or provider names, private file names, positions.
- [ ] **Final backup by 07:00 GMT on D+1.** Nothing can be re-shot after the reset.
- [ ] Paste file with every prompt: the quick-start first prompt (and its L variant), "the laptop", "yes", "more", "all ok", the save "yes"; burglary replies 1–4 ("Yes, those 3.", "later", "yes, save"); "The fire last night took the living room.", "use", "4", "done"; "What's in my living room that I never listed?"; the T10 and T30 prompts.
- [ ] YouTube: title "Still Home: what could you prove if your home burned tonight? (real UGREEN AI NAS run)"; description with the D date, "synthetic test data, simulated incidents, persona Sam", the Skill name and version as UGOS lists it; chapters at least 10 s each; thumbnail from the Room Recall crop; no third-party names anywhere. Upload **Public**, test the link signed out, paste it into the Round 2 form before the deadline.

## Fallback cut (cut, never fake)
| Fails | Do | Narration |
|---|---|---|
| **Room Recall fails** | Hook C; drop shot 7 and give its 26 s to the holds; scorecard says "Room Recall: not run" | Hook C line; no Room Recall sentence anywhere |
| **No burglary hero by G3** | Use the T10 take (burglary before any inventory), act label "2 · Burglary (separate test, no inventory)" | "A separate burglary test, before any inventory was saved. The photos Sam already had prove it: four replies give a Quick pack with [N: two thousand, five hundred and nine pounds] of proof, in [N: four] save prompts." |
| **A cap is hit** | Show the partial "[k] of [n] items" Tonight Check honestly, labelled | "It stopped at its limit and shows what it checked: [N] of [N] items." |
| **`-part2` strip won't render** | Hold the chat's "no photo in [month]" part of the seen-at-home line for 4 s instead | "It names the one month with no photo at home." |
| **Slow (any act)** | Keep the take, label "×N · M min real" | Unchanged; the scorecard's real minutes say it |
| **Minimum honest cut (about 2:05)** | Shots 1C, 2, 3, 4, 5, 8, 9 | As above |

Never: re-type a result, reorder results within a take, put two takes side by side without a hard cut and act label, or narrate a feature over footage that doesn't show it.

## Known gaps (pending NAS validation)
How UGOS lists the Skill and its version; where the model setting lives; how UGOS shows save prompts (one per call or grouped); whether File Manager refreshes live; whether the `-part2` file renders the strip legibly; indexing time and on-device model speed; whether deleted photos leave the index; whether cameras exist.
