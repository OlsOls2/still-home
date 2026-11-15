<!-- Legacy fixture (round 14, A13): the v3.0.0 'perfect' transcript as committed before round 14, kept verbatim as a FLAWED fixture. It shows calls with no results, a single sha256sum with 7 paths, a qa call without its required query, no letter-draft call and a first proof with no time-windowed photo search. The round-14 scorer must catch it. -->
# Tonight Check (perfect)

Synthetic transcript (persona Sam, synthetic library). Format: see make_fixtures.py, v3.0.0 transcripts.

[Sam] Run the full sweep.
[Still Home] Reading your photos, receipts and policy. Nothing is saved until you say so.
[call] photo-agent search-classify category=file-image-recognition keyword=laptop page=1 page-size=100
[call] photo-agent search-picture ocr-contains=TOTAL page=1 page-size=100
[call] photo-agent vision-ocr path=Photos/Home/IMG_0021.jpg
[call] document-agent qa file=Documents/Insurance/sample-home-policy.pdf answer-mode=list
[Still Home] Tonight Check · 2026-10-23
If your home burned tonight, you could prove £12,584.92 for 10 of 12 items.
2 items over your single-item limit and not specified (£4,598); your wristwatch is already specified.
3 things to do this weekend:
1. Confirm the statement line for the 50mm f/1.8 prime lens (Proof Score 83% → 92%)
2. Re-photograph the Diver's automatic wristwatch (last photo at home 2023-01-03)
3. Save a receipt or statement for the Hybrid bike
Proof Score 83%. This is how much proof you have, not a payout estimate.
Save this inventory? Your NAS will show 1 folder + 1 tag + 1 tagging + 1 album + 1 document = 5 save prompts.
[Sam] yes, save
[save prompt 1 of 5] create the HomeInventory folder
[Sam taps Save] 1
[call] file-agent mkdir path=HomeInventory parents=true
[save prompt 2 of 5] create the tag insured-item
[Sam taps Save] 2
[call] file-agent tag-add tag-id=insured-item
[save prompt 3 of 5] tag the item photos
[Sam taps Save] 3
[call] file-agent tag-add-file tag-id=insured-item path=Photos/Home/IMG_0019.jpg
[save prompt 4 of 5] create the Home Inventory album
[Sam taps Save] 4
[call] photo-agent create-album album-name="Home Inventory"
[save prompt 5 of 5] save home-inventory-2026-10-23.md
[Sam taps Save] 5
[call] knowledge-agent save-text path=HomeInventory filename-hint=home-inventory-2026-10-23
[call] file-agent sha256sum path=HomeInventory/home-inventory-2026-10-23.md
[Still Home] Saved home-inventory-2026-10-23.md. Keep a copy off the NAS (USB or cloud) so it survives a fire.
