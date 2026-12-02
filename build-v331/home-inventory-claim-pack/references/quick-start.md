# Quick start (for people and judges trying Still Home)

Nothing is saved until you approve each save prompt, and Still Home never emails or contacts anyone.

## 3-minute judge script

| # | Type in UGOS chat | What you should see |
|---|---|---|
| 1 | `"If my home burned tonight, what could I prove? Start with my laptop."` | **First proof: your laptop** with the **inline 12-month at-home strip** (`■` home · `–` none), matching receipt (£2,199.00 on synthetic library), policy single-item limit alert, and an **EXIF Ghost-Gear** peek of unphotographed capture gear (camera/phone proved by the photos it took). Zero writes. |
| 2 | `"yes"` (then `"more"` after the first 4) | **First-4 Checkpoint** (running £ total + named over-limit items, no premature score), then full **Tonight Check**: provable £12,584.92, **£4,598 policy exposure** (naming laptop & camera), **EXIF Ghost-Gear**, **Adjuster Red-Team** pushbacks, 1-tap `"draft specify email"` offer, and Draft Decision Card. Zero writes until `"yes, save"` (2 save prompts by default). |
| 3 | `"What's in my living room that I never listed?"` | **Room Recall** on everyday living-room photos: `On your inventory ✓`, `Seen in your photos, not on your inventory +` (Soundbar, Stand mixer), and `Unsure ?`. Nothing added without your tick. |

## Other core flows to test

- **Burglary fast lane (4 replies, 4 save prompts):** `"We were burgled today between [start] and [end]. The laptop, the wristwatch and the games console were taken."` → `"yes"` → `"later"` → `"yes, save"`. Nothing drafted or written before `"yes, save"`. Checks `security-monitor-agent` camera status automatically (read-only). Optional: provide a voice note path instead of typing.
- **Specify-Items email:** After Tonight Check, say `"draft specify email"` to generate a ready-to-check insurer endorsement note for over-limit items.
- **Fire Room Recall:** `"The fire last night took the living room. What was in it?"`

## Remove everything Still Home saved

Deleting the Skill leaves saved files untouched. To remove saved outputs as well:
1. In File Manager, delete the `HomeInventory` folder (or `Still Home/[label]`), which contains all inventories and `Claims/` packs.
2. If you opted in to tags, remove `insured-item` and any `claim-YYYY-MM-DD` tag in File Manager (your original files stay).
3. If you opted in to albums, delete the `Home Inventory` or `Receipts to file` album in Photos (your original photos stay).

Original photo and document contents are never deleted, moved, or altered by Still Home.

## Measured on UGREEN iDX6011 Pro (`UGOS Pro 1.21.1.0016` · `Qwen 3.5 35B` Local)

| Live Hardware Probe / Workflow | Experts Exercised | Elapsed Time | Verified Result | Date |
|---|---|---|---|---|
| **PDF Metadata Hygiene** (`ug-document metadata`) | `document-agent` | **~50s** | `stat+extract-text` (`mtime`, `page_count: 1`, `likely_scanned: false`, `warnings: []`) | 2026-12-02 |
| **Room Recall** (`ug-photo vision-vlm`, 2 photos) | `photo-agent` | **1m 55s** | Spotted wristwatch + laptop, filtered clutter, clean tick-list, 0 files written | 2026-12-02 |
| **Burglary Fast Lane** (policy + SHA-256 + cameras) | `document-agent`, `file-agent`, `security-monitor-agent` | **2m 35s** | Clauses 4.1–4.4 (`£1,500` limit → `+£699` over-limit), exact SHA-256, `cameras` `ok: true` | 2026-12-02 |
| **Zero-Trust Write & Verified Save** (`mkdir` + `save-text`) | `file-agent`, `knowledge-agent` | **~45s** | Explicit UGOS `Ask each time` `[Decline / Allow once]` gate + `verified: true, sourceUnchanged: true` | 2026-12-02 |
| **EXIF Ghost-Gear & AI Search** (`meta` + `search-screen`) | `photo-agent` | **~30s** | Native `camera_model: "Aurelle Phone 15 Pro"`, `lens_model: "Aurelle 24mm f/1.8"`, `13` laptop hits | 2026-12-02 |
