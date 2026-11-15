# Build report: Home Inventory Claim Pack Skill v2.2.0

Built 5 Nov 2026 from the round-5 panel reports (`judge-a.md`, `judge-b.md`, `users.md`, `uiux.md`, `video.md`). **Nothing has run on a NAS.** Every "pass" below comes from the official static checker, a catalog-check script and the local scorer on synthetic fixtures. Runtime behaviour is still marked **pending NAS validation**.

## 1. Deliverables

| Item | Path | State |
|---|---|---|
| Backup of v2.1 | `review/round5/backup-v2.1/` | Contains the Skill source, the Skill ZIP, the repo ZIP, the test-day ZIP and the synthetic library (`generate.py`, `make_fixtures.py`, `score.py`, `make_photos.py`, `tests/`, `out/`, headline numbers, score results) |
| Skill source | `repo/skill/home-inventory-claim-pack/` | SKILL.md plus 12 references. The reference count and the skill name are unchanged |
| Mirror | `home-inventory-claim-pack/` | `diff -r` against the source is clean |
| Skill ZIP | `home-inventory-claim-pack.zip`, `out/home-inventory-claim-pack.zip`, `repo/dist/home-inventory-claim-pack.zip` | All three are byte-identical. **sha256 `2a50f6f77bf12f53bea4c808cac75dcff1eebabfefadea47510933d782ccab86`**, md5 `22fc6d68c235df0b1cce1c74e5fb2b1d`, 64,157 bytes, 15 entries. The layout is the same as before. Timestamps are fixed at 2026-11-05 17:00, so a rebuild gives the same file. The unzipped content is identical to the source |
| Repo ZIP | `home-inventory-claim-pack-repo.zip` | 188 entries in the same order as before. Excludes `synthetic-library/out/` and `__pycache__`. The 2 renamed flood evidence PDFs replace the old names. Unzipped, it equals `repo/`. md5 `6fea85daba3ae91d90ba438db41c3c2a`, 9,256,775 bytes |
| Test-day bundle | `test-day-nas-files.zip` | 135 entries in the same structure (`nas-home/`, `upload-*`, `UPLOAD-ORDER.txt`). The 3 renamed receipts are in. `UPLOAD-ORDER.txt` now says v2.2.0 and adds test-day check #1. No answer keys are included. md5 `e7d2260043c8c1ec8bbf7688fa1549d6` |
| Helper scripts | `review/round5/edit_*.py` (edits applied), `review/round5/verify_catalog.py` (catalog check) | Kept for audit |

**SKILL.md size**

| | v2.1 | v2.2.0 |
|---|---|---|
| Bytes | 31,277 | **33,240** (+6.3%, within the +8% target) |
| Lines | 244 | 244 |
| Words | — | 5,091 |
| Description | — | 919 / 1,024 characters (unchanged) |
| Delegate lines | — | 32 (unchanged) |

## 2. Changes, by item

### 1. Name clashes (judge-b)

- **SKILL.md Step 15 announcement**
  - Before: "Announce one folder, N copies and S saved files (N + S + 1 prompts)…"
  - After: "Announce the sum: 1 folder + N copies + S documents, plus 1 per name clash (two evidence files with the same name), and about how long it takes…"
- **SKILL.md Step 15 copy delegation.** Added: "For each file marked name clash: [exhibit numbers whose file name repeats an earlier one], first create evidence/[exhibit number] with mkdir and copy that file into it instead."
- **claim-pack-layout.md prompt formula**
  - Before: "Prompts = 1 folder + number of copies + number of saved files (3 or 4), plus 1 if the letter draft prompts."
  - After: "… (3 or 4), **+1 per name clash**, plus 1 if the letter draft prompts." The formula is stated as a sum, and the "Approval [i] of [k]" introduction is added.
- **claim-pack-layout.md, other edits**
  - The `evidence/` row and the Folder paragraph now describe `evidence/[exhibit number]/`. The index gives the real path, for example `evidence/E05/receipt.pdf`.
- **Other files**
  - capability-map.md: the "Exhibit-numbered copy names and name clashes" row, plus mkdir "(and one per name clash)".
  - edge-cases.md: separate "two evidence files share a name" and "target exists for another reason" cases.
- **Unchanged.** The PDF approval counts (12 burglary, 13 flood, up to 6 first save) are untouched. A clash is only a conditional +1, and the fixtures have no clash.

### 2. Search caps

- **SKILL.md Step 10b (was line 170).** Every search now has "page 1 and page-size 100", and "Run meta on every result" became "Run meta on at most 100 results".
- **SKILL.md Step 12b (was line 200).** Both search-picture calls and the search-screen call have "page 1 and page-size 100", and "For every photo" became "For every photo, at most 100".
- **SKILL.md Step 10.** search-picture gets page 1 and page-size 100.
- **capability-map.md.** search-screen and search-classify now list page and page-size. The "Item photo history and result size" row reads: timeline at most 3 pages; every other search page 1 of 100; meta on at most 100.
- **Validity.** `page` and `page-size` are catalog parameters of search-picture, search-screen and search-classify. Script-checked.

### 3. Room Recall fallback

- **SKILL.md Step 10b**
  - Added: "If both are empty or return only categories, run search-picture with ai-object-name set to each of [the everyday objects for this room…], the same start-time and end-time, page 1 and page-size 100, and keep photos returned for at least 2 of them."
  - The opening line now asks whether to use or skip photos with people. The closing paragraph says that on "skip", a photo is dropped as soon as the image check reports a person.
- **room-recall.md**
  - New 5-step search order and a room-to-objects table: living room (sofa, television); kitchen (oven, fridge); bedroom (bed, wardrobe); study (desk, monitor); any other room means ask for two objects or a folder.
  - The ≥2-objects rule, and "the object fallback never raises this cap" (still at most 6 photos per room).
  - Use/skip people rules. Skip is honest that the image check still sees the photo once, because there is no face recognition.
  - The tagline no longer says "Lost the whole room?".
  - "Nothing added without a tick" is kept.
- **Supporting edits.** edge-cases.md, capability-map.md "Room photos by scene" row, and E9 now also offers "name two things that are always in that room". validation.md and test-plan T15 are updated to match.

### 4. capability-map.md: object-typed parameters

- New first row, "Object-typed search values".
  - `ai-object-name`, `ocr-contains` and `dir` (plus `location` and `file-name-contains`) are typed `object`, and no catalog example shows the value format.
  - Plain words are passed. This is **test-day check #1**.
  - Fallback: search-classify by keyword and search-screen category ocr, then the find-and-meta delegations. Results are never reported as "no photos" until the check passes.
- Also added to the validation.md pending list, the run-sheet smoke test and `UPLOAD-ORDER.txt`.

### 5. Accessibility: words before symbols

- **conversation.md Voice rules**
  - Before: "Status is a word plus a symbol … **✓ Matched** … Policy lines start with **!**."
  - After: "Words before symbols … **Matched ✓**, **Check ?**, **No value proof ✕**, in chat and in saved files. Policy lines start with **Limit:**. List lines start with a number or a word, never a symbol… The month strip is shown only on request."
- **Templates changed**
  - Room Recall headings: "**On your inventory ✓**", "**Seen in your photos, not on your inventory +**", "**Unsure ?**". Numbered lines carry no leading symbol.
  - The burglary list is "1. TV · … · tick?" instead of ☐.
  - Inventory saved: "Matched ✓: …".
  - Policy and Renewal lines: "**Limit:**".
  - The insurer checklist: "list of items ✓".
- **Possession Timeline template**
  - Before: "[Item]: ■ ■ ■ – … · seen at home in [k]…"
  - After: "[Item]: seen at home in [k] of the last 12 months; not seen in [months]. Last at home [date]." The example "Red bike: seen at home in 11 of the last 12 months; not seen in March." The strip appears only on "show strip", and after the words in the saved file.
- **Other references.** Status labels flipped everywhere: inventory-record.md, edge-cases.md, validation.md and SKILL.md ("Check ?"). possession-timeline.md and inventory-record.md now put the words first and the strip after.
- **Changelog exception.** The 2.1.0 history entry keeps its original wording, because it is a historical record.

### 6. Approval tally wording

- New **Approval tally** section in conversation.md:
  - Announce: "1 folder + 7 copies + 4 documents = **12 taps**, about a minute."
  - Before each prompt: "Approval 5 of 12 · copying E04 Watch receipt. Your original stays put."
  - Name clash line.
  - The NAS asks for more: "Your NAS asked for one more approval than I said, to [save the letter draft]. That makes [13] in total…"
  - Resume: "Say "carry on with my claim" and I'll start at approval [k + 1]."
- **Step 15 template:** "1 folder + [n] copies + [s] documents[ + [c] for files with the same name] = [k1] taps, about [a minute]."
- **E5 Declined:** "Say "carry on with my claim" (or "carry on with my inventory")…"
- **SKILL.md Orchestration Approvals rule:** rewritten to the sum, then "Approval [i] of [k]", then the more-than-announced wording.

### 7. Proof Score line

- conversation.md draft summary and Inventory saved: "This is how much proof you have, not a payout estimate."
- The inventory-record.md Summary and the printable summary use the same line. The fixture inventory summary carries it too.

### 8. Privacy

- **SKILL.md Step 8:** "Say first who on the NAS may see the album and tag (pending NAS validation) and offer "file only": the folder and the inventory file, no tag or album… On "file only", run only the mkdir part of the next delegation and no album delegation."
- **conversation.md Before saving:** "the album and the tag may be visible to others who can open your photos on this NAS. Say "file only" to keep just the inventory file in your home folder."
- **Supporting edits:** the capability-map.md album-visibility row, disclosures.md (album and tag visibility, and the people skip option), and validation and test-plan T7.

### 9. Wording sets

- **conversation.md line 3:** UK is the default; US users get the US terms and US date order.
- **New `## Wording sets` table:** excess → deductible; specified items → scheduled items; claim form → proof of loss; crime reference number → police report number; stopcock → water shut-off valve; new for old → replacement cost; indemnity → ACV; contents cover → personal property coverage; Mon 26 Oct → Mon Oct 26.
- **policy-check.md:** now has "The 18 policy questions".
  - Q17: whether loss by the incident peril is covered or excluded.
  - Q18: deadline for a signed proof of loss.
  - Comparison rows for both. "never says whether a loss is covered"; a US flood is often excluded.
  - Wording and finding-the-policy notes.
  - SKILL.md Steps 5 and 5b say "18".
- **conversation.md Policy lines:** incident-mode quote lines for cover and proof of loss.
- **claim-pack-layout.md:** terms line now covers UK and US.
- **Offsite warning, given once:**
  - Inventory saved: "If your NAS is somewhere that could flood, that emailed copy matters even more…"
  - Damage first hours: "If your NAS is in the affected room, move it somewhere dry once it is safe to switch it off."
  - Also in incident-paths.md and edge-cases.md.

### 10. Find the policy first

- **SKILL.md Step 3:** the name filter adds "insurance or schedule".
- **SKILL.md Step 9:** the delegation adds find for *policy*, *insurance* and *schedule* (type documents, max-depth 4, limit 20). Then: "A found policy is offered by name (Step 5 on a yes); never ask for a file name first."
- **conversation.md First hours theft**
  - Before: "If your policy is on the NAS, tell me the file name."
  - After: "I'm looking for your policy on the NAS as I search. If it only came by email, save the PDF anywhere on the NAS and say "policy"." A found file uses the Policy offer by name, and the Policy offer fallback is reworded the same way.
- **Supporting edits:** incident-paths.md and policy-check.md.

### 11. Off-NAS copy steps

- **conversation.md Inventory saved.**
  - Before: "[How to share a file from the UGREEN app: path checked on test day.] / If you can't send the file, email yourself this code instead: [full 64-character inventory fingerprint]"
  - After, 3 steps:
    1. Open the file in the UGREEN app or the NAS web page.
    2. Share it to your email, or download it and attach it. *Exact menu names: pending NAS validation.*
    3. Send it with a findable subject.
  - Then: "Can't email it? I can save a one-page summary to print… one approval."
- **SKILL.md Step 8**
  - filename-hint adds `home-inventory-summary-YYYY-MM-DD`.
  - The finish line now offers the steps or the printable summary.
- **inventory-record.md:** new "One-page printable summary" section. It covers what is included, with the fingerprint in 4 groups of 16 characters for checking by eye, and what is excluded.
- **Fingerprint check wording:** now "emailed … or kept its printed summary". There is a mismatch template: "Your copy doesn't match this inventory. I'll still build the pack and note "inventory not checked" on the cover."
- **Approval counts.** The printable summary is a separate, optional, announced prompt after the save. The "up to 6" first-save count is unchanged.

### 12. Burglary opener and the no-inventory timeline

- **Room Recall offer:** split into "Offer: fire or flood" (no "Lost a whole room?") and "Offer: burglary" ("Not sure everything that was taken is on the list? … compare them with one you take now…"). Each includes the use/skip people question.
- **SKILL.md Step 9:** "the loss type picks the opening message". incident-paths.md says a burglary is never opened with a lost-room question.
- **SKILL.md Step 10:** added "Then run the Step 2b delegation for these items with the window ending in the incident month and end-time the incident start, so every claimed item gets its seen-at-home line, with or without an inventory."
- **conversation.md:** new progress line "Seen at home: [item] in [k] of the 12 months before the loss, last at home [date]."
- **Supporting edits:** possession-timeline.md, incident-paths.md, and validation and test-plan T10.

### 13. Changelog

- "(round-4 user and UX review)" is now "(from user and UX review)".
- New plain-words **2.2.0** entry at the top.
- SKILL.md version line: "Version 2.2.0: name clashes handled, search caps, an object fallback for Room Recall, words before symbols, approval tally, privacy and US wording". The "round-4" wording is removed.
- A grep finds no "round-" or "judge" process wording in the package. The only hits are `total-judge`, a catalog parameter name, and the required AI-use disclosure.

### 14. Synthetic test data

Web checks on 5 Nov 2026:

- **"Voltway" is a real name.**
  - VoltWay OS Ltd, England and Wales, a UK EV app (voltway.tech).
  - Voltway (voltway.in), an electronics charger brand.
  - Voltway Electrical Ltd, London (mybuilder.com/profile/voltway-electrical-ltd).
  - An EV company in Mexico (voltwayemobility.com).
- **"Parcelmart" is used.**
  - ParcelMart/ParselMart, an Indonesian gift-parcel vendor (parselmart.com).
  - The domain parcelmart.shop.
  - Parcel Mart, Dhaka (tracxn).
- **"Inkleaf" is also a real e-reader brand:** the InkLeaf foldable E Ink tablet (useinkleaf.com, 2026). "Paperwhite" is a third-party trademark.
- **Rejected replacement candidates** (each turned out to be a real name):
  - Quillbrook: QUILLBROOK LTD, a UK online retailer.
  - Pagewren: a web studio and an app.
  - Oxlowe: near Oxlow Ltd.
- **Final choice: generic descriptive names.** A search for "TV and Audio Outlet" and "Online Bookshop Direct" found no brand under those exact names.

| File | Before | After |
|---|---|---|
| r07 (generate.py) | merchant "Voltway", order "VW-44019873" | "TV and Audio Outlet", "TA-44019873" |
| r12 (generate.py) | merchant "Voltway", order "VW-44019873" | "TV and Audio Outlet", "TA-44019873" |
| r13 (generate.py) | "Parcelmart.co.uk", order "204-5517302" (an Amazon-style format), "Inkleaf Paperwhite e-reader 16GB" | "Online Bookshop Direct", "OB-5517302", "6-inch e-reader 16GB, frontlit" |
| Receipt file names | `r07-voltway-…`, `r12-voltway-…`, `r13-parcelmart.co.uk-…` | `r07-tv-2024-11-29.pdf`, `r12-tv-2024-11-29.pdf`, `r13-online-2026-09-20.pdf` |
| make_fixtures.py | 3 e-reader strings and the flawed TV merchant | the same strings with the new names |

Regeneration:

- `generate.py` was re-run. Only `expected.json` and those 3 PDFs changed. Every photo, including IMG_0021, is byte-identical, so `make_photos.py` was not re-run. Stale files were deleted.
- `make_fixtures.py` was re-run.
- **Headline numbers:** the only change in `headline-numbers.json` is the e-reader name string. Every value is identical.
- **Inventory fingerprint:** the fixture inventory fingerprint in the cover summaries changed (c08aba79…), because the inventory text changed. It is not used in the PDF or gallery (grep-checked).

Fixtures and scorer now follow the words-first templates:

- make_fixtures: statuses "Matched ✓", "Check ?", "No value proof ✕" (and flawed "No proof ✕").
- Seen-at-home lines: words, then "months: ■ …".
- T13: section headings, no line symbols. The flawed soundbar fault is now expressed by listing it under "On your inventory".
- T14: "· tick?".
- T15: new E9 text.
- score.py: `rr_lines` reads Room Recall groups by heading. T14 candidates are numbered lines under "Was there before". The old-label regex is `(^|\W)no proof\W*$`, so "No proof ✕" is still caught.
- No check was loosened.

Repo docs:

- README, test-plan and run-sheet say v2.2.0. Run-sheet smoke test now starts with check #1.
- Test-plan T7, T9, T10 and T15 are updated.
- The repo demo script header says v2.2.0, and its trademark to-do is ticked.

## 3. Check results

| Check | Result |
|---|---|
| `node uliya-skill-kit/scripts/check-skill.mjs` on the source | static-pass, **0 errors / 0 warnings / 0 info**, 13 files |
| …on the mirror `home-inventory-claim-pack/` | static-pass, 0 / 0 / 0, 13 files |
| …on the unzipped ZIP `/tmp/unz/home-inventory-claim-pack` | static-pass, 0 / 0 / 0, 13 files |
| SKILL.md sha256 (all three runs) | `734dc6b3d3136ad5…` |
| Catalog check (`review/round5/verify_catalog.py`, catalog 2.0.0), on the source, mirror and unzipped ZIP | 33 of 33 capability-map actions exist with matching effect and approval. Every listed parameter exists. The new parameters exist: page and page-size on search-screen, search-classify and search-picture; ai-object-name, start-time and end-time; find max-depth, limit, pattern and type; mkdir parents; save-text filename-hint. Enums scene, ocr, screen, file-image-recognition and documents are valid. No action is used in a delegation that is not in the map. **Problems: none** |
| Reference delegate lines | 3 of 3 well-formed (no single quotes or placeholders inside) |
| `python3 repo/round2/synthetic-library/score.py all` | **Perfect fixtures: 11/11 all pass (112 checks). Flawed fixtures caught: 11/11** (46 failed checks, the same as v2.1). "Expected outcome … YES". Full output in `repo/round2/synthetic-library/score-results.txt` |
| ZIP identity | Root, `out/` and `repo/dist/` share sha256 `2a50f6f7…ccab86`. Unzip equals the source (`diff -r` clean) |

## 4. Judgement calls and open items

- **Seen-at-home in claims without an inventory.** It is built (Step 10 runs Step 2b) and shown in chat, and it drives the place label in the item block. A new "Seen at home" line was **not** added to the claim item block or schedule of loss. That would change the pack layout and every claim fixture.
- **"Skip people" is honest, not perfect.** The image check still sees such a photo once, because without face recognition the NAS cannot know in advance which photos show people. This is said in the offer, room-recall.md and disclosures.md.
- **The policy question count went from 16 to 18.** The PDF does not quote this number (checked with pdftotext).
- **Stale items outside this assignment.** The dispatcher should decide on these:
  1. The **proposal PDF** (and its `out/` copy) says "v2.1.0" in two places: the header meta line and "Implemented: SKILL.md v2.1.0". The ZIP is now 2.2.0. A pdftotext check found no "Lost a whole room" wording in the PDF, so only the version needs changing.
  2. `out/about-short.md` still says "ten references". Both judges flag this; it should be twelve.
  3. `review/round5/demo-video-script-v3.md` and `video.md` still mention the old names, because they are review files, not the repo copy.
  4. Gallery images use symbol-first statuses ("! Limits", "✓"). They are not part of the Skill ZIP.
- **Still pending NAS validation:**
  - the object-typed value format (check #1);
  - GPS in meta;
  - scene search;
  - the Room Recall object fallback;
  - album visibility;
  - the app share and download menu names;
  - whether one tag-add-file prompts once;
  - name-clash folders in the evidence index;
  - timing.
- **No scheduled tasks were created.**
