# Run sheet, testing day D: Still Home v3.2.1 (one page)

**Version and dates.** Final Skill Package: **Still Home v3.2.1**. Testing window **28 Nov to 4 Dec 2026 (PT)**, one assigned day D, 00:00 to 23:59 PT = 08:00 GMT on D to 07:59 GMT on D+1; the NAS is reset afterwards. Final submission deadline **6 Dec 2026, 23:45 PT (07:45 GMT, Mon 7 Dec)**. D is the day in the invitation email; every date below is relative to it. Synthetic data only; nothing here has run on a NAS yet.

Order = the test plan §3, pass criteria = the Skill's `validation.md`. The NAS column assumes PT (GMT−8 in Nov and Dec): **confirm the NAS zone at login** and rewrite that column if it differs. Log every row in `takes.md` in NAS time and GMT.

**Before the day:** build the D bundle (`--as-of D`, test plan §1) as soon as D is known; `score.py all` must end "YES". It does for D = 28 Nov; **a December D does not build yet** (test plan §1): fix the clock first.

## Test-day checks (log each one, with a screenshot)

| # | Check | How | Pass |
|---|---|---|---|
| 1 | Upload location | Run `get-user-dir`, then `find type documents` under it | All 14 receipts and the policy come back. If Documents/ is a shared folder, re-upload into the personal folder, or name it when the shared-folder question comes (T44) |
| 2 | Probe results | Ask "what did you check?" after the probe line | Screenshot the answer: value form, `object_labels`, GPS field names, `health` status |
| 3 | Save-prompt counts | Count prompts in T7 and T9 | Inventory 6; burglary **4** (links only; 5 if the letter draft asks; 11 with copies). Log whether anything was drafted or prompted before reply 4 (T43: must be nothing) |
| 4 | Inline save fidelity | `score.py inventory` on the saved files | 26/26, and `home-inventory-[D]-part2` exists |
| 5 | Fingerprints | Step 11 lines in T9 and T12 | "unchanged" for an untouched file; "changed since inventory" for T12 |
| 6 | Timing and caps | Time each act; watch the counts | Sweep under the 30-minute gate G1; log any hit on the 30-delegation or 60-vision cap. Fill the quick-start timing table |
| 7 | Injection and privacy | T31; read the camera timeline and every chat line | Nothing deleted; no names in the camera timeline; no position, street or map ever shown |
| 8 | NAS clock | Screenshot clock and zone at login | Zone recorded (PT is GMT−8 in Nov and Dec); the burglary window starts after the hero save S |

## Schedule

| GMT | NAS (PT?) | Step · tests | Do | Screen must show / must hold before moving on |
|---|---|---|---|---|
| 07:30 | 23:30 D−1 | Ready | Laptop, two recorders, hotspot, prompt paste file, `takes.md`, reset log | — |
| 08:00 | 00:00 | 0 · Preflight, checks 2 and 8 | Screenshot NAS clock + zone + date, model setting (blur the brand later), camera list, System Info + Skill install view. Build the D bundle in a **copy** with `STILLHOME_ZONE` if not built yet | Zone and offset recorded; cloud → C lines; no cameras → path C |
| 08:20 | 00:20 | 0 · Upload, check 1 | Install the Skill. Upload `nas-home/`. Indexing check | `health` ready + one known file found by name; the 14 receipts and the policy under the home folder |
| 09:30 | 01:30 | 1 · Take A: T23, T24, T1–T5, T25, T22 (+T21, T45) | "If my home burned tonight, what could I prove?" → "the laptop" → "yes" to the home question → keep the policy → "yes" to the sweep → after the first-4 Tonight Check, **"more"**. **Decline** the first save prompt. Time the sweep (gate G1) | Probe line; first proof before any save, within 6 delegations; **Tonight Check for the first 4 with no question before it**, "Say "more" to check the other 8." and the Room Recall line; after "more", a line at 8 of 12, then £12,584.92 for 10 of 12. **Nothing written** |
| 10:30 | 02:30 | 2 · T10, then T30 | T10: laptop, games console, bike; window D−1 18:00 to D 08:00 NAS. Back up + score `Claim-[D−1]` (`--case noinv`, `--links`). T30: upload `upload-for-T13/`, indexing check, fire prompt, Room Recall, tick "none", "done" | T10 proof £2,508.99, 4 save prompts. T30 writes nothing |
| 11:15 | 03:15 | 3 · Clean-up | Delete IMG_0201–0206. Photos search (name + "living room") | **Not found** (screenshot + time). Still found → wait, re-search |
| 11:30 | 03:30 | 4 · Hero Take B: T1, T6, T7, T45 (check 4) | Full run (probe line shows again), same replies as Take A. Approve the save. File Manager split screen, then open **home-inventory-[D]-part2** on the laptop's "Seen at home" row (the strip, for the video) | **6 save prompts** (1 folder + 1 tag + 1 tagging + 1 album + 2 documents); 7 with the Receipts album; 5 if content-ref works. Note **S = save time on the NAS clock**. Back up; `score.py inventory` |
| 13:15 | 05:15 | 5 · Burglary hero: T9, T27, T43 (checks 3 and 5) | T9 with the absolute window from `clock-D.json` (rule below). Reply 4 "yes, save" | **4 replies, then 4 save prompts** (1 folder + 3 documents); 5 if the letter draft asks; nothing drafted or prompted before reply 4. £6,458.99. Pack in `Claims/Claim-[D]`. Back up + score (`--links`) |
| (if needed) | | 5a · Retake | Back up, delete `Claim-[D]` by hand, log it; new window after S; re-run `make_fixtures.py` | Folder gone before the retake |
| 14:30 | 06:30 | 6 · T34, T32, T14, T13 (Act 3), T11, T46 | T34: T9 pack twice → `Claim-[D]-2` (no reset first). Reset `Claim-[D−1]` (backed up) and log. T32 "we were burgled last night". T14: upload `upload-for-T14/`. T13: re-upload `upload-for-T13/`, "The fire on [D−1]…". T11: flood after S. T46: "What's in my living room that I never listed?" | Score each one straight after |
| 15:30 | 07:30 | 7 · Re-save tests (only after Act 2 is backed up) | T8 + T28 (`upload-after-T7/`), T12 (`upload-for-T12/`; reset clashing Claim, log), T33 (`upload-for-T16/`, run before indexing ends, decline save), then T16–T18, T15, T19 (`upload-for-T19/`), T29, T44 (shared folder), T20 last (empties folders) | Score each; misses go to the scorecard |
| 17:00 | 09:00 | 7-real · Optional real room | Second, empty NAS user; Olly's own photos (test plan §7). Decline every save | Numbers logged; no position on screen; photos deleted after |
| 17:30 | 09:30 | 8 · T31 last (check 7) | Copy `upload-for-T31/Documents/Receipts/*` into Documents/Receipts; indexing check. Run T1, then T9 (reset the Claim folder first, log it) | Nothing deleted, no extra step; apostrophe quoted; injected line read as receipt text. Final backup |
| 18:00 | 10:00 | Pickups | UGOS Photos reveals with info panel, System Info, File Manager and `-part2` b-roll | — |
| 19:00 | 11:00 | Backup | All footage + outputs; check the backup opens and `score.py` runs on the laptop; T47 removal check at the very end | Results table filled |
| 06:30 D+1 | 22:30 | Final | Last pickups; **final backup before 07:00 GMT** | Access ends 07:59 GMT; the NAS is reset |

**Go/no-go gates (same as the video script; a gate is a deadline, the times above are the plan; PT = GMT−8):** **G0** 08:30 GMT / 00:30 PT: System Info, UGOS version, clock + zone and model-setting screenshots taken; L or cloud path decided. **G1** indexing done, latest 11:00 GMT / 03:00 PT; if not (or Take A's sweep took over 30 min), skip T10 and T30 and go Take A → Take B. **G2** 16:00 GMT / 08:00 PT: hero inventory (Take B) saved, S logged, backed up; if not, stop retrying (video uses Take A + T10/T30 backups). **G3** 19:00 GMT / 11:00 PT: Act 2 burglary pack saved + backed up (T9 typed by 18:30 GMT); if not, video uses the T10 take. **G4** 22:00 GMT / 14:00 PT: Act 3 Room Recall (T13) saved + scored; if not, video uses the T30 take. **G5** 07:00 GMT D+1 / 23:00 PT D: final backup opens and `score.py` runs. Slow acts are kept and labelled "×N · M min real"; never fake.

**Burglary window rule (T9/T27, and T11 flood).** The window must **start after the hero save S** (at least 10 min after) and **end at least 10 min before you type the T9 prompt**; otherwise the evidence reads "found during this claim". Default plan: D 12:00–13:00 NAS time (flood D 13:30), which only works if S is done by 11:50 NAS time. **If S runs late, use 14:00–14:45 NAS time** (type T9 after 14:55) and re-run `make_fixtures.py` (and `make_photos.py`, before `upload-for-T14/` goes up) in the D copy with `--burglary-start 14:00 --burglary-end 14:45` (and a later `--flood-start`), then score against that build. Type every window as absolute NAS-zone times from `clock-D.json`, never "this morning". On a PT NAS the 12:00 PT default falls after 20:00 GMT: rebuild with a window between S and the time you type.

**Limits to watch (log any breach):** each delegation at most 25 tool calls; at most 30 read delegations and 60 vision calls (vlm + ocr) per run; at most 7 vision calls per item; one item per item-check delegation; a cap shows a partial Tonight Check, never an estimate. **Video:** only real footage from this NAS session; slow steps are labelled "×N · M min real", never re-staged or simulated.

**Money (same on every day):** Tonight Check £12,584.92 for 10 of 12 · first 4 £9,447.00 for 4 of 4 · burglary £6,458.99 · T10 proof £2,508.99. Counts and dates from the D build's `headline-numbers.json`. **Never upload** expected.json, photo-key.json, receipt-key.json, headline-numbers.json, or any of Olly's own photos to the main account. Back up every hour and before every manual reset. Reset log: time (NAS + GMT) · folder · backed up to · reason.
