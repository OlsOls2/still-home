# Technical review – home-inventory-claim-pack (proposed patches, Skill files NOT modified)

Checker: `node uliya-skill-kit/scripts/check-skill.mjs repo/skill/home-inventory-claim-pack` → exit 0, `"status": "static-pass"`, catalog 2.0.0, 0 errors / 0 warnings / 0 info.
Static pass ≠ device pass. Score now 7/10 → est. 8.5–9/10 with P1–P8.

## P1 (Critical, T1/T2 serials + "MacBook once") – Steps 1–2: do not collapse groups before OCR
make_photos.py's 3 serial close-ups are *zoomed crops of the same item* plus a label, so Step 1 "group near-identical shots and keep the sharpest" will likely drop them before Step 2 OCR → serials lost; or they survive as a second "Apple" row → scorer fails "MacBook rows == 1".
Replace in Step 1: "Group near-identical shots of the same object and keep the sharpest." →
"Group shots that show the same object, and return every photo ID in each group (do not discard any). Mark the sharpest as the primary photo."
Replace in Step 2: "For each of these photos" → "For every photo in every group (primary and others)…"; add: "Merge per group: one record per object; serial = any OCR string found next to SERIAL/S/N/IMEI on any photo in the group. A photo showing only a label is attached to the group it was cropped from, never a new item."

## P2 (Critical, infeasible step) – Step 4 OCR fallback
`ug-document extract` has no text input (`query`, `file`, `schema`… only); "send that text to document-agent for the same field extraction" cannot run. Replace with:
`delegate --target photo-agent --instruction 'For each image: [paths], use the vision model on the image itself to return merchant, purchase date as YYYY-MM-DD, each line item, price and currency exactly as printed, and order number; return not found for any field that is not legible. Also return the raw OCR text.'` Values from photographed/crumpled receipts are shown as possible match unless both date and total are legible in the OCR text.

## P3 (Critical, scorer/T2/T3 traps) – references/inventory-record.md + Step 6/8
- Purchase and photo dates always `YYYY-MM-DD` (scorer string-matches ISO dates; UK receipts print 09/03/2024).
- Policy flag cell is **blank** when under the limit — never "within limit"/"below limit" (regex `limit|above` → false flag → T3 fail).
- New rule: receipts that are not goods in the chosen categories (groceries, toiletries/pharmacy, care/repair plans, warranties, services, delivery) are *excluded* and are **not named anywhere in the saved inventory** (count only, e.g. "3 non-item receipts ignored"). Care plans never match the item they cover. Scorer greps `\bd01\b|\bd02\b|\br12\b` across the whole file.
- "New purchases to photograph" lists only unmatched receipt lines that pass the filter above (→ Kindle r13, not Tesco/Currys plan).
- Fix the table header to exactly: `Item | Photo | Brand and model | Serial | Last photographed | Purchase date | Price | Merchant | Receipt | Proof status | Policy flag`.

## P4 (High, T5) – Inventory mode has no "load previous" step
Add Step 0: find newest `home-inventory-*` (no extension assumption) via get-user-dir + find `--max-depth 3`; read with `cat` paging `offset/length`; diff for "not seen this run". Step 8 filename hint: if today's file exists, append `-2` (rerun same day).

## P5 (High, T6/T8) – Step 10 cameras
"List online cameras … across those cameras" misses cameras a burglar unplugged. Use `cameras` with all statuses (status not limited to 1), query events **without** camera filter and **without** `topic`/`identity-type`/`person-name`. Window as ISO 8601 with offset (UK: +00:00 after 25 Oct 2026, +01:00 in BST; split a window crossing a DST change). Default user timezone = NAS/profile timezone, confirm in one line instead of asking. There is no pagination: if returned count == limit, say "may be more" and split the window. Fetch `event-evidence` (`purpose user_review`, `evidence-type snapshot`, `max-items 2`) only for events the user confirms, not 5×200.

## P6 (High, T7 integrity) – Step 13
Before copying, `stat` + `sha256sum` each original; after copy, `sha256sum` the copy; mismatch → failed row. Pass `overwrite false` explicitly. Warn that each `cpmv`/`mkdir` is a gateway approval (≈2 prompts per file). Reword "tamper-evident" → "integrity record"; after saving, return the manifest's own SHA-256 for the user to keep outside the NAS.
Note for testers: score.py looks for `claim_dir/<name>` but files sit in `photos/` and `receipts/` → T7 fails on a correct pack. Fix score.py to `rglob(name)`.

## P7 (Medium) – Step 1 indexing / large libraries
Freshly uploaded test photos may not be AI-indexed (object-albums empty → Skill stops). Run `health`; fallback: `search-picture --dir [folder]` or `find --type image` in the user's photo folder, then VLM. Cap per category (e.g. 40) instead of one 200 cap, and report truncation.

## P8 (Medium) – accuracy guardrails
- Step 3: when the user names a receipts folder, include **all** images/PDFs in it, not only receipt-like names (r10 is a .png). Set `extract --max-files` explicitly (default 60).
- Serial/IMEI: show as "OCR, please confirm"; IMEI must be 15 digits + Luhn; never put an unconfirmed serial in the claim letter.
- VLM brand/model only from visible logo/text; otherwise item type only.
- Capability evidence: "its file-read action" → `cat`. Step 9 fallback: resolve tag-id with `tag-get-by-name` before `tag-filter`.
