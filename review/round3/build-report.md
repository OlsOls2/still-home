# Build report: Home Inventory Claim Pack v2.0.0 (30 Oct 2026)

Built to `review/round3/v2-spec.md`, after reading judges.md, users.md, uiux.md and competitors.md. Devpost, the proposal PDF and the images were not touched.

## 1. Result at a glance

| Item | Status |
|---|---|
| Official checker | **static-pass, 0 errors, 0 warnings, 0 info** (source folder, mirror and unzipped ZIP all checked) |
| SKILL.md | 4,441 words, 243 body lines (checker recommends ≤500), description 750 chars (limit 1,024), 27 delegations |
| References | 10 files, each linked directly from SKILL.md (13,456 words in total including SKILL.md) |
| Catalog check | 31 actions and every parameter or enum value used were machine-checked against `capability-catalog.json`: **all verified** (`review/round3/catalog-verification.txt`) |
| Scorer | every perfect fixture passes; every flawed fixture fails at least one check (**expected outcome: YES**) |
| Synthetic library | reproducible: two clean rebuilds gave byte-identical SHA-256 for every file |
| Skill ZIP | 35,971 bytes; both copies are byte-identical (SHA-256 `651324c80d836f807abe205bcef8c5ccbe3ebe8131ec12381c898de0d386e8d9`) |

## 2. Files written

- Skill source: `repo/skill/home-inventory-claim-pack/SKILL.md` plus `references/` (capability-map, changelog, claim-pack-layout, **conversation** (new), disclosures, edge-cases, **incident-paths** (new), inventory-record, **policy-check** (new), validation).
- Mirror: `/workspace/work/ugreen/home-inventory-claim-pack/` (old files deleted first; `diff -r` shows it identical to the source).
- ZIPs: `/workspace/work/ugreen/home-inventory-claim-pack.zip` = `repo/dist/home-inventory-claim-pack.zip`. The structure matches v1: root folder `home-inventory-claim-pack/` containing `SKILL.md` and `references/`.
- `repo/README.md` (rewritten). **It is not in the Skill ZIP.** The checker allows only `SKILL.md` and `references/` at the Skill root; a test copy with README.md inside returned `not-uploadable` (RESOURCE_UNSUPPORTED). So the starter kit's "README recommended" advice can only be met at repo level.
- Synthetic library (`repo/round2/synthetic-library/`): `generate.py` and `make_photos.py` (updated), `make_fixtures.py` (new), `score.py` (rewritten), `headline-numbers.json`, `score-results.txt`, and `tests/` (perfect and flawed inventories, refresh inventories, and 8 Claim Pack fixtures with real copied evidence).
- Also updated: `repo/round2/test-plan.md`, `repo/round2/test-day/run-sheet.md` (new test numbering and upload order; "Kindle" removed).
- Rebuilt: `/workspace/work/ugreen/test-day-nas-files.zip` (4.2 MB) and `/workspace/work/ugreen/home-inventory-claim-pack-repo.zip` (7.5 MB; excludes `out/` as `.gitignore` does).
- `review/round3/catalog-verification.txt` (the catalog proof).

## 3. What changed (spec item → where)

| Spec item | Implementation |
|---|---|
| Proof baseline and re-verify | Step 7 runs read-only stat and sha256sum on every confirmed file, saved as the "Integrity baseline" table. Step 11 hashes the files again: "unchanged since [date]", "changed since inventory" or "found during this claim". Tested by T6 and T12 (edited receipt). |
| Underinsurance and limits (quote-only) | Step 5 asks 11 qa questions. `policy-check.md` holds the comparisons: single-item limit, specified items, valuables total, sum-insured %, bicycle limit. The average clause is quoted; there is never a verdict. |
| Ownership vs value split; Proof Score; drill; 3 actions | `inventory-record.md`: separate columns, statement lines (? Check until the user confirms), Proof Score formula, drill line, and cheapest-first actions. |
| Last seen | Re-photograph list for items last photographed more than 12 months ago. |
| No-inventory incident | Step 10: targeted search by object, OCR text and file name, at most 10 items. E3 no longer dead-ends. |
| Theft and damage paths | `incident-paths.md`, Steps 12a and 12b. Theft gets the crime reference, circumstances block, first-hours checklist, IMEI blocking, police serial list and camera chooser. Damage gets photos found by date, a before gallery, extra-cost receipts, a damage record, no camera section, and the "Everything" preset. |
| Insurer-ready pack | `claim-pack-layout.md`: 01-claim-letter with summary box and item blocks (purchase price, replacement cost left for the user, age, last photographed, specified status); 02-evidence-index with exhibits E01… and a copy-matches column; 03 timeline or damage record; 04 police serial list; slim or full pack. |
| Receipts found by OCR text | Step 3 photo-agent `search-picture ocr-contains` (TOTAL, VAT, Receipt, Invoice, Order, Subtotal), plus `search-screen` ocr and screen. Tested by T4 (IMG_0021 outside the receipts folder). |
| Cap model calls | Run budget (30 photos per category, 60 VLM, 40 label OCR, 40 receipt images, extract 100 per batch, reconcile 200). Step 1 makes no model calls. VLM runs on the primary photo only. Resumable draft. |
| Timezone | The GMT/BST line is removed. The NAS timezone comes from the runtime (ask once if absent), with an offset for each end of the window and a split at DST changes. |
| Tag id round-trip; one tag call | Step 8: tag-add, then tag-get-by-name again; one tag-add-file call with repeated `path`. |
| Removed cameras | `cameras` for status 0–3 with `include-deleted true`. |
| Names stripped; no face recognition | Names are replaced with "person" in the instruction and again by the parent. Face, identity and plate actions are listed as deliberately unused. Conversation says so in plain words. |
| Serial or IMEI matching | Matching rule 0. `extract` asks for serials printed on invoices. |
| Fixed inventory folder | `[home]/HomeInventory`. Legacy v1 search is kept. |
| Camera export | `event-evidence purpose export_request, evidence-type snapshot, ttl-sec 86400, event-id repeated`. Conditional fallback (see §5). |
| Fewer approvals | `mkdir parents true` (1 folder prompt). Exact count announced (N + S + 1), running tally, slim pack. Inventory save is at most 5 prompts. |
| "Last night" | 18:00 yesterday to 08:00 today, confirmed. |
| "200-event timeline" claim | Removed. The Skill states 200 is its own cap (catalog default 10, no maximum) and splits the window when a query returns 200. |
| Conversation UX | `conversation.md`: start, progress "Step n of 4", draft review with decisions first, before-save and before-pack messages, completion messages, E1–E8, voice rules, ✓/?/✕ symbols, "fingerprint" not SHA-256, "Nothing leaves your NAS" only when true. |
| Terminology and hook | "verifiable integrity record" throughout; "tamper" appears nowhere in the Skill. Hook: "Burgled or flooded? Your proof is already on your NAS." |
| Standard nits | References all linked from SKILL.md. `# Orchestration` heading. (The template's "Expert orchestration" fails the checker regex, which only accepts "Workflow" or "Orchestration", so I used "Orchestration".) |
| Data-flow honesty | `disclosures.md`: if the assistant uses a cloud model, content goes to that provider. |

## 4. Capabilities used, with catalog citation

Source: `uliya-skill-kit/data/capability-catalog.json` (catalogVersion 2.0.0). Paths are `clis[i].actions[j]`. Full parameter-level output is in `review/round3/catalog-verification.txt`.

| CLI → agent | Actions (catalog path) | Effect / approval |
|---|---|---|
| ug-photo → photo-agent (clis[8]) | albums [0], object-albums [3], search-picture [4] (ai-object-name, dir, ocr-contains, start-time, end-time, page-size), search-screen [5] (category screen/ocr/scene, keyword), search-classify [6] (file-image-recognition, keyword), meta [8], vision-ocr [9], vision-vlm [10] (path, prompt), health [11], create-album [12] (album-name, add-item) | read/none; create-album state-change/workflow |
| file-workflow → file-agent (clis[5]) | get-user-dir [0] | read/none |
| ug-filesystem → file-agent (clis[3]) | cat [0] (offset, length), find [2] (path, pattern, type documents/image, max-depth, limit), ls [4], sha256sum [6], stat [7], cpmv [9] (src, dst, type copy, overwrite), mkdir [12] (parents) | read/none; cpmv and mkdir state-change/gateway |
| ug-filemgr → file-agent (clis[4]) | tag-filter [2], tag-get-by-name [4], tag-add [8] (tag-id), tag-add-file [9] (path repeatable, tag-id) | tag-add gateway; tag-add-file conditional |
| ug-document → document-agent (clis[6]) | qa [2] (intent extraction, answer-mode list/table), extract [3] (schema receipt, max-files 1..500), writing [5] (task draft, style formal, content), reconcile [6] (max-files 1..200) | read/none; writing mixed/gateway |
| ug-knowledge → knowledge-agent (clis[7]) | audio-transcription [1], save-text [3] (path, content, filename-hint) | save-text state-change/workflow |
| ug-surveillance → security-monitor-agent (clis[2]) | cameras [0] (status 0..3, include-deleted), event-timeline [1] (start-time, end-time, timezone, camera-id, limit), event-evidence [3] (event-id, evidence-type snapshot/clip, purpose export_request, max-items, ttl-sec) | read/none |

Deliberately unused: faces, face-detail, identity-resolve, vehicle-plates, vehicle-plate-detail, figure-albums; event-timeline topic/identity-type/person-name; del, rename, chtimes, cpmv move, batch-move, batch-del, tag-delete, tag-set.

## 5. Unverified items (documented parameters whose runtime behaviour the catalog does not specify)

Each is handled as a labelled conditional with a fallback in `references/capability-map.md`. None is assumed.

1. **Camera snapshot as a NAS file**: whether `event-evidence purpose export_request` saves a file (and its path) is not documented. If a path comes back it is copied and fingerprinted; otherwise the reference and expiry are recorded and the letter says "footage preserved, available on request".
2. **PDF or DOCX output**: the format of `writing`'s `output_file` is not documented. Markdown is saved via save-text, the user is told how to print or export to PDF, and the Skill never claims a PDF.
3. **Multi-file copy**: `cpmv src` is not repeatable, and `batch-move actionType` values are undocumented. So the Skill does one copy per prompt, announces the count and offers a slim pack.
4. **ocr-contains semantics** (substring, case, several values = OR or AND): the Skill runs one search per keyword and takes the union.
5. **search-picture start-time/end-time basis** (capture vs upload date): results are re-checked against EXIF from `meta`.
6. **Bank statements**: there is no statement schema in `extract`, so the Skill uses `qa` with intent extraction, limited to item, brand and shop words. The user must confirm.
7. **search-screen category scene** with room words: results are unknown, so the fallback is the items' own inventory photos.
8. **create-album add-item** format and **cameras status** value meanings: undocumented. The Skill passes IDs as returned and queries all four statuses.
9. **NAS timezone**: no catalog action provides it. The Skill uses the runtime-reported zone and asks once if it is absent.
10. **save-text content-ref**: there is no documented way to obtain one, so content is passed inline and inventories over 150 rows are split.
11. **Approval granularity**: the counts assume one prompt per gateway or workflow call, as in v1 (also an open forum question). T7 and T9 check the announced count against reality.
12. **Object-word search quality** on synthetic images, **photo grouping** (10-minute capture-time heuristic, user-confirmable) and **label-photo attachment** by capture time are design choices that need test-day confirmation.

## 6. Checker output (final, on `repo/skill/home-inventory-claim-pack`)

```text
{"checkFormatVersion": "2.0.0", "status": "static-pass", "target": {"skillName": "home-inventory-claim-pack"},
 "catalog": {"checkedVersion": "2.0.0"}, "summary": {"errors": 0, "warnings": 0, "info": 0}, "diagnostics": []}
```

The same result came from the mirror folder and from the unzipped ZIP. Iterations: the first draft had 1 error (references not yet written) and 4,996 words. The final version is clean at 4,441 words.

## 7. Scorer output (`python3 score.py all`, full log in `repo/round2/synthetic-library/score-results.txt`)

```text
inventory-perfect            21/21 ALL PASS
inventory-flawed             12/21 FAILS 9
claim-burglary-perfect       8/8 ALL PASS
claim-burglary-flawed        6/8 FAILS 2
claim-noinv-perfect          8/8 ALL PASS
claim-noinv-flawed           6/8 FAILS 2
claim-flood-perfect          9/9 ALL PASS
claim-flood-flawed           7/9 FAILS 2
claim-tamper-perfect         9/9 ALL PASS
claim-tamper-flawed          7/9 FAILS 2
Expected outcome (perfect all pass, flawed each fail at least one): YES
```

Each failure is a deliberate fault the scorer was built to catch:

- **Flawed inventory:**
  - the TV is matched to its care-plan receipt
  - the lens statement line is accepted without the user's confirmation
  - the receipt found only by its text (OCR) is missed
  - the wristwatch is wrongly marked as not specified
  - the Proof Score is wrong
  - the re-photograph list is missing
  - one baseline fingerprint is wrong
  - the refresh run deletes items
- **Flawed claim packs:**
  - a corrupted copy is reported as matching
  - a household name appears in the camera timeline
  - the bike is given an invented value
  - a baseline is claimed for files found during the claim, where none exists
  - the flood letter has a camera line
  - the extra costs are dropped
  - the edited receipt is reported as unchanged

One scorer bug was found and fixed during the run: "changed since" matched inside "unchanged since".

New library cases (existing answer-key figures kept):

- The policy now has a sum insured, valuables limit, specified-items schedule (the wristwatch), notification period, crime-reference clause and average clause; the bicycle limit is deliberately not stated.
- The guitar receipt is now photographed as IMG_0021 in Photos/Home.
- A bank statement is the only value proof for the lens.
- The wristwatch is the only item last photographed more than 12 months ago; all other photo dates were moved into 2026.
- New cases: a no-inventory burglary, a flood with 3 damage photos and 2 emergency-cost receipts, and an edited vacuum receipt.

## 8. Headline numbers (verbatim from `repo/round2/synthetic-library/headline-numbers.json`, GBP, synthetic)

- **Inventory:**
  - 12 items found; 10 matched to receipts; total receipted value **£12,584.92**
  - No receipt: 50mm lens (bank statement line £449.00 on 2024-01-13 to confirm) and hybrid bike (no value proof)
  - Guitar receipt found by OCR text: IMG_0021.jpg, £749.00
  - 3 serials read; 30 evidence files fingerprinted; 3 non-item receipts ignored
- **Proof Score:**
  - **83%** (10 of 12); **92%** after confirming the statement line (provable value £13,033.92)
  - Drill: "If your home were emptied tonight, you could prove GBP 12,584.92 for 10 of 12 items."
  - Top 3 actions: confirm the lens statement line; re-photograph the diver's wristwatch (last photographed 2023-01-03); save a receipt or statement for the bike
- **Policy:**
  - 3 items above the £1,500 limit (laptop, camera, wristwatch) = **£8,548.00**; £4,048.00 above the limit in total
  - Wristwatch specified; **2 over-limit items not specified (laptop, camera) = £4,598.00**, £1,598.00 above the limit
  - Unspecified valuables £5,626.99 vs £5,000 limit (4.4)
  - Receipted total = 25% of the £50,000 sum insured
  - Excess £100; notify within 30 days; crime ref required (8.3); bicycle limit not stated
- **Incidents:**
  - **Burglary with inventory:** laptop, wristwatch, games console; £6,458.99; slim pack 7 files / **12 approvals** (full pack 9 files / 14); all 7 unchanged since the inventory
  - **Burglary with no inventory:** laptop, console, bike; £2,508.99; 2 with value proof, 1 ownership only; 7 files / 12 approvals
  - **Flood with no cameras:** TV and guitar £1,648.00; 3 damage photos; extra costs £265.00; notify by 2026-12-01; 9 files / 13 approvals
  - **Re-verify:** 1 file changed since the inventory (vacuum receipt total £599.99 → £699.99)
- Inventory save: at most 5 approvals.

## 9. Self-review as a UGOS platform engineer (four flows walked step by step)

| Flow | Gaps found | Fix applied |
|---|---|---|
| (a) Prepared inventory build | Category names such as "electronics" are not object labels. Serial-label close-ups may not appear in object searches, so serials would be lost. Images were sent to `extract`. Policy path always had to be asked. | A category-to-object-word table in inventory-record.md. Step 1 runs a separate ocr-contains label search, and the parent attaches label photos by capture time. Routing rule: documents go to extract, images to vision-ocr (cap raised to 40). Step 3 finds a policy by name and offers it. |
| (b) Burglary with saved inventory | Child experts were told to lay files out "as in references/…", which they cannot read. | All layout work moved to the parent ("assembled by the parent"); instructions carry finished text only. |
| (c) Burglary, no inventory | E3 re-asked for items already named. search-picture date filters may use upload date. | E3 asks for items only if they are not named yet. Step 10 drops photos whose EXIF date is after the incident start. |
| (d) Flood, no cameras | Emergency-cost receipts are often phone photos, not files in Receipts. | Step 12b adds an `ocr-contains TOTAL` search from the incident start. Images go through the image read. No camera call on the damage path. |

## 10. Judgement calls and open points

- **Test numbering changed** (T1–T15; T10 must run before any inventory is saved). The upload bundles follow: `nas-home/`, `upload-after-T7/`, `upload-for-T11/`, `upload-for-T12/`.
- **Fixture dates and size:** the fixtures use 2026-11-23 as the inventory and test date. The flood scenario date is fixed at 2026-11-01. The repo ZIP grew to 7.5 MB because claim fixtures contain real evidence copies.
- **Items you will need to update later (not touched, as instructed):**
  - `repo/round2/demo-video-script.md`, the proposal PDF and the images still use v1 wording.
  - Use `headline-numbers.json` for them. Note it now shows lens and bike as "no receipt" and only the bike as "no value proof", not "2 need proof".
- **Disclosure wording:** the disclosures still name Hark as the AI tool, because the rules require disclosure. It is the only non-UGREEN product name in the Skill.
- **Approval assumption:** approval counts assume one prompt per write call. Confirm this on test day.
