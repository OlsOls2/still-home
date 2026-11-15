# r14-video appendix: proposed v5 shot list and capture-day runbook

All values in [N] brackets are read off the day's take, never typed from the fixture. Quoted Skill wording comes from references/conversation.md. Nothing here has been run on a NAS.

## A. v5 shot list (target 2:45, hard cap 2:55)
Principles:
- **One hero line per beat.** It is crop-zoomed so its text is at least 4% of frame height, held at least 2.5 s, and outlined.
- Everything else in a beat is a ×N scroll with its real elapsed time.
- A persistent corner label ("1 · Tonight", "2 · Burglary", "3 · Room Recall") replaces the text cards.
- The disclosure bug stays on screen from 0:00 to the end.
- Captions burned into a bottom band, with no more than 2 lines on screen.

| # | Time | Screen (hero line in **bold**) | Narration (read the take's numbers) |
|---|---|---|---|
| 1 Hook | 0:00–0:08 | IMG_0201 open in UGOS Photos, slow zoom to the soundbar, info panel date visible. Cut (2 s) to the crop of **"Seen in your photos, not on your inventory +"** with Soundbar and Stand mixer. | "If your home burned tonight, what could you prove? This NAS found [two] things Sam never listed, in ordinary photos." C (vlm failed): Tonight Check over-limit line, as in v4.1 C. |
| 2 Real | 0:08–0:15 | System Info (**iDX6011 Pro**, date) 3 s, then the assistant's model setting 3 s, then the Skill listed (name as shown). | Local: "Still Home runs on this UGREEN AI NAS, with its own AI model, on files already here." Cloud C: "…using [provider], as the NAS assistant is set." |
| 3 Start + first proof | 0:15–0:40 | Prompt typed. Probe line (1 s). "The laptop". **"Seen at home: [N] of 12 months … last at home [date]"**, strip highlighted cell by cell. Limit line (1.5 s). "Nothing has been saved." Reveal: last-at-home photo in UGOS Photos. | "One sentence starts it. Before saving anything, it proves the laptop: seen at home [ten] of twelve months, a receipt, and a warning that it's over the single-item limit. Here's that last photo." |
| 4 Tonight Check | 0:40–1:00 | Home-place question ×N (or the E10 line). **"If your home burned tonight, you could prove £[N] for [N] of [N] items."** 3 s. Then the Proof Score line 2 s. | "One full sweep. Sam could prove [£…] for [N] of [N] items, with a Proof Score of [N] percent and three things to do this weekend." |
| 5 Save | 1:00–1:12 | Split screen: on the left, "Save prompt [i] of [k]" ×N. On the right, UGOS File Manager as HomeInventory and its file appear. **"Saved home-inventory-[date]…"** | "[Five] save prompts, each asked first. Each proof file gets a fingerprint that shows it hasn't changed. Keep a copy off the NAS." |
| 6 Fast lane | 1:12–1:45 | Reply chips 1–4 in the corner. The 4 replies at ×N. **"Quick pack for £[N]: 01-claim-letter, 02-evidence-index, 03-incident-record."** 3 s. Then **"[N] of [N] files unchanged since [date]"** 2.5 s. 02-evidence-index opened in UGOS, laptop row outlined. | "Later that day, a simulated burglary. On a bad morning, four replies and [four] save prompts give a claim pack for [£…], and [seven] of [seven] files are unchanged since Sam's inventory. The proof existed before the loss." C (no cameras): add "No cameras here, so footage is left out." |
| 7 Room Recall | 1:45–2:20 | "The fire on 27 October took the living room." The time confirmation and "use" at ×N. **Groups list** 4 s, with the + group outlined. Reply "4", reveal IMG_0201. **"Added with your tick: 1. Added without a tick: 0."** | "A separate test: a fire. Nobody can list a room from memory. It checks [four] everyday photos from before. The TV, console and guitar are on Sam's list; a soundbar and stand mixer aren't. Nothing is added until Sam ticks it." |
| 8 Scorecard | 2:20–2:35 | Plain card: "Today's outputs, scored by our test script against the hidden answer key: items found [N]/12 · receipts right [N]/10 · false matches [N] · claim total matches: [yes/no] · Room Recall [N]/5 · added without a tick 0", plus "Missed: [what]". | "We scored today's results against the answer key. [N] of 12 items, [N] false matches. [It missed X.]" |
| 9 Close | 2:35–2:45 | Title card with the tagline. | "Still Home. Know tonight what you could prove." |

Renewal Watch: only if there is room, as a single 5 s beat between 6 and 7, never at the expense of hold time.
Cut order if the cut runs long: shot 4 Proof Score, then the shot 5 split screen down to 6 s, then the shot 3 limit line.
Never cut: shot 2, the scorecard, the shot 7 reveal.

## B. Capture-day runbook (one day: 00:00–23:59 PT = 08:00 GMT day D to 07:59 GMT D+1)

**Before the day**
- OBS canvas at 2560×1440 or higher, OS scaling at 200%, browser full screen with no tabs.
- Test a mock frame on a phone at 720p.
- Prepare a paste file of every prompt; a takes.md template (time, take, shot, every on-screen number); score.py ready to run locally; and the scorecard template.
- Rehearse the whole cut with placeholder frames.

| GMT (PT) | Block | Must capture | If it fails |
|---|---|---|---|
| 08:00 (00:00) | Log in. Start continuous recording (kept the whole day) | Screenshots: System Info, UGOS version, **NAS clock and time zone**, **assistant model setting**, camera list, Skill install view | Model is cloud: use the C lines. No cameras: shot 6 C is the default |
| 08:20 (00:20) | Install the Skill. Upload `nas-home/`. Wait for photo `health` to report indexing ready | Upload b-roll | Indexing is slow: run the document-only smoke test meanwhile |
| 09:30 (01:30) | **Take A**: T23/T1 first proof, sweep, Tonight Check. **Decline** at save prompt 1 (also covers T21) | Shots 3–4 safety copy, probe line | vlm/GPS issues: decide by 10:00 GMT which shots use C lines |
| 10:30 (02:30) | T10 (burglary 21–22 Oct, no inventory). Then T30: upload `upload-for-T13/`, run, tick none. Delete IMG_0201–0206 and **confirm** a Photos search no longer finds them | Score T10 pack | Photos still indexed: wait or re-check; do not start Take B until they are gone |
| 11:30 (03:30) | **Take B (hero)**: T1 again (the probe line shows again because no capabilities were saved), then save T6/T7 | Shots 3–5 hero, File Manager split screen | NAS asks for more save prompts: keep the line where the Skill says the new total. Note the save time S |
| 12:45 (04:45) | Back up the inventory file and footage. Run `score.py inventory` | Scorecard values | Score fails: log the misses for the scorecard |
| 13:15 (05:15) | **Act 2 hero** T9 with an absolute window in the NAS zone: start at least 10 min after S, end at least 10 min before typing | Shot 6 | Retake: delete the Claim folder by hand, log it, use a new window |
| 14:30 (06:30) | Upload `upload-for-T13/` again. **Act 3 hero** T13 "The fire on 27 October…" | Shot 7, reveal | vlm fails: retry once (×N), then hook C and drop shot 7 |
| 15:30 (07:30) | Only now: T8, T12, T11, T14, T16–T18, T19 (renewal pickup). Score each one straight after | Optional renewal beat | Skip any that threaten the hero backups |
| 18:00 (10:00) | Pickups: every reveal in UGOS Photos with its info panel, System Info, File Manager b-roll | Reveals | n/a |
| 19:00 (11:00) | Back up all footage and outputs. Rough cut on the laptop. Check on a phone. Fill in takes.md | Gap list | Reshoot gaps |
| 20:00–02:00 | Reshoots, then rest | n/a | n/a |
| 06:30 (22:30) | Final reshoot window and final backup before 07:00 GMT | n/a | n/a |

**Rules for the day**
- Back up every hour.
- Never re-save an inventory before Act 2 is safely captured.
- Every number in the narration comes from takes.md.
- Watch every take for third-party marks or notifications.

**After the day**
- Voice-over at −16 LUFS, no music.
- Burned-in captions plus an "English (full)" .srt.
- Upload as Public and test the link signed out.
- Submit by 30 Nov 23:45 PT (1 Dec 07:45 GMT).
