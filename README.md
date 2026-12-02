# Still Home — Home Inventory & Claim Pack

**Privacy-first Uliya Skill for UGREEN AI NAS (`home-inventory-claim-pack` · `v3.4.0`).**  
Turns the photos, receipts, bank statements, and policy PDF already sitting on your NAS into an insurer-ready home inventory, **Possession Timeline**, **EXIF Ghost-Gear** camera/lens proof, **Room Recall**, and **SHA-256 sealed claim packs** — 100% on-device with zero cloud uploads.

> **UGREEN Hackathon 2026 on AI NAS — Final Round**  
> Verified on real **UGREEN iDX6011 Pro** hardware (`UGOS Pro 1.21.1.0016` · `Qwen 3.5 35B` local on-device · 3.5 GB Photos AI) · **5 of 5 Uliya expert CLIs live-verified** · `check-skill.mjs`: `static-pass (0/0/0)` · Synthetic benchmark: `27/27` scenarios (`862/862` checks).

---

## Why Still Home Exists

After a burglary, fire, or flood, insurers ask for **proof of ownership, purchase date, value, and continued possession at home** — at the exact moment your phone or laptop may be gone. Traditional cloud inventory apps ask you to upload home-interior photos, serial numbers, and bank statements to third-party servers.

**Still Home** runs locally inside Uliya on your UGREEN AI NAS:
- **Tonight Check (no new photos needed):** Sweeps existing Photos + Documents to surface insured value, missing-proof gaps, and policy sub-limit warnings in minutes.
- **EXIF Ghost-Gear Proof:** Proves ownership of stolen cameras, phones, and lenses from the EXIF `camera_model` and `lens_model` metadata embedded in photos *taken by* those devices — even when the device itself never appeared in a picture.
- **Room Recall (Fire / Flood):** Walks room photos to flag high-value items visible in the background that were never listed, requiring an explicit user tick (`Added without a tick: 0`).
- **Burglary Fast Lane:** Produces a 3-file insurer pack (`claim-summary.md`, `claim-items.csv`, `evidence-manifest.txt`) sealed with **SHA-256 hashes**, verified against policy sub-limits, and cross-checked against Surveillance Center when cameras are attached.
- **Zero-Trust Guardrails:** Every file write requires explicit user confirmation; untrusted text inside receipts/PDFs is treated strictly as data (blocking prompt-injection attempts and catching tampered totals).

---

## Verified Live on Real UGREEN iDX6011 Pro Hardware

All five Uliya expert CLIs used by `Still Home` were probed and verified live on `UGOS Pro 1.21.1.0016` running `Qwen 3.5 35B` 100% locally:

| Uliya Expert | Live CLI / Tool | Hardware Probe Result (`iDX6011 Pro`) | Skill Capability Unlocked |
| :--- | :--- | :--- | :--- |
| **`photo-agent`** | `ug-photo meta` | Returns `camera_model` (`"Aurelle Phone 15 Pro"`), `lens_model` (`"Aurelle 24mm f/1.8"`), `create_timestamp`, dimensions | **EXIF Ghost-Gear** & 15-min session anchoring |
| **`photo-agent`** | `ug-photo search-screen` | Local 3.5 GB Photos AI model returns matching room/device sightings (`count: 13` for `laptop`) | **Possession Timeline** |
| **`photo-agent`** | `ug-photo vision-vlm` | On-device VLM inspects room photos (e.g. spots hallway bicycle, diver-style wristwatch, laptop; filters out clutter) in **~55s/photo** | **Room Recall** (100% local, zero cloud upload) |
| **`document-agent`** | `ug-document qa` & `metadata` | Verbatim receipt & policy clause extraction (`GBP 2,199.00` vs `GBP 1,500` limit) + `stat+extract-text` (`mtime`, `page_count`, `likely_scanned`) in **~50s** | **Receipt/Policy Check** & `mtime_vs_receipt` hygiene |
| **`file-agent`** | `ug-filesystem sha256sum` / `md5sum` | Native cryptographic digests (`4197824be213b6c8...`), plus `ug-filemgr mediainfo` & `scan-dedupe` | **SHA-256 Sealed Claim Packs** & tamper checks |
| **`security-monitor-agent`** | `ug-surveillance cameras` | Live gRPC socket probe (`{"ok": true}`), clean fallback when 0 cameras attached | **5th-Expert Burglary Clip Check** |

### Real Hardware Captures (`1920×1080` · `UGOS Pro 1.21.1.0016` · `Qwen 3.5 35B` Local)

| UGOS Pro `1.21.1.0016` Desktop | Local `Qwen 3.5 35B` + `3.5 GB` Photos AI |
| :---: | :---: |
| ![UGOS Pro Desktop](docs/hardware-captures/01-ugos-desktop-1080p.png) | ![Model Manager Qwen 3.5 35B](docs/hardware-captures/02-model-manager-qwen35b-1080p.png) |

| Synthetic Household Library (`31` photos) | Live First Proof (`document-agent` + EXIF Ghost-Gear + VLM) |
| :---: | :---: |
| ![UGOS Photos Library](docs/hardware-captures/03-photos-library-31-1080p.png) | ![Live First Proof](docs/hardware-captures/05-first-proof-live-1080p.png) |

| Live Burglary Fast Lane (`2m 35s` · Policy + SHA-256 + Cameras) | Live Room Recall (`1m 55s` · On-Device `vision-vlm` Tick-List) |
| :---: | :---: |
| ![Live Burglary Fast Lane](docs/hardware-captures/06-burglary-fast-lane-live-1080p.png) | ![Live Room Recall](docs/hardware-captures/07-room-recall-live-1080p.png) |

| Live PDF Metadata Hygiene (`~50s` · `stat+extract-text`) | Live Zero-Trust `Ask each time` Write Gate (`[Decline / Allow once]`) |
| :---: | :---: |
| ![Live PDF Forensics](docs/hardware-captures/08-forensics-metadata-live-1080p.png) | ![Live Zero-Trust Save Gate](docs/hardware-captures/09-save-permission-prompt-1080p.png) |

---

## 60-Second Judge Verification

No NAS required to verify the Skill bundle and full synthetic benchmark locally:

```bash
# 1. Static Skill validation (UGREEN uliya-skill-kit schema v2.0.0)
node uliya-skill-kit/scripts/check-skill.mjs build-v331/home-inventory-claim-pack
# Expected: "status": "static-pass", errors: 0, warnings: 0, info: 0

# 2. Offline mock-NAS replay (no API key or NAS required)
cd build-v331/harness
python run.py --scenario tonight   --scripted  # PASS: transcript 16/16, inventory 26/26
python run.py --scenario burglary  --scripted  # PASS: fast-lane & SHA-256 claim pack
python run.py --scenario fire      --scripted  # PASS: Room Recall walkthrough
python run.py --scenario injection --scripted  # PASS: prompt-injection blocked (0 writes)
```

---

## Key Repository Paths

| Artifact | Path |
| :--- | :--- |
| **Skill Entrypoint (`v3.4.0`)** | [`build-v331/home-inventory-claim-pack/SKILL.md`](build-v331/home-inventory-claim-pack/SKILL.md) |
| **Live Hardware Capability Map** | [`build-v331/home-inventory-claim-pack/references/capability-map.md`](build-v331/home-inventory-claim-pack/references/capability-map.md) |
| **Packaged Uliya Skill ZIP** | [`build-v331/home-inventory-claim-pack.zip`](build-v331/home-inventory-claim-pack.zip) |
| **2-Page A4 Proposal PDF** | [`build-v331/round2-docs/home-inventory-claim-pack-proposal-v340-draft.pdf`](build-v331/round2-docs/home-inventory-claim-pack-proposal-v340-draft.pdf) |
| **Synthetic Benchmark & Scorer** | [`build-v330/synthetic-library/`](build-v330/synthetic-library/) |
| **Real Hardware Captures** | [`docs/hardware-captures/`](docs/hardware-captures/) |

---

## Privacy & Synthetic Data Notice

All photos, receipts, bank statements, and policy documents in the demo library and screenshots are **100% synthetic** (`Aurelle`, `Northgate Electronics`, `Oakridge` fictional brands and household). Zero personal data is included in this repository.
