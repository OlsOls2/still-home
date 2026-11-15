# Videographer review: demo script v2.1 → v3 (5 Nov 2026)

Inputs: `snapshot/demo-video-script.md` (the same as the repo copy), the Skill ZIP (/tmp/c5v), the gallery PNGs, `headline-numbers.json`, `photo-key.json` and `test-day/run-sheet.md`. Rules re-checked 5 Nov at https://ugreenhackathon.devpost.com/rules. They are unchanged: under 3:00, footage running in the NAS test environment showing "actual results", public YouTube, English narration or complete subtitles, no third-party marks or music. The Skill must "function as shown in the video".

**Verdict:** v2.1 is honest. It has three problems that would put false or stalled results on screen on test day, plus a slow hook and overloaded segments. v3 fixes them.

## Blocking (fixed in v3)
1. **Clock drift.** The month strip ends at the NAS's current month. For a 22–28 Nov test day, `photo-key.json` gives the red bike **10 of 12** (not 11) and the watch **7 of 12** (not 8). v2.1 and gallery-3 say 11. v3 says "ten" under a read-the-screen rule. Alternatively, shift the T16 photos one month.
2. **T9 will halt.** "Last night" falls before that day's inventory save, so the baseline is newer than the loss and the Skill rightly stops. The run sheet makes it worse: the T8 refresh saves just before T9. v3 rule: the window starts after the last `home-inventory-*` save. A PT/GMT example is given.
3. **T13 claim would be false.** With the fire dated on test day, IMG_0206 (28 Oct) counts as a "before" photo. v3 dates the fire 27 Oct, which matches the key (4 photos checked), and shows the list and tick only.
4. **Trademark in the fixtures.** r13 is "Inkleaf **Paperwhite**", a third-party mark, and it surfaces in T8 footage. Rename it before upload. Also check "Voltway" and "Parcelmart.co.uk".

## Hook
v2.1 runs an 8 s text card, and the first footage arrives at 0:16. v3 cold-opens on real T13 footage: the two "+ not on your inventory" lines and the tick, with "My NAS found two things I never listed". This is the strongest true result. System Info follows at 0:10.

## Pacing
v2.1 has 368 words in 2:48. Shot 0:44–1:00 runs at about 176 wpm before "£12,584.92" is spelled out aloud, and Room Recall at 162. v3 has about 335 words, ends at 2:46 and no shot goes over 140 wpm. Amounts move to callouts. It sets a cutting order and a 2:55 hard stop.

## Phone legibility, captions, audio
- UGOS chat at 1080p can't be read on a phone. Use 150% zoom, a 1440p canvas for sharp crop-zooms, 2 s holds, and callouts typed from the same frame.
- Burned captions go in a bottom band (footage at about 88%, so no UI is covered), plus a full .srt on YouTube.
- Voice only: close mic, 48 kHz, −16 LUFS, −1 dBTP, desktop audio muted. Record the VO after the day (only the footage must come from the run).

## Demonstrable on a real NAS?

| Claim | Status |
|---|---|
| Receipt by text, lens ? Check, 12 items / 10 with both proofs / £12,584.92, £4,598 over the limit, 30 fingerprints, 2,500→1,500 renewal | Yes. These numbers don't depend on the clock |
| Home-place question, "seen at home" | Only if `meta` returns GPS (undocumented). C lines: E10, by date, never "at home" |
| T9 camera events | Probably no cameras on a remote NAS. E4a line, decided at 00:00 PT |
| Room Recall scene search | Undocumented vocabulary. E9→folder line |
| Smart receipts album | Not scripted. Decline it on camera (5 prompts) |
| "Doesn't keep positions" | Show the saved Place column and "home place confirmed from [path]" |

## Smaller
- Add a persistent "Real run · synthetic test data · simulated incidents" bug.
- Show real elapsed time on the ×N badges (doubles as T22 evidence).
- Say "unchanged since this morning's inventory" instead of 2026-10-23.
- Text cards are allowed; keep two plain ones.

Output: `/workspace/work/ugreen/review/round5/demo-video-script-v3.md` (shot list, narration, contingencies, clock rules, recording checklist).
