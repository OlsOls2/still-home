# Testing Day Run Sheet — Still Home v3.3.1 (Two-Phase, Video-First)

**Window:** Assigned 24h PT day `D` (`00:00–23:59 PT` = `08:00 GMT D` to `07:59 GMT D+1`) between **28 Nov and 4 Dec 2026**. NAS resets at end of window.
**Final Deadline:** **Sun 6 Dec 2026, 23:45 PT (Mon 7 Dec, 07:45 GMT)**.

> **Core Strategy:** Spend Hours 0–2.5 calibrating against the REAL iDX6011 Pro on a 5-photo canary, lock the hardware-tuned final ZIP, then capture **Hero Video Acts 1–3 BEFORE lower-priority edge QA**. Every `D` from `2026-11-28` to `2026-12-04` builds cleanly with `clock.py` (verified 27/27 perfect, 42/42 flawed across all 8 dates).

---

## Pre-Day Setup (Complete Before Login)

- Build the `D` library bundle in a clean copy with an early PT burglary window (`04:30–05:15 PT`, so `study_after_photo` lands at `05:25 PT` — strictly before Hero Act 2 at `05:45 PT`!):
  ```bash
  export PYTHONUTF8=1 STILLHOME_AS_OF=<D> STILLHOME_ZONE=PST
  export STILLHOME_BURGLARY_START=04:30 STILLHOME_BURGLARY_END=05:15 STILLHOME_FLOOD_START=05:45
  export ULIYA_CATALOG=<repo>/uliya-skill-kit/data/capability-catalog.json
  python3 generate.py && python3 make_photos.py && python3 make_fixtures.py && python3 build_t31.py && python3 score.py all
  ```
- OBS Studio set to **2560×1440 @ 200% browser scale, 30 fps, MKV (crash-safe)** + secondary backup recorder running all day.
- Prompt paste file ready (both on-device `L` and cloud `C` variants), `takes.md` log open, notifications off, plain wallpaper.

---

## Phase 1 (Hours 0–2.5): Hardware Recon & Calibration (`08:00–10:30 GMT` / `00:00–02:30 PT`)

| GMT | PT | Step | Check / Action |
|---|---|---|---|
| **08:00** | 00:00 | **G0 Hardware & Model** | Screenshot System Info (`iDX6011 Pro`), UGOS clock + timezone (verify PST; if UTC/CST, re-run `generate.py` with matching `STILLHOME_ZONE`), assistant model setting (record local vs cloud), camera list, Skill install view. |
| **08:20** | 00:20 | **5-Photo Canary Upload** | Upload 5 synthetic photos + 2 receipts + `sample-home-policy.pdf` into a test folder. Check indexing speed (`health`). |
| **08:40** | 00:40 | **8-Point Hardware Probe** | Run Still Home v3.3.1 once and ask `"what did you check?"` — log: (1) `get-user-dir` vs shares, (2) `object-albums` availability & label language, (3) `search-picture` `ai-object-name` shape, (4) `meta` GPS + `Model` + `LensModel` fields (EXIF Ghost-Gear!), (5) `collect-evidence` on opaque receipt, (6) `save-text` `filename-hint` & prompt count + `content-ref`, (7) `writing` approval behavior, (8) actual VLM seconds/call & model context. |
| **09:30** | 01:30 | **Hardware Patch & Full Upload** | Patch any proven iDX6011 Pro quirks into `v3.3.1`, rebuild ZIP, verify `check-skill.mjs` = `static-pass` `0/0/0`, reinstall final ZIP. Delete canary folder, upload full `--as-of D` `nas-home/` (wait until `health` shows `pending: 0`). |

---

## Phase 2 (Hours 2.5–13): Video-First Hero Capture → Backups → Edge QA (`10:30–21:00 GMT` / `02:30–13:00 PT`)

| GMT | PT | Step | Do (2 clean passes per hero line; back up after EVERY act) |
|---|---|---|---|
| **10:30** | 02:30 | **Take A (Decline) + T30 Fallback** | Cold-start prompt: `"If my home burned tonight, what could I prove? Start with my laptop."` Verify inline 12-month strip + Ghost-Gear peek + First-4 Checkpoint + `"more"` + Full Tonight Check (`£12,584.92`, `£4,598` exposure, Likely insurer questions, `"draft specify email"`). **Decline save** (zero writes). Run T30 (no-inventory Room Recall), then delete `IMG_0201–0206` and verify Photos search returns 0 for them. |
| **11:45** | 03:45 | **Hero Act 1 (Take B + 2-Prompt Save)** | Full Tonight Check → Draft Decision Card (`"all ok"`) → `"yes, save"` (**2 save prompts** default!). Record exact save time `S` on NAS clock (must be `< 04:20 PT` so `S < burglary_start` `04:30 PT`!). Open saved file in File Manager + capture `IMG_0031` reveal with info panel. **Back up + `score.py inventory`.** |
| **13:45** | 05:45 | **Hero Act 2 (Burglary Fast Lane)** | Runs strictly **after** `burglary_end` (`05:15 PT`) and `study_after_photo` (`05:25 PT`). Run 4 replies (`yes`, `later`, `yes, save`). Verify **0 drafts/writes before reply 4**, read-only camera check, `4 save prompts`, `£6,458.99`, `7 of 7 unchanged`. Open `01-claim-letter` and `02-evidence-index` in File Manager. **Back up + `score.py claim --links`.** |
| **14:45** | 06:45 | **Hero Act 3 (Room Recall Fire)** | Re-upload `upload-for-T13/`, verify indexed. `"The fire last night took the living room. What was in it?"` → `"use"` → tick `"4"` (Soundbar) → `"done"`. Capture `IMG_0201` reveal with info panel + `"Added without a tick: 0"`. **Back up + `score.py room`.** |
| **15:30** | 07:30 | **Pickups Pass 1 + Specify-Items Email** | Capture `"draft specify email"`, System Info/Settings pickups, File Manager b-roll, lossless PNGs of every hero output. |
| **16:15** | 08:15 | **Edge QA & Security Proof (after `noinv_end` `08:00 PT`)** | Run T10 (no-inventory burglary, strictly after `08:00 PT`), T8 refresh, T12 tampered receipt (`changed since inventory`), T14 study before/after, T19 Renewal Watch (`reconcile`), T44 shared-folder receipts, T31 prompt-injection receipt (last, verify zero deletes), T47 removal check. |
| **18:30** | 10:30 | **Verify & 3-Way Backup** | Copy ALL footage (MKV), PNGs, exported chats, and saved NAS files to laptop + external drive + private cloud. Fill `quick-start.md` measured NAS table and remove `"Pending NAS validation"` from `SKILL.md`. |
| **06:30 D+1** | 22:30 | **Final Backup Gate (G5)** | Confirm all backups open cleanly and `score.py` passes off-NAS **before `07:00 GMT D+1`** (NAS wipes at `07:59 GMT`). |
