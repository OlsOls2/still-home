# Changes in v3.4.0 (from v3.3.1 / v3.2.1)

Prepared for UGREEN Hackathon 2026 Final Round (Top 30) following multi-round independent Council reviews (Judges A & B, Principal Engineer, UI/UX & Art Director, Videographer & User Proxies) and live-LLM compliance sweeps.

## New Capabilities & Differentiators (v3.4.0)

1. **Negative-Space Forensic Proof Graph (NAS-native differentiator):**
   - **EXIF Ghost-Gear (Shot at Home):** Uses unstripped `Make`/`Model` and `LensModel` EXIF from `photo-agent meta` inside the home GPS cell to surface unphotographed capture devices (phones, mirrorless cameras, lenses) with their own Shot-at-Home monthly strip, cross-checked against policy limits. Unconfirmed Ghost-Gear stays in Draft Review opt-in so it never skews the main Proof Score until confirmed; once confirmed, it saves as a first-class inventory row (`Photo: 0 photos (EXIF Shot-at-Home)`) with 2–3 newest home-cell EXIF photos fingerprinted in `## Integrity baseline`.
   - **±15 Min Cross-Device Session Anchoring:** Anchors GPS-less cameras to `"at home (session-anchored)"` inside `photo-agent` when a home-cell photo (or passed home session timestamp, zero coordinates) falls within ±15 minutes; degrades cleanly to `"place not recorded"` when none matches.
   - **Pre-Loss Forensic Stress-Test (`ug-document metadata` — 35th catalog 2.0.0 action):** Runs read-only `document-agent metadata` on matched receipt PDFs to flag `ModDate > CreationDate` or editing producers pre-loss (with graceful `pdf_metadata_fields: none` fallback if UGOS omits Info-dict fields), plus chronology and soft away-from-home sub-limit checks.
2. **Bespoke `STILL HOME // INSTRUMENT` Visual Identity (100% AI-Slop Purged):**
   - Unified Braun/Swiss Daylight Ledger + Leica 35mm Darkroom Contact-Sheet art direction across Thumbnail, Devpost Gallery 1–4, 2-page A4 Swiss Hardware Manual Proposal PDF, and 1080p Video HUD Overlays / Scorecard / End Card (rendered via Headless Chrome with `Inter` + `IBM Plex Mono` and 100% real raw-smartphone synthetic UK terrace photography).
3. **Money-First Tonight Check + 1-Tap Insurer Email + 2–3 Prompt Quick Save Default:**
   - Leads with provable currency + exact policy exposure at risk tonight (`£12,584.92` / `£4,598` over Clause 4.2), offers 1-tap `"draft insurer email"`, and reduces first-save friction to `2` prompts (compact) or `3` prompts (`1 folder + 2 files` for 12-item split >8,000 chars); original-file tags and Photos album become clean opt-ins.
4. **All 5 Uliya Expert Domains End-to-End:**
   - Adds read-only `security-monitor-agent cameras` inside Burglary Fast Lane Step 15 (0 extra save prompts), optional voice-note incident intake (`ug-knowledge audio-transcription`), and `object-albums` structured Step 1 discovery.

## Engineering, Reliability & Compliance Hardening

- **JSON Apostrophe Truncation Elimination & `contentBytes` Gate:** Removed apostrophes from saved-file cover templates and instructed apostrophe-free prose inside `save-text`/`writing` payloads plus mandatory `contentBytes >= 400` post-write verification (eliminating silent `gpt-4.1` truncation on `01-claim-letter.md` and `02-evidence-index.md`).
- **Scoped Step 0 Verbatim Return:** Eliminated `2,048`-token `file-agent` truncation by scoping Step 0 cleanly per mode (compact item list for Room Recall; claimed-item rows + baseline + seen-at-home + notify clause for Burglary/Incident).
- **Exact Burglary Fast Lane & Room Recall Discipline:** Enforced non-skippable Message 2 crime-ref ask, exact Slim exhibit selection (only `## Integrity baseline` primary + serial + receipt), exact `FL5`/`FL6`/`C3`/`C13` formatting, compound-noun Room Recall matching (`console` → `Handheld games console`), Title Case tick echo, and hard stop after `"Done."`.
- **Catalog 2.0.0 Fallback Matrix & Harness Hardening:** Updated `references/capability-map.md` to 35 actions with explicit `pending NAS validation` fallback rows for `ug-document metadata`, `exif_gear_fields`, and ±15 min session anchoring; fixed `harness/run.py` `[delegate]` column-0 `## ` escaping, `libread.pdf_metadata` + `nas.a_metadata` PDF Info-dict parsing, and `score.py` `KeyError: 'action'` edge guard.
