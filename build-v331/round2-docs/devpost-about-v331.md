> **Find your protection gap tonight. Close it this weekend.** · **[Watch the 2m 53s Live Hardware Demo on YouTube](https://youtu.be/wvUBVWoQ0dk)** · **[GitHub Repo](https://github.com/OlsOls2/still-home)**
> - **Tonight Check, on day one (offline 12-item synthetic benchmark + live `iDX6011 Pro` laptop check).** *"If your home burned tonight, you could prove £12,584.92 for 10 of 12 items — with £4,598 exposed across 2 unspecified items over your £1,500 single-item limit (clause 4.2)."* Plus 3 weekend fixes and a 1-tap ready-to-check insurer email.
> - **EXIF Ghost-Gear & Live-Adapted PDF Hygiene (NAS-native).** Cloud messaging and social backups strip camera EXIF; your UGREEN NAS keeps it intact. Still Home promotes unphotographed phones, cameras, and lenses to first-class **Shot-at-Home** items via raw `camera_model`/`lens_model` EXIF (**EXIF Ghost-Gear**), anchors GPS-less mirrorless cameras via **±15 min cross-device timestamps**, and runs **live-adapted PDF metadata hygiene** (`ug-document metadata` `stat+extract-text`: `mtime`, `page_count`, `likely_scanned`, `ocr_needed`) plus chronology checks — degrading cleanly when UGOS Pro omits PDF Info-dict keys.
> - **Seen at home — inline 12-month strip.** `[■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■]` shows every month an item appeared at home directly in chat (`11 of 12 months`). GPS coordinates stay strictly inside `photo-agent`; only `"at home"`, `"at home (session-anchored)"`, `"elsewhere"`, or `"place not recorded"` ever leave the task.
> - **Room Recall (before or after a loss).** Scans everyday pre-incident room photos to separate listed items from background valuables you forgot (`2 you never listed: Soundbar, Stand mixer`). No inventory needed; `Added without a tick: 0`.
> - **4-Reply Burglary Fast Lane (`= 4 save prompts`).** Orchestrates all 5 Uliya experts — including a read-only `security-monitor-agent` camera check — re-verifies pre-loss SHA-256 fingerprints (`7 of 7 unchanged`), and saves a ready-to-check claim letter, schedule of loss, evidence index, and police serial list straight into File Manager.
> - **Adversarial Adjuster Simulator & 365-Day Property OS (v3.6.1, installed & live-verified on `iDX6011 Pro`).** Runs native deduplication (`scan-dedupe` / `file-workflow`) to prevent accidental duplicate-receipt double-counting, computes a quote-only **True Net Payout Waterfall** (`£2,199 → £1,500 cap → -£100 excess = £1,400 net · £799 total gap`), runs **`ug-filemgr mediainfo`** EXIF forensics, and checks **Pre-Trip Away-from-Home Bag Cover** (`+£199` over Clause 4.8) & **Home-Office Business Equipment Exclusions** (verbatim Clause 4.9) — plus additional year-round modes in `references/` (Deposit Shield, Background Photobomb Witness, Spec-Lock, Warranty Radar, Doorstep Delivery Chain, Resale Provenance).

---

## Inspiration

Insurance asks a brutal question on the worst morning of the year: **If your home burned tonight, what could you prove?**

Most households captured that proof years ago without meaning to — in everyday phone photos, PDF receipts, order screenshots, bank statements, and policy PDFs sitting on their NAS. Nobody has the energy to hunt through thousands of files after a fire or break-in, and most people only discover their policy's single-item limit *after* an insurer caps their payout.

Walk-through inventory apps demand hours of filming every cupboard. Cloud AI scanners demand uploading your private home interiors and financial statements to a third party — and cloud/social backups strip camera EXIF. **Still Home** works on day one from the files already on your UGREEN AI NAS: zero walk-throughs, zero spreadsheets, and zero forced cloud uploads.

### Beyond Basic Photo+Receipt Inventories (Why Still Home Stands Apart)
- **Proves stolen devices that never appeared in a photo (EXIF Ghost-Gear) & rescues background sightings (Photobomb Witness):** Basic inventory skills only scan objects deliberately photographed. Still Home mines raw unstripped NAS EXIF (`camera_model` + `lens_model`) to prove ownership of stolen phones/cameras solely from photos they *took*, AND mines candid family/pet photos for accidental background sightings with **zero face recognition**.
- **Adversarial Adjuster Simulator + 365-Day Everyday Property OS (v3.6.1):** Goes far beyond disaster-day spreadsheets — runs native `ug-filemgr scan-dedupe` (Duplicate-Claim Fraud Shield) + **True Net Payout Waterfall**, **Pre-Trip Bag Cover Check** (Clause 4.8), **Home-Office Business Trap** (Clause 4.9), **Move-In/Move-Out Deposit Shield**, **Anti-Lowball Spec-Lock** (`ug-filemgr mediainfo`), **Warranty Radar**, and **Ready-to-Sell Provenance Cards**.
- **All 5 of 5 Uliya experts live-verified on `iDX6011 Pro`:** Combines on-device `ug-photo vision-vlm` **Room Recall** (`Added without a tick: 0`), **`security-monitor-agent`** burglary/package checks, `ug-filemgr scan-dedupe` + `mediainfo`, and verified **`knowledge-agent save-text`** writes behind UGOS Pro's real `Ask each time` `[Decline / Allow once]` gate.
- **Open reproducible verification:** `check-skill.mjs` `static-pass (0/0/0)` across 19 files & 38 catalog-verified actions + 60-second offline scripted harness + 8 cropped real hardware Proof Plates.

---

## What It Does (v3.6.1 — Installed & Verified Live on UGREEN iDX6011 Pro)

1. **First Proof + EXIF Ghost-Gear (Reads Only)**
   Ask `"If my home burned tonight, what could I prove? Start with my laptop."` Still Home delivers immediate proof before saving a single byte:
   - **12-month at-home strip inline:** `Seen at home: 11 of 12 months` (`N D J F M A M J J A S O` / `■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■`)
   - **Receipt & policy limit check:** `£2,199.00 · Northgate Electronics · Over £1,500 single-item limit (clause 4.2), not specified`
   - **EXIF Ghost-Gear (Shot at Home):** Promotes unphotographed smartphones, cameras, and prime lenses (`Aurelle Phone 15 Pro`) to first-class items proved solely by the raw unstripped camera EXIF of the home photos they took.
   - **Cross-Device ±15 Min Session Anchoring:** Proves GPS-less mirrorless cameras and indoor shots were `at home (session-anchored)` by matching EXIF timestamps to a GPS-tagged home photo within 15 minutes — while keeping all raw GPS coordinates quarantined inside `photo-agent`.

2. **Money-First Tonight Check, Pre-Loss Forensic Stress-Test & 1-Tap Fix**
   - Uses `photo-agent object-albums` to discover items cleanly, finds photographed receipts anywhere in Photos by OCR text (`IMG_0021.jpg`), and surfaces bank statement lines for manual confirmation (`Check ?`).
   - Leads with **provable total (`£12,584.92`) + exact currency exposed tonight (`£4,598` across 2 unspecified over-limit items; `£5,626.99` unspecified valuables vs `£5,000` clause 4.4 limit)**.
   - Runs **Live-Adapted PDF Hygiene** via `ug-document metadata` (`stat+extract-text`: `mtime`, `page_count`, `likely_scanned`, `ocr_needed`, `warnings`) and photo/receipt chronology checks — degrading cleanly when UGOS Pro omits PDF Info-dict keys rather than inventing forensic alerts.
   - Delivers **3 ranked weekend fixes**, Proof Score (`83% → 92%` on one confirmation), and **1-tap `"draft insurer email"`**.
   - **Quick Save default** (folder + clean Markdown inventory split to stay under 8,000 chars per call; tagging originals and creating a Photos album are clean opt-ins). Original file contents are never modified or moved.

3. **4-Reply Burglary Fast Lane (All 5 Uliya Experts)**
   - **Reply 1:** What happened and when (typed or optional voice note via `audio-transcription`).
   - **Reply 2:** Confirm stolen items, window, and calm 4-bullet theft first-hours checklist (with quoted notification date).
   - **Reply 3:** Crime reference number or `"later"`.
   - **Reply 4:** `"yes, save"` (`1 folder + 3 documents = 4 save prompts`, links-only default; `"with copies"` opt-in).
   - **Nothing is drafted, written, or prompted before Reply 4.** During save, Still Home drafts the letter, creates the claim folder, re-hashes every Slim exhibit against its pre-loss SHA-256 baseline (`7 of 7 files unchanged`), runs a read-only `security-monitor-agent cameras` check (0 extra prompts; post-pack `04-camera-events` timeline opt-in when cameras exist), and writes `01-claim-letter`, `02-evidence-index`, and `03-incident-record` into `HomeInventory/Claims/Claim-YYYY-MM-DD/`.

4. **Room Recall (Before or After a Loss)**
   - Runs `search-screen` (`category=scene`) with `search-classify` and 2-object intersection fallbacks, drops post-loss and away-from-home photos before any vision call, and groups detected objects into **On your inventory ✓**, **Seen in your photos, not on your inventory +**, and **Unsure ?**.
   - `Added without a tick: 0` — nothing ever enters a claim without explicit user confirmation.

5. **Proof Check & Renewal Watch**
   - Monthly delta checks (`"What changed since my last check?"`) and year-over-year policy comparisons flagging silent limit drops (`£2,500 → £1,500`) against your saved items. Supports UK (£ / excess) and US ($ / deductible) plus multi-home labels.

---

## Architecture & Safety (Pure Markdown Uliya Skill)

- **Format:** Pure Markdown (`SKILL.md` + 18 linked `references/`), **100,521 B (`98.2 KiB`) ZIP**, 38 catalog-verified actions across 7 CLIs, zero scripts or binaries.
- **Official Checker (`Uliya Skill Kit v0.8.0`, catalog `2.2.0`):** **`static-pass` — 0 errors, 0 warnings, 0 info, 0 CRLF**.
- **All 5 Uliya Experts:** `photo-agent`, `file-agent`, `document-agent`, `knowledge-agent`, and `security-monitor-agent`.
- **Hard Safety Gates:** Ironclad pre-write consent gate (non-consent phrases like `"I don't know"` or `"you choose"` never write); stateless-expert verbatim data passing; POSIX single-quote escaping; prompt-injection defense; zero face/identity/plate recognition; GPS coordinates strictly quarantined inside `photo-agent`; ≤10-file `stat`+`sha256sum` batch cap; off-NAS backup reminder after every save.

---

## Measured Results on Real UGREEN iDX6011 Pro Hardware

All testing uses an open, reproducible synthetic UK Victorian mid-terrace household (31 raw-smartphone-style synthetic photos in `Photos/Home/`, invented shops/products, zero real personal data — full generator & scorer open on GitHub):

| Metric | Live Result on `iDX6011 Pro` (`Qwen 3.5 35B` Local) & Open Benchmark |
|---|---|
| **Hardware & Model** | UGREEN iDX6011 Pro AI NAS (`UGOS Pro 1.21.1.0016`, `Qwen 3.5 35B` 100% on-device local + 3.5 GB Photos AI) |
| **Static Check (`check-skill.mjs`)** | `static-pass` (`0 errors, 0 warnings, 0 info`) |
| **Skill Hub & Package** | Published & live as `10146894/home-inventory-claim-pack` **`v3.6.1`** (verified `200 SUCCESS` on `api-us.ugnas.com` + **installed natively inside Uliya on `iDX6011 Pro` with `code: 0`**; `100,521 B`, 19 pure-LF files, 38 actions) |
| **Live Uliya Experts Verified** | **5 of 5 Uliya experts live on hardware:** `photo-agent` (`meta`, `search-screen`, `vision-vlm`), `document-agent` (`qa`, `metadata`), `file-agent` (`sha256sum`, `mkdir`, `scan-dedupe`, `mediainfo`), `knowledge-agent` (`save-text`), `security-monitor-agent` (`cameras`) |
| **Adversarial Adjuster Red-Team (Live NAS)** | **Verified live (`v3.6.1` installed):** `file-workflow` / `ug-filemgr scan-dedupe` (`0` duplicates) + `ug-filemgr mediainfo` (`Aurelle Phone 15 Pro`, `Kestrel K4`, `1200×900`) + `sha256sum` (`4197824b...`) + **True Net Payout Waterfall** (`£2,199 → £1,500 cap → -£100 excess = £1,400 net · £699 cap shortfall + £100 excess = £799 total gap`) |
| **365-Day Pre-Trip & Home-Office Trap (Live NAS)** | **Verified live (`v3.6.1`):** flagged **`+£199` over Clause 4.8** (`£2,000` Away-from-Home cap) + verbatim **Clause 4.9** business-equipment exclusion + 3-line Offline Trip Emergency Card (`read_errors: 0`, `local_only: true`) |
| **Burglary Check (Live NAS)** | **`2m 35s`** (3 experts): extracted policy limits (`£1,500` single-item → **`+£699` over-limit** verdict on `£2,199` laptop), SHA-256 `4197824be213b6c8...`, `ug-surveillance cameras` socket check |
| **Room Recall `vision-vlm` (Live NAS)** | **`1m 55s`** (2 photos): on-device VLM spotted wristwatch & laptop across `IMG_0002.jpg`/`IMG_0003.jpg` and returned a clean confirmation tick-list with **0 files written** |
| **EXIF Ghost-Gear (Live NAS)** | **Verified live:** `ug-photo meta` natively returns `camera_model: "Aurelle Phone 15 Pro"`, `lens_model: "Aurelle 24mm f/1.8"`, `create_timestamp` |
| **PDF Metadata Hygiene (Live NAS)** | **`~50s`:** `ug-document metadata` returns `stat+extract-text` (`mtime`, `page_count: 1`, `likely_scanned: false`, `ocr_needed: false`, `warnings: []`) |
| **Zero-Trust Write & Verified Save (Live NAS)** | **Verified live:** every `mkdir`/`save-text` pauses on UGOS Pro's `Ask each time` (`[Decline / Allow once]`); `ug-knowledge save-text` returns `verified: true, safety.sourceUnchanged: true` on `02-evidence-index.md` |
| **Offline Mock-NAS & Scorer Suite** | `run.py --scenario tonight --scripted`: **PASS** (`16/16` transcript, `26/26` inventory, `0` catalog violations); `T12` tamper & `T31` prompt-injection blocked (`0` writes/deletes) |

---

## Links & Transparency

- **GitHub Repository (Skill ZIP + Open Synthetic Benchmark + Scorer):** `https://github.com/OlsOls2/still-home`
- **Disclosure:** All demo photos, receipts, bank statements, and policies belong to an open, 100% synthetic household created specifically for reproducible testing; zero real personal data appears anywhere in the Skill, Proof Plates, or video.
