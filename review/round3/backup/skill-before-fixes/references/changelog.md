# Changelog

## 2.0.0

Differentiators:

- Proof baseline: every confirmed evidence file is fingerprinted the day the inventory is saved; at claim time each file is re-checked and reported "unchanged since [date]", "changed since inventory" or "found during this claim".
- Ownership and value proof are shown separately; bank and card statement lines are accepted as value proof after the user confirms them.
- Proof Score, burglary drill line and the three cheapest actions that raise the score.
- Quote-only policy limits check: sum insured, single-item limit, valuables limit, specified items, bicycle limit, excess, notification limit, theft conditions and the average clause.
- Last-seen list of items not photographed for more than 12 months.
- Incident mode works without a saved inventory through a targeted proof search for the named items.
- Separate theft and damage paths: crime reference, circumstances block, first-hours checklists, police serial list; damage photos found by date, before gallery, emergency-cost receipts and a damage letter with no camera section.
- Insurer-ready pack: cover summary, item blocks with purchase price, replacement cost for the user to add and age, numbered evidence index with copy checks, slim and full packs.

Technical changes:

- Receipts found by their text (ocr-contains, OCR and screen search) as well as by file name.
- Run budget per run, one category per identification call, vision on the primary photo only, label reading only on photos whose text mentions a serial; resumable drafts.
- Hard-coded timezone line removed; the NAS timezone is used, with an offset for each end of the window. "Last night" means 18:00 yesterday to 08:00 today, confirmed.
- Tag id read again after tag-add; all files tagged in one tag-add-file call.
- Cameras listed for every status with include-deleted; camera choice; person names stripped from summaries; snapshots requested with purpose export_request and copied into the pack when a file is returned.
- Matching rule 0: a serial or IMEI printed on a receipt that equals the confirmed serial.
- Inventories always saved in a fixed HomeInventory folder.
- Claim folder created with one mkdir with parents true; copies one per call with the exact prompt count announced.
- Conversation templates, capability map, policy check and incident paths moved into references.

## 1.1.0

Photo groups kept whole for serial reading; vision fallback for receipts; exact saved table, ISO dates and non-item receipt exclusion; previous-inventory load and refresh diff; all-status cameras and DST-aware windows; SHA-256 of originals and copies; index fallback and per-category caps; serial and IMEI confirmation.

## 1.0.0

Round 1 submission.
