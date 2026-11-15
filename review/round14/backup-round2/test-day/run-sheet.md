# Test-day readiness: proposed additions (review of round2/ plan, 27 Oct 2026)

Sources: Official Rules https://ugreenhackathon.devpost.com/rules ; Resources/FAQ https://ugreenhackathon.devpost.com/resources ; Updates page (no posts yet as of 27 Oct).
Reviewed: round2/test-plan.md, round2/demo-video-script.md, round2/synthetic-library/*, skill/home-inventory-claim-pack/*, dist/home-inventory-claim-pack.zip.

## What the rules actually say (and don't)
- One assigned day between 22 and 28 Nov, **00:00–23:59 PT = 08:00 GMT on day D to 07:59 GMT on D+1**. Exclusive remote access to an iDX6011 Pro (64GB).
- Credentials, assigned device, testing day and connection instructions are emailed **21 Nov 00:00 PT = 08:00 GMT on 21 Nov**.
- You may use the NAS only to install, test and record the Skill. **The NAS is reset afterwards. Back up logs and test data before access ends, because nothing can be recovered.**
- Video must be under 3:00, public on YouTube, English narration or subtitles, and show the Skill **running on the assigned NAS during the testing day**.
- Round 2 deadline is 30 Nov 23:45 PT = **1 Dec 07:45 GMT**. Judges re-test the final package on the NAS environment.
- **Not stated anywhere:** how you connect remotely, what is preinstalled, whether cameras or ug-surveillance data exist, how Skills are installed (the Skill Creation Tool? Uliya UI?), and any upload limits. Ask support now (UGREEN tech-support email or ticket at web.ugnas.com, both linked from the Resources page).

## Ranked gaps and fixes
1. **The camera incident can't be staged remotely.** Test-plan §1.3 and §2, T6 and video 1:35–2:20 all assume a camera you control. The NAS sits at UGREEN, and the rules mention no camera at all. Fixes: (a) email support this week to ask whether a camera is attached to the assigned NAS, whether it records events, and whether staff could trigger motion at an agreed time; (b) Plan B: in the session, list the cameras and existing events first, then set the T6 window to cover real events; (c) Plan C: no cameras. Run T6 on the no-camera path (edge-cases.md already handles it) and re-cut the video to say "with cameras it adds a timeline". Write all three versions of the video narration now.
2. **T5 can't pass as planned.** §2 uploads every receipt, including r13 (e-reader), before T1, so the refresh test has nothing new to find. Hold r13 back and upload it only after the first save (v2: `upload-after-T7/`, refresh test T8).
3. **Timezone.** The window opens at 08:00 GMT. Check the NAS system timezone first thing (it is probably PT). EXIF dates carry no zone. In T6, give the window in the NAS zone or name the zone explicitly, and note it in the results table.
4. **Reset and backup.** score.py needs the inventory, the manifest and the Claim folder on your laptop. Download them after each test, plus screenshots and logs. Final backup by 07:00 GMT on D+1.
5. **Install path unknown.** Bring dist zip (10 KB, under the 10 MB limit), the raw SKILL.md and references to paste, and versioned rebuilds (v1, v2…).
6. **Missing checker.** test-plan §4 calls `node scripts/check-skill.mjs`, but there is no scripts/ folder in the repo. Add it or remove the line, and run validation before the day.
7. **Indexing delay.** Photo AI albums, OCR and document indexing may take a while to finish. Upload first, then install while it indexes, and run a smoke search before T1.
8. **Support hours.** 08:00 GMT is midnight PT. Expect replies after about 16:00 GMT, so leave risky steps and escalations for the afternoon.
9. **Connection resilience.** Have a wired connection, a phone hotspot, and a second device ready, with the remote client installed and tested once the instructions arrive.
10. **Recording.** You get one day for footage. Record the whole screen continuously with OBS at 1080p, and do separate clean "hero" takes of each script beat. Keep credentials and the URL bar out of frame. Narration and edits can be added afterwards.
11. **Upload size is trivial.** out/ is about 9 MB in total (v2.1.0 adds the Room Recall scenes and the 54-photo Timeline folder). Prepare `library-main.zip` (without r13) and a separate `r13`. Never upload photo-key.json or expected.json.

## Do this week
Email support with questions (connection method, cameras, Skill install, timezone, what is preinstalled). Fix gaps 2 and 6. Pre-split the upload bundles. Set up OBS scenes. Write the three versions of the video narration. Print this run sheet. Block out D and the morning of D+1 once the day is assigned.

## Run sheet (GMT, day D), updated for Skill v3.0.0 test numbering T1–T30 (see ../test-plan.md)
| Time | Action | Capture | If it fails |
|---|---|---|---|
| 07:30 | Laptop, OBS, hotspot ready | — | — |
| 08:00 | Log in; screenshot UGOS version, timezone, storage, camera list | Screenshots | Use hotspot; email support |
| 08:20 | Upload `nas-home/` (Photos/Home, Documents/Receipts, Statements, Insurance); let it index | — | Upload folders one by one |
| 08:45 | Install Skill v3.0.0 (Still Home) | Install screen | Paste SKILL.md and references manually |
| 09:15 | Smoke test, **check #1 first**: one ai-object-name search (laptop) and one ocr-contains search (TOTAL) on known photos; if both are empty while search-classify finds them, the object-typed value format is wrong (capability map fallback). Then receipt extract; does `meta` return GPS for IMG_0001? does scene search know "living room"? **Check #2**: does create-album-condition accept ocr-contains TOTAL (catalog lists file-type values)? If not, decline the receipts album in T7 (5 prompts, not 6). | Screenshots | Wait for indexing; note GPS field names |
| 09:20 | **T23** probe line, **T24** first proof (first run, before T10, no writes; do not say "skip policy") | Full recording | Note the probe results; continue with the fallbacks |
| 09:30 | **T10** burglary with no inventory (must run before any inventory is saved) | Full recording; download Claim folder | Note gaps, continue |
| 09:50 | Upload `upload-for-T13/` → **T30** edge case: fire with no inventory, Room Recall from everyday photos (tick "none"); then **delete IMG_0201–IMG_0206** so T1 does not see them | Full recording; paste the Room Recall list | Name the folder Photos/Home if scene search is empty |
| 10:15 | Confirm IMG_0201–IMG_0206 are gone; **T25** Tonight Check, **T1–T7, T22** inventory run (home-place question, timeline), policy check, specified-items list, save | Full recording; download inventory and list | Fix SKILL.md, install v3.0.x |
| 11:30 | Run `score.py inventory` locally; fix what fails | — | — |
| 12:30 | Break | | |
| 13:00 | Upload `upload-after-T7/` → **T8** refresh, **T28** Proof Check; **T21** decline; upload `upload-for-T19/` → **T19** Renewal Watch | Recording | — |
| 13:45 | Camera check → **T9/T27** burglary fast lane with inventory (Plan A, B or C) | Recording | Switch to Plan C (no cameras) |
| 14:45 | Upload `upload-for-T11/` → **T11** flood, no cameras | Recording | — |
| 15:30 | Replace vacuum receipt from `upload-for-T12/` → **T12** re-verify; **T20** empty/offline | Recording | — |
| 16:15 | Upload `upload-for-T13/` again → **T13/T26** Room Recall walk-through (fire); upload `upload-for-T14/` → **T14** (burglary, study); **T15** conservatory | Recording; paste each Room Recall list into a file for `score.py room` | Name the folder Photos/Home if scene search is empty |
| 17:00 | Upload `upload-for-T16/` → **T16–T18** inventory of Photos/Timeline only | Recording; download the inventory | — |
| 17:45 | Support window: raise any blockers | — | — |
| 18:15 | Hero takes of each script beat | Clean 1080p | Retake |
| 19:30 | Full backup and `score.py` PASS for every saved output | Results table | — |
| 20:00–06:00 | Buffer and retakes; sleep | — | — |
| 07:00 (D+1) | Final backup (access ends 07:59) | — | — |
After the day: edit the video, upload to YouTube, submit before 1 Dec 07:45 GMT.
