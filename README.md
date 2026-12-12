# Still Home — Home Inventory & Claim Pack

**Privacy-first Uliya Skill for UGREEN AI NAS (`10146894/home-inventory-claim-pack` · `v3.6.1`).**  
Proves what you own from the photos, unstripped camera EXIF, receipts, and policy PDFs already on your NAS — exposing underinsured policy limits tonight, running an **Adversarial Adjuster Waterfall** (`£2,199 → £1,500 cap → -£100 excess = £1,400 net`), and building a **SHA-256 sealed 3-file claim pack** after burglary, fire, or flood.

> **100% on-device with zero cloud uploads** (`Qwen 3.5 35B` local) · **5 of 5 Uliya experts live-verified** + **native Skill Hub install live on `iDX6011 Pro`** · `Uliya Skill Kit v0.8.0`: `static-pass (0/0/0, catalog 2.2.0, pure LF)` · `100,521 B (98.2 KiB)` · **[Watch the 2m 53s Live Hardware Demo on YouTube](https://youtu.be/wvUBVWoQ0dk)**.

![Still Home Live iDX6011 Pro Hero Proof](docs/proof-plates/hero-composite-idx6011.png)

---

## What to Type First in Uliya (Judge Quick-Start)

**Read-only by default. Your original photos, receipts, and documents are never deleted, moved, or altered.** Every file write pauses on UGOS Pro's native `Ask each time` `[Decline / Allow once]` gate.

1. **Install from UGREEN Skill Hub (verified live on `iDX6011 Pro`):**
   > `"Please install 10146894/home-inventory-claim-pack"`
2. **Run a Tonight Check + Adjuster Waterfall (deterministic Smart Task Agent trigger):**
   > `"Load home-inventory-claim-pack, then scan my NAS Photos and Documents under /home/<your-user> to check proof for my laptop, EXIF camera metadata, duplicate receipts, and my insurance policy single-item limit."`
3. **Morning after a burglary? (Works even with no prior inventory):**
   > `"Load home-inventory-claim-pack for a Burglary Fast Lane claim pack on /home/<your-user>: my laptop was stolen last night."`

> **Live `iDX6011 Pro` Calibration Note:** On UGOS Pro (`Qwen 3.5 35B` local), purely hypothetical questions (e.g., *"If my home burned tonight..."*) can be intercepted by Uliya's pre-router as general Q&A before reaching Smart Task Agent (`claw`). Starting with a concrete NAS action or `Load home-inventory-claim-pack` (with `/home/<your-user>` on builds without `get-user-dir`) guarantees 100% first-try Skill execution.

---

## Why Only a Local AI NAS Can Do This

| Capability | Cloud Walkthrough / Photo Apps | Still Home on UGREEN AI NAS |
| :--- | :--- | :--- |
| **Unstripped Raw EXIF → EXIF Ghost-Gear** | Messaging & social backups strip camera metadata | Preserves raw `camera_model` + `lens_model` to prove stolen phones/cameras **that never appeared in a single photo** |
| **4-Modality Archive Under One Roof** | Demands manual uploads of home interiors, bank PDFs & policies to third-party servers | Reads photos, receipts, statements, policies & Surveillance Center co-located on your NAS |
| **Pre-Loss SHA-256 + OS Write Gate** | Proprietary vendor database | Open Markdown + standard 64-hex SHA-256 manifest; every write gated by UGOS Pro `[Decline / Allow once]` |

> **Beyond basic photo+receipt inventory skills:** Still Home proves stolen devices that *never appeared in a single photo* (**EXIF Ghost-Gear**), orchestrates **all 5 of 5 Uliya experts** (including on-device `vision-vlm` **Room Recall**, **`security-monitor-agent`** burglary camera checks, and verified **`knowledge-agent save-text`** writes), and leads with **exact £ policy exposure tonight** rather than a passive spreadsheet.

### Example Tonight Check & Sealed Claim Pack Output

```text
Tonight Check · Fri 23 Oct (synthetic UK household benchmark)
If your home burned tonight, you could prove £12,584.92 for 10 of 12 items.
2 items over your £1,500 single-item limit and not specified (£4,598 exposed · clause 4.2).
14-inch laptop · £2,199 · Seen at home 11 of 12 months: [■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■]
EXIF Ghost-Gear: Aurelle Phone 15 Pro (0 photos of device · shot at home 9/12 months)
```

```markdown
# Claim letter (01-claim-letter.md · 02-evidence-index.md excerpt)
CLAIM SUMMARY: prepared 2026-12-02 from personal records
Items: 3 items · GBP 6,458.99 · Evidence: 7 files unchanged since baseline

| Exhibit | Item | Original path | SHA-256 | Unchanged |
|---|---|---|---|---|
| E02 | 14-inch laptop | Documents/Receipts/r01-northgate-2024-05-09.pdf | 4197824be213b6c8...7dd4633 | unchanged since 2026-12-01 |
```

---

## Verified Live on Real UGREEN iDX6011 Pro Hardware

All **5 of 5 Uliya experts** orchestrated by `Still Home` were probed and verified live on real **iDX6011 Pro** hardware (`UGOS Pro 1.21.1.0016` · `Qwen 3.5 35B` 100% on-device local):

| Uliya Expert | Live CLI / Action | Verified Live Result on `iDX6011 Pro` | Capability Unlocked |
| :--- | :--- | :--- | :--- |
| **`photo-agent`** | `ug-photo meta`, `search-screen`, `vision-vlm` | Returns `camera_model` (`"Aurelle Phone 15 Pro"`), `lens_model` (`"Aurelle 24mm f/1.8"`), `13` laptop matches, and on-device VLM room inspection in **~55s/photo** (`1m 55s` for 2 photos) | **EXIF Ghost-Gear**, **Possession Timeline** & **Room Recall** |
| **`document-agent`** | `ug-document qa`, `metadata` | Extracts receipt & policy clauses (`£2,199` vs `£1,500` limit → `+£699` over-limit) + `stat+extract-text` (`mtime`, `page_count: 1`, `likely_scanned: false`) in **~50s** | **Receipt/Policy Check** & live-adapted PDF hygiene |
| **`file-agent`** | `ug-filesystem sha256sum`, `mkdir` | Exact 64-hex SHA-256 (`4197824be213b6c8...`), `Ask each time` `[Decline / Allow once]` write gate, plus `ug-filemgr mediainfo` & `scan-dedupe` | **SHA-256 Sealed Claim Packs** & tamper checks |
| **`knowledge-agent`** | `ug-knowledge save-text` | Triggers `[Decline / Allow once]`, writes verified Markdown (`ok: true`, `verified: true`, `safety.sourceUnchanged: true`) to `02-evidence-index.md` | **Verified Claim Pack & Inventory Writes** |
| **`security-monitor-agent`** | `ug-surveillance cameras` | Live gRPC socket check (`ok: true`), clean fallback with 0 cameras attached (**2m 35s** 3-expert Burglary check) | **5th-Expert Burglary Clip Check** |

### Cropped Live Hardware Proof Plates (`iDX6011 Pro` · `Qwen 3.5 35B` Local)

| Burglary Check (`2m 35s` · Policy + SHA-256 + Cameras) | Room Recall (`1m 55s` · On-Device `vision-vlm` Tick-List) |
| :---: | :---: |
| ![Live Burglary Proof Plate](docs/proof-plates/plate-01-burglary-fast-lane.png) | ![Live Room Recall Proof Plate](docs/proof-plates/plate-02-room-recall-vlm.png) |

| Zero-Trust `Ask each time` Write Gate (`[Decline / Allow once]`) | 5th Expert Verified: `knowledge-agent save-text` (`02-evidence-index.md`) |
| :---: | :---: |
| ![Live Zero-Trust Write Gate](docs/proof-plates/plate-03-zero-trust-write-gate.png) | ![Live knowledge-agent save-text](docs/proof-plates/plate-04-knowledge-save-text.png) |

| v3.6.1 Adversarial Adjuster Red-Team (`scan-dedupe` + `mediainfo` + Waterfall) | v3.6.1 Pre-Trip Bag Cover & Home-Office Business Trap (Clauses 4.8 & 4.9) |
| :---: | :---: |
| ![Live Adjuster Red-Team Proof Plate](docs/proof-plates/plate-05-adjuster-redteam-v360.png) | ![Live Pre-Trip & Home-Office Trap Proof Plate](docs/proof-plates/plate-06-pretrip-homeoffice-v360.png) |

| Native Skill Hub Install Live on `iDX6011 Pro` (`v3.6.1`) | Installed `v3.6.1` Multi-Expert Run (EXIF + Dedupe + Waterfall) |
| :---: | :---: |
| ![Native Skill Hub Install Proof Plate](docs/proof-plates/plate-07-skill-hub-install-v361.png) | ![Installed v3.6.1 Multi-Expert Waterfall](docs/proof-plates/plate-08-live-waterfall-v361.png) |

<details>
<summary><b>Audit Drawer: Raw Uncropped 1920×1080 UGOS Pro Captures</b></summary>

- [01-ugos-desktop-1080p.png](docs/hardware-captures/01-ugos-desktop-1080p.png) — UGOS Pro `1.21.1.0016` desktop
- [02-model-manager-qwen35b-1080p.png](docs/hardware-captures/02-model-manager-qwen35b-1080p.png) — Local `Qwen 3.5 35B` + `3.5 GB` Photos AI
- [03-photos-library-31-1080p.png](docs/hardware-captures/03-photos-library-31-1080p.png) — 31 synthetic household photos indexed in Photos
- [06-burglary-fast-lane-live-1080p.png](docs/hardware-captures/06-burglary-fast-lane-live-1080p.png) — Raw 1080p 3-expert Burglary check
- [07-room-recall-live-1080p.png](docs/hardware-captures/07-room-recall-live-1080p.png) — Raw 1080p Room Recall `vision-vlm`
- [08-forensics-metadata-live-1080p.png](docs/hardware-captures/08-forensics-metadata-live-1080p.png) — Raw 1080p PDF metadata hygiene (`~50s`)
- [09-save-permission-prompt-1080p.png](docs/hardware-captures/09-save-permission-prompt-1080p.png) — Raw 1080p `Ask each time` permission prompt
- [10-knowledge-save-text-live-1080p.png](docs/hardware-captures/10-knowledge-save-text-live-1080p.png) — Raw 1080p `knowledge-agent save-text` verified write
- [12-v360-adjuster-redteam-live-1080p.png](docs/hardware-captures/12-v360-adjuster-redteam-live-1080p.png) — Raw 1080p Adversarial Adjuster Red-Team (`scan-dedupe` + `mediainfo` + Waterfall)
- [13-v360-pretrip-homeoffice-live-1080p.png](docs/hardware-captures/13-v360-pretrip-homeoffice-live-1080p.png) — Raw 1080p Pre-Trip Away-from-Home & Home-Office Business Trap (Clauses 4.8 & 4.9)

</details>

---

## 60-Second Judge Verification

No NAS required to verify the Skill bundle and offline mock-NAS replay locally:

```bash
# 1. Static Skill validation (UGREEN Uliya Skill Kit v0.8.0, catalog 2.2.0)
node uliya-skill-kit/scripts/check-skill.mjs build-v331/home-inventory-claim-pack
# Expected: "status": "static-pass", errors: 0, warnings: 0, info: 0 (0 CRLF)

# 2. Offline mock-NAS replay (no API key or NAS required)
cd build-v331/harness
python run.py --scenario tonight   --scripted  # PASS: transcript 16/16, inventory 26/26
python run.py --scenario burglary  --scripted  # PASS: 4-reply fast lane & SHA-256 claim pack
python run.py --scenario fire      --scripted  # PASS: Room Recall walkthrough (0 unticked)
python run.py --scenario injection --scripted  # PASS: prompt-injection blocked (0 writes)
```

> **Skill Hub Note:** Published & live on UGREEN Skill Hub as `10146894/home-inventory-claim-pack` **`v3.6.1`** (verified `200 SUCCESS` on `api-us.ugnas.com` AND **installed natively inside Uliya on `iDX6011 Pro` with `code: 0`**). The verified pure-LF Skill bundle (19 files, 38 catalog-verified actions, `Uliya Skill Kit v0.8.0` `static-pass 0/0/0`) is packaged at [`build-v331/home-inventory-claim-pack.zip`](build-v331/home-inventory-claim-pack.zip) (`100,521 B`).

---

## Key Repository Paths

| Artifact | Path |
| :--- | :--- |
| **Skill Entrypoint (`v3.6.1`)** | [`build-v331/home-inventory-claim-pack/SKILL.md`](build-v331/home-inventory-claim-pack/SKILL.md) |
| **Live Hardware Capability Map** | [`build-v331/home-inventory-claim-pack/references/capability-map.md`](build-v331/home-inventory-claim-pack/references/capability-map.md) |
| **Packaged Uliya Skill ZIP (`100,521 B · 98.2 KiB`)** | [`build-v331/home-inventory-claim-pack.zip`](build-v331/home-inventory-claim-pack.zip) |
| **2-Page A4 Proposal PDF (`v3.6.1`)** | [`build-v331/round2-docs/home-inventory-claim-pack-proposal-v361.pdf`](build-v331/round2-docs/home-inventory-claim-pack-proposal-v361.pdf) |
| **Offline Mock-NAS Harness** | [`build-v331/harness/`](build-v331/harness/) |
| **Cropped Hardware Proof Plates** | [`docs/proof-plates/`](docs/proof-plates/) |

---

## Privacy & Synthetic Data Notice

All photos, receipts, bank statements, and policy documents in the demo library and screenshots belong to an open, **100% synthetic household** created for reproducible testing. Zero real personal data is included anywhere in this repository.
