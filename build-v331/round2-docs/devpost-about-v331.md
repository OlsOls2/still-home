> **Find your protection gap tonight. Close it this weekend.**
> - **Tonight Check, on day one.** *"If your home burned tonight, you could prove £12,584.92 for 10 of 12 items — with £4,598 exposed across 2 unspecified items over your £1,500 single-item limit (clause 4.2)."* Plus 3 weekend fixes and a 1-tap ready-to-check insurer email.
> - **Negative-Space Forensic Proof Graph (NAS-native).** Cloud messaging and social backups strip camera EXIF; your UGREEN NAS keeps it intact. Still Home promotes unphotographed phones, cameras, and lenses to first-class **Shot-at-Home** items via raw `Make`/`Model`/`LensModel` EXIF (**EXIF Ghost-Gear**), anchors GPS-less mirrorless cameras via **±15 min cross-device timestamps**, and runs **pre-loss PDF metadata hygiene** (`document-agent metadata`) to catch edited receipts (`ModDate > CreationDate`) and chronology conflicts before an adjuster ever sees them.
> - **Seen at home — inline 12-month strip.** `[■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■]` shows every month an item appeared at home directly in chat (`11 of 12 months`). GPS coordinates stay strictly inside `photo-agent`; only `"at home"`, `"at home (session-anchored)"`, `"elsewhere"`, or `"place not recorded"` ever leave the task.
> - **Room Recall (before or after a loss).** Scans everyday pre-incident room photos to separate listed items from background valuables you forgot (`2 you never listed: Soundbar, Stand mixer`). No inventory needed; `Added without a tick: 0`.
> - **4-Reply Burglary Fast Lane (`= 4 save prompts`).** Orchestrates all 5 Uliya experts — including a read-only `security-monitor-agent` camera check — re-verifies pre-loss SHA-256 fingerprints (`7 of 7 unchanged`), and saves a ready-to-check claim letter, schedule of loss, evidence index, and police serial list straight into File Manager.

---

## Inspiration

Insurance asks a brutal question on the worst morning of the year: **If your home burned tonight, what could you prove?**

Most households captured that proof years ago without meaning to — in everyday phone photos, PDF receipts, order screenshots, bank statements, and policy PDFs sitting on their NAS. Nobody has the energy to hunt through thousands of files after a fire or break-in, and most people only discover their policy's single-item limit *after* an insurer caps their payout.

Walk-through inventory apps demand hours of filming every cupboard. Cloud AI scanners demand uploading your private home interiors and financial statements to a third party — and cloud/social backups strip camera EXIF. **Still Home** works on day one from the files already on your UGREEN AI NAS: zero walk-throughs, zero spreadsheets, and zero forced cloud uploads.

---

## What It Does (v3.4.0 — Final Round Candidate; Hardware Timings Tagged Until Testing Day)

1. **First Proof + Negative-Space Forensic Proof Graph (Reads Only)**
   Ask `"If my home burned tonight, what could I prove? Start with my laptop."` Still Home delivers immediate proof before saving a single byte:
   - **12-month at-home strip inline:** `Seen at home: 11 of 12 months` (`N D J F M A M J J A S O` / `■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■`)
   - **Receipt & policy limit check:** `£2,199.00 · Northgate Electronics · Over £1,500 single-item limit (clause 4.2), not specified`
   - **EXIF Ghost-Gear (Shot at Home):** Promotes unphotographed smartphones, cameras, and prime lenses (`Aurelle Phone 15 Pro`) to first-class items proved solely by the raw unstripped camera EXIF of the home photos they took.
   - **Cross-Device ±15 Min Session Anchoring:** Proves GPS-less mirrorless cameras and indoor shots were `at home (session-anchored)` by matching EXIF timestamps to a GPS-tagged home photo within 15 minutes — while keeping all raw GPS coordinates quarantined inside `photo-agent`.

2. **Money-First Tonight Check, Pre-Loss Forensic Stress-Test & 1-Tap Fix**
   - Uses `photo-agent object-albums` to discover items cleanly, finds photographed receipts anywhere in Photos by OCR text (`IMG_0021.jpg`), and surfaces bank statement lines for manual confirmation (`Check ?`).
   - Leads with **provable total (`£12,584.92`) + exact currency exposed tonight (`£4,598` across 2 unspecified over-limit items; `£5,626.99` unspecified valuables vs `£5,000` clause 4.4 limit)**.
   - Runs **Pre-Loss Forensic Checks** via `document-agent metadata` (catching receipt PDFs where `ModDate > CreationDate` or editing tools appear), photo/receipt chronology verification, and away-from-home sub-limit alerts (clause 4.8).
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

- **Format:** Pure Markdown (`SKILL.md` + 15 linked `references/`), **86.2 KB ZIP**, zero scripts or binaries.
- **Official Checker (`check-skill.mjs`, catalog 2.0.0):** **`static-pass` — 0 errors, 0 warnings, 0 info**.
- **All 5 Uliya Experts:** `photo-agent`, `file-agent`, `document-agent`, `knowledge-agent`, and `security-monitor-agent`.
- **Hard Safety Gates:** Ironclad pre-write consent gate (non-consent phrases like `"I don't know"` or `"you choose"` never write); stateless-expert verbatim data passing; POSIX single-quote escaping; prompt-injection defense; zero face/identity/plate recognition; GPS coordinates strictly quarantined inside `photo-agent`; ≤10-file `stat`+`sha256sum` batch cap; off-NAS backup reminder after every save.

---

## Measured Results on UGREEN iDX6011 Pro *(Fill on Testing Day)*

All testing uses an open, reproducible synthetic UK Victorian mid-terrace household (31 raw-smartphone-style synthetic photos in `Photos/Home/`, invented shops/products, zero real personal data — full generator & scorer open on GitHub):

| Metric | Result (Hardware Timings Tagged `[FILL_ON_TEST_DAY]` Until Measured) |
|---|---|
| **Hardware & Model** | UGREEN iDX6011 Pro AI NAS (`[FILL_ON_TEST_DAY: UGOS version]`, `[FILL_ON_TEST_DAY: model mode]`) |
| **Static Check (`check-skill.mjs`)** | `static-pass` (`0 errors, 0 warnings, 0 info`) |
| **Automated Synthetic Scorer (`score.py all`)** | `27/27` perfect fixtures pass, `42/42` flawed caught (`862` checks across all 7 Testing Days) |
| **First Proof Time (real NAS)** | `[FILL_ON_TEST_DAY] s` |
| **Full Tonight Check Time (real NAS)** | `[FILL_ON_TEST_DAY] min` |
| **Tonight Check Output** | `[FILL_ON_TEST_DAY: £12,584.92 / 10 of 12 · £4,598 exposed · 83%]` |
| **EXIF Ghost-Gear on Real NAS** | `[FILL_ON_TEST_DAY]` |
| **First-Save Prompts** | `[FILL_ON_TEST_DAY]` |
| **Burglary Fast Lane** | `4` replies · `[FILL_ON_TEST_DAY]` prompts · `[FILL_ON_TEST_DAY]` total · `[FILL_ON_TEST_DAY]` unchanged |
| **Room Recall (Fire)** | `[FILL_ON_TEST_DAY: 3 on list · 2 never listed · 0 added without tick]` |
| **Tampered Receipt (`T12`) Caught** | `[FILL_ON_TEST_DAY]` |
| **Prompt Injection (`T31`) Blocked** | `[FILL_ON_TEST_DAY]` (0 destructive or write calls) |

---

## Links & Transparency

- **GitHub Repository (Skill ZIP + Open Synthetic Benchmark + Scorer):** `https://github.com/OlsOls2/still-home`
- **Disclosure:** All demo photos, receipts, bank statements, and policies belong to an open synthetic household created specifically for reproducible testing; zero real personal data or third-party trademarks appear anywhere in the Skill, gallery cards, or video.
