# Probe: what this NAS supports (first run)

The UGREEN capability catalog (2.0.0) leaves five things undocumented that Still Home depends on. Rather than guess, the Skill checks them itself on the first run, before anything else, and picks a fallback for each one that fails. Everything here is **pending NAS validation**: the checks are designed against the catalog, not yet run on a NAS.

## Rules

- **Reads only.** The probe never creates, tags, moves or saves anything. Checks 4 and 5 involve writes, so the probe only prepares them; their result is filled in the first time the user approves that write anyway (see each check).
- **About 5 calls**: one `health` call for the photo domain, then one or two per check for checks 1, 2, 3 and 5; at most 8 in all, page-size 10, no vision model. Check 4 has no call (below).
- **One line to the user**, and only this line: "Checked what this NAS supports: 4 checks now, 1 more at your first save." No results, field names or fallbacks are shown unless the user asks ("what did you check?"), in which case each check is given in one plain line.
- **When it runs**: on the first run in either mode, before Step 0's results are used. If a saved inventory already has a `capabilities` section, those results are reused and the probe is skipped (no line shown). It runs again only when the user asks ("check this NAS again"), or for one check whose recorded fallback later fails during a run.
- **Where results go**: the `capabilities` section of the inventory record ([inventory-record.md](inventory-record.md)), saved with the inventory at Step 8. Until the first save they are held for the run. In Incident mode with no saved inventory they are used for the claim run, never written into the claim pack, and saved with the inventory offered afterwards.
- **Probe word**: checks 1 to 3 need a word that is likely to be in any home library. Use "sofa" (or the user's language equivalent); if the user has already named an item ("the laptop"), use that item's object word instead.

## The delegation

`delegate --target photo-agent --instruction 'Run these read-only checks with page 1 and page-size 10 and report each result. First run health for the photo domain and report indexing status. Check 1: search-picture with ai-object-name [probe word] as plain text; if empty, search-classify with category file-image-recognition and the same keyword, and if that finds photos, search-picture again with the value as an object; report each count, then run search-hint with keyword [probe word] and report the label it suggests, as text only. Check 2: meta on up to 3 photos from check 1; return the field names only, and which hold a position, never their values. Check 3: search-screen with category scene and keyword living room; report photos, only categories or nothing. Check 5: search-picture with ocr-contains TOTAL in the form check 1 found; report the count. Check 4 is not run now. Call no vision model. Change nothing. If a check has no results, say so.'`

## The five checks

### 1. Photo-search value format

The catalog types `ai-object-name`, `ocr-contains` and `dir` in `search-picture` as `object` and shows no example value.

- **Call**: `search-picture` with `ai-object-name` set to the probe word as plain text, page 1, page-size 10. If that is empty: `search-classify` with `category file-image-recognition` and the same word as `keyword`. If classify finds photos but the plain search did not, repeat `search-picture` with the value wrapped as an object (for example `{"name": "sofa"}`).
- **Pass**: the plain `search-picture` returns photo records with IDs and paths → `photo_search_values: plain`.
- **Fallback**:
  - the wrapped form works → `photo_search_values: object`, and `ai-object-name`, `ocr-contains` and `dir` are passed in that form everywhere;
  - neither works while classify finds photos → `photo_search_values: keyword-only`: object searches use `search-classify` (category file-image-recognition), receipt text uses `search-screen` (category ocr), folders use file-agent `find` plus `meta`;
  - classify also finds nothing → `photo_search_values: not known (no photos of [word])`; the check is repeated with the first object word of Step 1 and the result recorded then. Never reported to the user as "no photos" until one of these searches has returned something.
- **Search words (v3.2.0)**: the same check runs `search-hint` with the probe word and records the label form it suggests (`object_labels`: as given, a different form such as capitalised or another language, or not known). Later searches send object words in that form, and each item's other words ([default-path.md](default-path.md), Search words) are tried before anything is called missing. One more read call; the probe stays within 8.
- **Recorded**: `photo_search_values` and `object_labels`.

### 2. meta GPS field names

The catalog says `meta` returns EXIF data but not what the position fields are called.

- **Call**: `meta` on up to 3 photo paths returned by check 1.
- **Pass**: a latitude and longitude come back → record the two field names (never the values) → `gps_fields: [latitude name], [longitude name]`.
- **Fallback**: no position fields on any of the 3 → `gps_fields: none`. The Possession Timeline counts by date only, every photo is "place not recorded", the home-place question is skipped and the user sees E10 once when it matters. If the 3 photos simply had no position but others might (a scanned print, a camera without GPS), the check is repeated once on the first 3 item photos of Step 1.
- **Recorded**: `gps_fields`. Positions themselves are discarded as in [possession-timeline.md](possession-timeline.md).

### 3. Scene search returns

Room Recall depends on `search-screen` with `category scene`; the room-word vocabulary and the return shape are not documented.

- **Call**: `search-screen` with `category scene`, `keyword` "living room", page 1, page-size 10.
- **Pass**: photo records with IDs and paths → `scene_search: photos`.
- **Fallback**:
  - only categories, or nothing → `scene_search: categories` or `scene_search: empty`. Room Recall then goes straight to `search-classify` with the room word, then the everyday-object search (at least 2 of the room's objects per photo, [room-recall.md](room-recall.md)), then a folder the user names (E9).
- **Recorded**: `scene_search`. "Empty" on this NAS may only mean there are no living-room photos; it changes the order of searches, never the result shown to the user.

### 4. Document-write approval granularity

`save-text` is a state change with workflow approval. Whether UGOS shows one save prompt per call, one per batch, or more, is not documented. This cannot be tested without writing, so it is **inferred from the first write the user approves anyway**.

- **Call**: none during the probe. Until known, `save_prompts: not yet seen`, and every announced count assumes one save prompt per write call (Quick pack: 1 folder + 3 documents = 4).
- **Pass**: at the first write batch (the inventory save, a draft save or a Quick pack), the number of prompts UGOS shows equals the announced count → `save_prompts: one per call`.
- **Fallback**:
  - fewer prompts than announced → `save_prompts: one per batch` (or the observed pattern); later announcements use the observed count;
  - more prompts than announced → say so with the new total before continuing (the user may decline), and record `save_prompts: [n] per call`.
- **Recorded**: `save_prompts`, with the date first seen.

### 5. create-album-condition with `ocr-contains` TOTAL

The optional "Receipts to file" smart album uses `create-album-condition` with `ocr-contains` TOTAL. In the catalog that parameter carries an enum (image, video, folder, oexe) that looks like file types, so TOTAL may be rejected. Creating an album is a write, so the probe checks only the read half.

- **Call**: `search-picture` with `ocr-contains` TOTAL (in the format check 1 found), page 1, page-size 10.
- **Pass (read half)**: receipt-like photos come back → `receipts_text_search: works`, and the album may be offered after the draft.
- **Pass (write half)**: only if the user says yes to the album at Step 8: `create-album-condition` returns an `album_uuid` and, on the next run, `album-detail` shows receipt photos → `receipts_album: made`.
- **Fallback**:
  - the TOTAL search returns nothing → `receipts_text_search: empty`; the album is not offered (`receipts_album: not offered`) and receipts are found by `search-screen` category ocr and file names;
  - the NAS rejects TOTAL when creating → `receipts_album: rejected`; the one-line notice ("The receipts album isn't available on this NAS; your receipts are still found by their text"), and the save-prompt count drops by one;
  - the user declines → `receipts_album: declined`.
- In every case the Step 3 text searches still run, so nothing depends on the album.
- **Recorded**: `receipts_text_search` and `receipts_album`.

## What is recorded

The `capabilities` section, exactly as laid out in [inventory-record.md](inventory-record.md):

```
## Capabilities (checked YYYY-MM-DD)
photo_search_values: plain | object | keyword-only | not known
object_labels: as given | [label form search-hint returned, such as capitalised or another language] | not known
gps_fields: [latitude name], [longitude name] | none
scene_search: photos | categories | empty
save_prompts: not yet seen | one per call | one per batch | [n] per call (seen YYYY-MM-DD)
receipts_text_search: works | empty
receipts_album: not offered | declined | made | rejected
model: on-device (user said) | not stated
```

`model` is not a check: it is set only when the user says which model the NAS assistant uses, and it decides the privacy line ([disclosures.md](disclosures.md)). Field names are recorded; positions, photo paths and file contents never are.
