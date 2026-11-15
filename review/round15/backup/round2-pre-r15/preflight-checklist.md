# Preflight checklist, testing day (one page)

Tick each item and screenshot it. Every result goes in takes.md with the time in **NAS time and GMT**. The order of the day is in `test-plan.md`.

## At login (before any upload)
1. **NAS time zone.** Screenshot the NAS clock, its time zone and the date. Record the zone label and its offset from GMT. Then build or rebuild the incident bundles and fixtures with `STILLHOME_ZONE` and NAS-local windows (test-plan §1). Every loss window you type uses this zone.
2. **AI model setting.** Screenshot the assistant's model setting, local (on-device) or cloud, and the provider name if it is cloud.
   - Local: the "Nothing leaves your NAS (on-device model)" lines may be used.
   - Cloud: use the C lines that name the provider, and the neutral line "I won't change your files or send anything to anyone."
3. **Cameras.** Screenshot the camera list (ug-surveillance), with the count, status and whether there are any events.
4. **System Info.** Screenshot System Info (model, UGOS version, date) and the Skill install view, showing whatever name and version UGOS actually displays.

## After every upload
5. **Indexing check.** Do not run until indexing is done (except T33, which runs on purpose before indexing finishes).
   - The photo `health` / indexing status reports ready.
   - A Photos search finds one known new file by name.
   - Log the upload time, the ready time and how long it took.
   - After deleting IMG_0201–0206 (step 3), check the reverse: the search must **not** find them.

## Burglary default
- **The default burglary path uses no cameras:** path C (E4a, "No cameras are set up"), with no staged incident.
- Add a camera beat only if item 3 shows cameras with events inside the typed window. Even then, offer camera events only after the pack.

## Before the day ends
6. **Back up the logs and outputs.**
   - Back up every hour and after every scored test. This covers the chat exports, the Skill logs, the inventory files, every Claim folder (before any manual reset), Room Recall lists, the screenshots, the reset log and the footage.
   - Do the final backup **before 07:00 GMT on D+1**. Access ends at 07:59 GMT, the NAS is reset, and nothing can be recovered.
   - Check that the backup opens on the laptop and that `score.py` runs on it.
