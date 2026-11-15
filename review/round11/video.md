# Videographer review, round 11 (7 Nov 2026)
Inputs: frozen script v3, img/*.png, captions, ZIP. Rules re-read 7 Nov (https://ugreenhackathon.devpost.com/rules): unchanged.

**Verdict:** v3 is honest and compliant, with a real-footage hook. The story is weak: dates run backwards, "my" is spoken over synthetic data, and the hook never shows the photo.
Fix the arc and add result→source-photo reveal cuts. That moves User Value and Innovation most.

## Findings
| # | Sev | Where | Evidence | Conf. |
|---|---|---|---|---|
| 1 | High | Shots 8–10 | "Later the same day" burglary, then a fire dated 27 Oct (before the inventory). The dates run backwards. | High |
| 2 | High | All narration | "My laptop/policy" over synthetic data suggests a real home. Use a persona ("Sam's home"). | Med-high |
| 3 | High | Shot 1 | Spoken "two" is hard-coded. Rule 1 says read the take, so write "[N]". | High |
| 4 | Med | Shot 1/10 | Text only. The wow is the soundbar in a photo's background. Open that path in UGOS Photos and zoom. | High |
| 5 | Med | Shot 7 | A redrawn "filling" strip would be a slide standing in for a run. Highlight the real cells left to right instead. | Med |
| 6 | Med | Contingencies | No C paths for vlm failure, unparsed policy, session drop or wrong-room photos. | High |
| 7 | Low | Captions | Burned captions plus .srt doubles up if CC is on. Label the .srt "English (full)". | Med |
| 8 | Low | Shot 11 | 16 s is slow. Hold the changed row only. | Med |
| 9 | Low | Footage | If the synthetic photos are AI-generated, scan them for invented logos. | Med |

Good already: System Info at 0:10, the bug, ×N labels, clock rules, ≤140 wpm, audio spec.

## Highest-upside improvement: "Before / The loss / The room you forgot" arc + reveal cuts
Effort about 3 h, plus 20 min on test day. Risk low: no new claims.

| # | Time | Shot | VO (gist) |
|---|---|---|---|
| 1 | 0:00–0:04 | "Dramatisation" B-roll: an empty desk, a charger cable left behind. | "When something's stolen, the insurer asks: prove you owned it." |
| 2 | 0:04–0:10 | "+ soundbar" line → cut to the source photo, zoom. | "This NAS found [N] things never listed, in ordinary photos." |
| 3 | 0:10–0:17 | System Info (iDX6011 Pro, date), then the Skill installed. Lower third: persona + "synthetic test data". | Still Home, on this UGREEN AI NAS. |
| 4 | 0:17–0:30 | T1 prompt, home-place question, "yes" (×N). | One sentence; positions are thrown away. |
| 5 | 0:30–0:52 | Summary callout, then policy clause crop: "[£4,598] over [£1,500] · clause [4.2]". | Found before anything went wrong. |
| 6 | 0:52–1:04 | Approval count, then [30] files fingerprinted. | Nothing written without approval. |
| 7 | 1:04–1:20 | Laptop month strip with the cell-by-cell highlight; the bike on the re-photograph list. | [11] of 12 months at home. |
| 8 | 1:20–1:23 | Card: "Act 2 · Later that day: a simulated burglary". | — |
| 9 | 1:23–1:50 | T9 → [4] approvals → "unchanged since" index, split with the original photo. | "The proof existed before the loss." |
| 10 | 1:50–1:53 | Card: "Act 3 · A separate test: a fire, dated 27 October" | — |
| 11 | 1:53–2:20 | T13 list; tick the soundbar → its photo → the ticked line (the **reveal**). | Nothing is added until it's ticked. |
| 12 | 2:20–2:32 | T19: single changed row only. | Renewal Watch. |
| 13 | 2:32–2:42 | Close card. | Owned, paid for, still at home. |

Shot 1 is optional and must stay generic. A full staged burglary costs about 15 s and invites "staged" doubts.

## Contingency shots (decide by 02:00 PT)
- **vlm fails:** show the E-line and retry (×N). If it still fails, drop shots 2 and 11. The hook becomes the policy finding: "£[X] over the limit, found before any loss."
- **Policy not parsed:** cut shots 5 and 12, and extend shot 9's split-screen.
- **Session reset:** restore the library, re-run T7 before any incident window, back up footage hourly.
- **Wrong-room photos:** narrate what's on screen. Never hand-pick a folder unless the C line says so.

## Urgent fixes
1. Act cards and corrected dates (F1).
2. A persona instead of "my", and a bracketed hook count (F2, F3).
3. Reveal photo paths added to the run sheet (F4).
4. The new contingencies (F6).
5. Scan the photos for logos now (F9).

## Round-1 Devpost video: skip
Round 1 is judged on "the PDF and ZIP". The rules say "Round 1 does not require… a demo link/video" and entrants "are not required to submit demo videos". A video isn't forbidden, but the upside is low: it adds nothing the 4 labelled gallery images don't. The risk is medium: it could be read as runtime evidence, and judges will compare it with the Round 2 video. If you have spare time: a 30–40 s silent slide-through of the 4 PNGs, with "Illustrative mock-up · not NAS footage" on every frame (about 1.5 h).

## Unknowns
Whether the Round 1 form has a video field. Camera list, GPS from `meta`, the scene vocabulary. How the month strip renders at 150% zoom. Whether the synthetic photos hold up to a zoom.
