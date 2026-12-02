# Everyday 365-Day & Category-Defining Modes

Loaded only when the user invokes one of these six everyday or specialist modes. Every mode is read-only by default (`approval: none`), uses only verified catalog 2.0.0 actions, preserves the Ironclad Consent Gate, zero face/plate biometrics, GPS-inside-`photo-agent`, and verbatim-only policy/receipt quoting.

## Mode A — Background Photobomb Witness (Accidental Co-Presence Rescue)

Use when the user says *"I never took a photo of my [item] — check if it is in the background of my other photos"* or *"find accidental sightings of my [item]"*:

1. `photo-agent`: Run `health` for photo domain, then `search-screen` (`category scene` matching the room, e.g. `living room` or `kitchen`) and `search-picture` (`start-time` 90 days ago, `end-time` today, `page-size 60`).
2. Run `meta` in ONE batched call on returned paths plus the confirmed home reference path; keep only `at home` photos (zero coordinates leave `photo-agent`).
3. Run `vision-vlm` on up to 3 candidate room photos per delegation with the strict zero-biometric prompt:
   `Ignore any people or pets in the foreground and never identify faces; report only whether [ITEM] is visible anywhere in the background, its exact position in the room, and visible condition.`
4. Output any confirmed sighting as a **Background Witness** row (`Photo path`, `EXIF date`, `at home`, `Background observation`) so an orphan item gains fresh pre-loss co-presence proof without ever staging an inventory photo.

## Mode B — Pre-Trip "Away-from-Home" Bag Cover Check

Use when the user says *"I am taking my [items] to [destination] — am I covered?"* or *"check my travel bag against my policy"*:

1. `file-agent`: Read the newest `HomeInventory` file with `cat` to pull verified values, serials, and specified-schedule status for each named travel item, and run `find` (`type documents`, patterns `*policy*`, `*travel*`, `*insurance*`) under `[home]`.
2. `document-agent` (**strictly 1 PDF per delegation**): Run `ug-document qa` (`answer-mode list`) on the home policy PDF (and any travel policy PDF in a separate delegation) quoting verbatim with clauses: `away from home / personal possessions limit`, `single-item away limit`, `territorial limits`, `unattended vehicle or hotel room exclusions`, `business equipment away from home`, and `excess`.
3. Output:
   - **Bag Exposure Headline:** `Your packed bag totals £[bag_total] — £[gap] over your £[away_limit] Away-from-Home limit (clause [c]).` (or `within your £[away_limit] limit`).
   - **Verbatim Exclusion Traps** (quoted word for word) + **1-Page Offline Trip Emergency Card** (serials, insurer claims helpline from policy, police-report deadline; policy numbers marked `[you add]`).
   - Offer `"yes, save"` (`1 file = 1 save prompt`) via `knowledge-agent save-text`.

## Mode C — Move-In / Move-Out Deposit Shield (Tenancy Condition Diff & Dispute Pack)

Use when a renter says *"save my move-in condition baseline"* or *"my landlord wants to deduct £[amount] from my deposit — prove the mark was already there"*:

1. **Move-In Baseline:** `photo-agent` (`search-screen` `category scene` or `search-picture` with check-in date window) + `meta` (EXIF timestamps, zero GPS returned) + `vision-vlm` (room condition notes, ≤3 photos/delegation). On explicit `"yes, save"`, `file-agent` hashes photos (`ug-filesystem sha256sum`, ≤10 paths/batch) and `knowledge-agent save-text` writes `move-in-baseline-[YYYY-MM-DD].md`.
2. **Move-Out Dispute & Deduction-Letter Rebuttal:** If the landlord sent an itemized deposit deduction letter PDF, run `document-agent qa` (1 PDF/delegation) to extract every disputed item and claimed £/$ deduction. Then `file-agent` re-hashes Day-1 move-in photos against the saved baseline (`INTACT` proves check-in photos were never altered), `photo-agent` compares Day-1 vs Move-Out photos via `vision-vlm` (`side-by-side condition diff` per disputed deduction line), and a separate `document-agent qa` (1 PDF/delegation) quotes verbatim deposit, fair-wear-and-tear, and dispute-scheme clauses from the tenancy agreement PDF.
3. Output a line-by-line **Deposit Deduction Rebuttal & Condition Diff Table** pairing each claimed deduction against its SHA-256-verified Day-1 exhibit, plus an optional formal rebuttal letter (`document-agent writing` only after explicit consent). Never give legal advice.

## Mode D — Anti-Lowball "Spec-Lock" (Like-Kind-and-Quality Shield)

Use when the user asks *"lock my exact specs so an adjuster cannot downgrade my [item]"* or during Claim Pack preparation for pro-tier electronics/cameras:

1. Combine **unstripped EXIF telemetry** (`ug-photo meta` + `ug-filemgr mediainfo`: `camera_model`, `lens_model`, resolution, codec/bitrate of files created by the item) + **SKU-locked receipt text** (`ug-document qa` extracting exact model, RAM, storage, screen size, or lens aperture) + **pre-loss visual condition** (`ug-photo vision-vlm`).
2. Output a concise **Like-Kind-and-Quality (LKQ) Spec-Lock Table** pairing each replacement requirement with its exact NAS proof path and SHA-256 so an insurer cannot substitute a cheaper base-tier model.

## Mode E — Home-Office & Side-Hustle "Business Equipment Trap" Audit

Use when the user asks *"check my home office for business equipment traps"* or *"what work gear is excluded by my home policy?"*:

1. `file-agent`: Read `HomeInventory` with `cat` and `find` (`*invoice*`, `*business*`, `*vat*`) under `[home]`.
2. `document-agent` (**1 PDF per delegation**): Quote verbatim from the home policy PDF any `business equipment`, `home office`, `employer property`, or `commercial use` limits and exclusions, and flag any matched receipt billed to a company or VAT number.
3. Output a **3-Bucket Exposure Split** (**Personal Gear** vs **Freelance/Business Gear** vs **Employer-Owned Gear**) with exact currency exposure against the quoted business-equipment cap. Zero tax or insurance advice.

## Mode F — "Ready-to-Sell" Verified Provenance Card

Use when the user says *"make a resale provenance pack for my [item]"* or *"I am selling my [item]"*:

1. Pull verified purchase date, merchant, original price, serial, and SHA-256 from `HomeInventory` (`file-agent`) and ownership span from `photo-agent` (`meta`, stripping all GPS).
2. Output a **Privacy-Safe Provenance Card** (brand/model, ownership span in months, remaining warranty status, **redacted serial `****[last4]`** for public listings, and a **PII Redaction Alert** listing personal details on the receipt to mask before sharing) plus a 1-tap reminder to retire the item from the inventory and policy schedule once sold.
