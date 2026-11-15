# r14-video: Videographer review of the Round 2 demo video (frozen/demo-video-script.md v4.1)

Appendix with the proposed v5 shot list and the one-day capture runbook: `review/round14/r14-video-appendix.md`.

## 1. Verdict
The script follows the rules well: an honest disclosure bug, numbers read off the take, contingency lines, no music, and it sits under 3:00. Narration pace is fine (321 words, about 112–138 wpm per shot). But it tries to show 3 acts, a renewal check and 3 text cards in 2:45, so on a phone the screen can't be read. It also depends on a test-day order that clashes with test-plan.md.
Fix: show less but bigger, prove the NAS's own AI ran it, end on a scorecard checked against the answer key, and re-sequence the day so every hero take is safe.

## 2. Findings
**F1 · high · script shots 6, 9 · screen density.** Shot 9 puts about 15 Skill messages, 4 replies, a file open and a split screen into 28 s. Shot 6 puts about 9 messages into 24 s. On screen: "Reply 1 of 4" … "Save prompt 1 of 4 … 4 of 4" … "Open 02-evidence-index … split screen". Viewers can't read the burned-in captions and the chat text at once. The script's own rule ("hold each one long enough to read") fails. Confidence: high.

**F2 · high · shots 2, 4 · "Nothing leaves your NAS" depends on the model setting.** disclosures.md: "The start message says 'Nothing leaves your NAS' only when that is true for the user's setting; otherwise it says which model provider is involved." The script has no line for a cloud model, and no shot of the assistant's model setting. That shot is also the cheapest proof of **AI NAS Fit**. Confidence: high.

**F3 · high · script checklist vs test-plan.md · day order clashes.**
- The script says "Shots 4–5 must come from the very first run".
- The test plan says T10 "run first" and T30 "after T10, before T7; then delete IMG_0201–IMG_0206 before T1". Deleted photos may linger in the photo index and skew the Tonight Check numbers.
- T8 refresh re-saves the inventory, which breaks any later Act 2 retake ("Re-saving an inventory later breaks this").
- A T9 retake on the same day hits the existing `Claim-[YYYY-MM-DD]` folder (edge-cases.md: "overwrite is false; report the conflict and ask").

Confidence: high on the clash. What UGOS actually does is unknown.

**F4 · medium · reveal table, shot 5, hook · stale expected values.** The script expects "Seen at home: [N: 11] of 12 months ([Nov 2025] to [Oct 2026])". validation.md: "Run in November 2026 … expect 10 of 12". Rule 2 means the narration still reads the screen, but the dry run and takes.md checks will be wrong. Re-baseline every "notify by" date and the months-seen counts to a November clock. Confidence: high.

**F5 · medium · shot 10 card vs shot 11 footage.** The card says "No saved inventory needed", but the footage is T13 run after T7, with "On your inventory ✓". That contradicts the innovation claim on screen. Either use T30 footage, or re-word the card to "checked against Sam's list". Confidence: high.

**F6 · medium · test-plan §1.4, shot 9 path A · cameras.** "Plan a 10-minute staged incident on one camera (someone walks through…)" can't be done on a remote NAS in UGREEN's lab. Make path C (E4a, no cameras) the default, and add a camera beat only if the camera list screenshot shows cameras with events. Confidence: medium.

**F7 · medium · clock rules · time zone.** "We were burgled this morning between 6:15 and 7 am" assumes the NAS runs on PT. The NAS's own zone (it could be in China) decides what "this morning" means. Use absolute times in the NAS zone, read off the clock at login. Confidence: medium.

**F8 · medium · shots 3/8/10/12 · spent time.** 8 s of cards plus 11 s of renewal. The renewal is the weakest demo and needs another upload. A persistent act label in the corner and dropping renewal (or a 5 s pickup) gains about 15 s of reading time. Confidence: medium.

**F9 · low · shot 2.** "Skill shown installed (Still Home, v3.0.0)": UGOS may only show `home-inventory-claim-pack` with no version. Say what's on screen. Confidence: medium.

**F10 · low · checklist.** 1080p capture plus 88% scaling leaves chat text about 21 px, too soft for crop-zooms on a phone (and YouTube often serves 720p on mobile). Capture at 2560×1440 or higher with OS scaling at 200%. Confidence: high.

**F11 · low · checklist.** "00:00 PT log in … Final backup before 23:00 PT" is 08:00–07:00 GMT for one person. The day needs hero blocks first, then rest, then pickups. Confidence: high.

## 3. Highest-upside improvement: a "proof it's real" spine
Re-cut to **two acts plus Room Recall**, each act built on a single readable hero line, and add two proof beats no other entrant is likely to have:
- **(a) 0:08–0:15:** UGOS System Info (iDX6011 Pro, date) and then the assistant's model setting. If a local model is selected, say "run by this NAS's own AI model, nothing sent out". If not, say which provider, word for word.
- **(b) 2:20–2:35 scorecard:** the day's saved outputs (inventory, Claim folder, Room Recall list) are scored by `score.py` against the hidden answer key. The card shows the real figures, for example "Items found [N]/12 · receipts right [N]/10 · false matches [N] · Room Recall [N]/5 · added without a tick 0", including any miss, and is labelled "scored off the NAS by our test script".

Add a split screen in the save beat where the HomeInventory folder appears in UGOS File Manager as each save prompt is approved. That shows the writes are real and use permissions properly.

This turns "ACTUAL results" from claimed to measured. It lifts Technical Quality and AI NAS Fit, and the frank miss line builds trust when judges re-test.
**Effort:** about 1 day of edit plus a scorecard template, and score runs on the test day. **Risk:** low to medium. If scores are poor, show them anyway: honest beats hidden. The local-model line depends on the NAS setting.

## 4. Urgent fixes (before test day; all inside Round 2 prep, no Round 1 impact)
1. Re-sequence the day as in the appendix runbook. Take A runs first and **declines** at save prompt 1 (this also covers T21). Then T10 and T30 with no inventory. Then hero Take B with the save. Act 2 next, and only then T8, T12 and other re-saves.
2. Add a cloud-model C line to shots 2 and 4, and a model-setting screenshot to the 00:00 PT checklist.
3. Re-baseline every [N: …] expectation to a November clock (F4), and fix the shot 10 card (F5).
4. Make shot 9 C the default, and write burglary windows as absolute NAS-zone times.
5. Retake plan for T9: delete the Claim folder by hand in File Manager between takes, and log it.
6. Capture at 1440p or higher at 200% scaling. Phone-test a mock frame: hero lines at least 4% of frame height after the crop.

## 5. Unknowns
- How the Skill is invoked and shown in UGOS (chat UI, install view, version).
- The remote access method (browser vs remote desktop) and its maximum resolution.
- The NAS time zone and which model is selected.
- Indexing time after upload.
- Whether deleted photos leave the AI index quickly.
- Whether cameras exist.
- Save-prompt UI granularity.
- Whether a judge's re-test sees our leftover files.

Nothing above has run on a NAS; every NAS behaviour is pending NAS validation.
