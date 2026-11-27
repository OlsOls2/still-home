# Changes in v3.3.1 (from v3.2.1)

Prepared for UGREEN Hackathon 2026 Final Round (Top 30) following 6-panel Council Round 18 review and multi-wave live-LLM compliance sweeps.

## New Capabilities & Differentiators

1. **EXIF Ghost-Gear Self-Proof (NAS-native `ug-photo` differentiator):** Uses unstripped `Make`/`Model` and `LensModel` EXIF from `photo-agent meta` inside the home GPS cell to prove high-value capture devices (phones, mirrorless cameras, lenses) that *never appear in photos because they took them*, then checks them against policy limits.
2. **Money-First Tonight Check + Adjuster Red-Team + 1-Tap Specify-Items Email:** Leads with provable currency + exact policy exposure at risk tonight (`£4,598` over single-item limit + valuables cap excess), adds a quote-only 3-line **Adjuster Red-Team** pre-loss pushback check, and offers a 1-tap `"draft specify email"` for unspecified over-limit items.
3. **Inline 12-Month At-Home Strip in Chat:** Renders `[■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■]` directly inside First Proof chat output (no longer buried in a saved file).
4. **2-Prompt Quick Save Default (down from 6):** Cuts first-save friction from 6 NAS prompts to `1 folder + 1 file = 2 save prompts` (3 if split over 8,000 chars); original-file tags and Photos album become clean opt-ins (`"yes, save with tags and album"`).
5. **5th Expert (`ug-surveillance`) Read-Only Camera Check in Burglary Pack:** Runs `security-monitor-agent cameras` read-only during Step 15 (0 extra save prompts) so `03-incident-record` truthfully reports real camera status and uses all 5 Uliya expert domains end-to-end.
6. **Optional Voice-Note Incident Intake (`ug-knowledge audio-transcription`):** Lets burglary/fire/flood users drop a voice memo path instead of typing while stressed.
7. **`object-albums` Structured Step 1 & `collect-evidence` Receipt Fallback:** Queries `photo-agent object-albums` first to avoid blind keyword loops and group candidate photos cleanly by AI label; falls back to `knowledge-agent collect-evidence` when home-folder filename finds miss receipts.

## Reliability, Prompt-Size & Compliance Fixes

- **Lean Default Path:** Moved 38 KB `references/validation.md` out of the Skill ZIP into `docs/validation.md`; compressed `SKILL.md`, `default-path.md`, and `inventory-record.md` (ZIP dropped from 105 KB → ~81 KB, `inventory-record.md` cut from 14.6 KB → 4.5 KB) to reduce small-model context truncations.
- **Inline Playbooks for Burglary Fast Lane & Room Recall:** Added compact, self-contained playbooks directly in `SKILL.md` (and clarified never to use `knowledge-agent` to read Skill reference files) so mid/small models execute exact 4-reply Burglary Fast Lane and `search-screen` Room Recall even if they skip `read_reference`.
- **Sequential Delegation & POSIX Quoting Gate:** Explicit sequential wait rule (eliminates unfilled `[bracket]` placeholders) and explicit POSIX single-quote apostrophe example (`Sam'"'"'s receipt.pdf`, forbidding invalid `\'`).
- **Step 7 Batch Cap Fix:** Explicitly batches `file-agent` `stat` + `sha256sum` to **≤10 file paths per delegation** (≤20 tool calls, eliminating the 25-call cap breach).
- **Cleaned Chat Leaks & Contradictions:** Removed `(Menu names pending NAS validation.)` from user-facing `conversation.md` templates and fixed the stale camera-prompt contradiction in `capability-map.md`.
- **Synthetic Test Suite Hardening:** Fixed December `--as-of` clock wrap in `clock.py` (all 7 testing days `2026-11-28..2026-12-04` now pass), fixed Windows path separators in `generate.py`/`make_fixtures.py`, upgraded the 17 hero house/room/laptop-sighting photos to consistent raw-smartphone Victorian-terrace imagery with real unstripped camera/lens EXIF, and aligned `run-sheet-v330.md` to a two-phase, video-first schedule with an early PT burglary window (`05:00–05:45 PT`).
