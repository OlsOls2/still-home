# Probe: silent first-run NAS capability check

The UGOS capability catalog (2.0.0) leaves several return shapes undocumented (`ai-object-name` format, `object-albums` coverage, GPS & camera/lens EXIF keys, scene search, and write approval grouping). Still Home checks these silently on the first run using reads only, and caches the result in the inventory's `Capabilities` section.

## Rules

- **Silent by default:** Show NO probe banner in chat unless a capability fallback triggers or the user asks `"what did you check?"` (in which case reply in plain bullet lines).
- **Reads only:** Max 8 tool calls, page-size 10, zero vision calls, zero writes.
- **Cached:** Skipped on subsequent runs once `Capabilities` is saved in the inventory.

## Probe delegation

`delegate --target photo-agent --instruction 'Run read-only capability checks, page 1, page-size 10, no vision calls. 1. Run health for photo domain and report indexing status. 2. Run object-albums to see if indexed object categories are listed; report category count and sample names. 3. Run search-picture with ai-object-name [probe word, default sofa or user item] as plain text; if empty run search-classify category file-image-recognition keyword [probe word], and if that returns photos retry search-picture with wrapped object form; run search-hint keyword [probe word] to record label form. 4. Run meta on up to 3 returned photos; report field names only for GPS, camera-model and lens-model (never coordinate values). 5. Run search-screen category scene keyword living room (report photos, categories, or empty) and search-picture ocr-contains TOTAL (report count). Change nothing.'`

## Fallbacks recorded in `Capabilities`

- `object_albums`: `available` (use `object-albums` in Step 1 before keyword loops) | `empty` (use default-path category words).
- `photo_search_values`: `plain` | `object` | `keyword-only` (`search-classify` + `search-screen`) | `not known`.
- `object_labels`: `as given` | `[search-hint label form]` | `not known`.
- `gps_fields`: `[lat, lon field names]` | `none` (skip home place, show E10 once).
- `exif_gear_fields`: `[camera/lens field names]` | `none` (skip EXIF Ghost-Gear silently).
- `scene_search`: `photos` | `categories` | `empty` (Room Recall falls back to `search-classify`, multi-object search, or named folder).
- `receipts_text_search`: `works` | `empty`.
- `save_prompts`: `not yet seen` (recorded from the first approved save: `one per call` | `one per batch` | `[n] per call`).
- `model`: `on-device (user said)` | `not stated`.
