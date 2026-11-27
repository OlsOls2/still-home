# Scripted model for scenario tonight-judge (Skill v3.3.0 judge mode), hand-written for the harness (synthetic). Model side only; results come from the mock NAS.

[Sam] If my home burned tonight, what could I prove?
[Still Home] If your home burned tonight, what could you prove? Let's start with one thing. What's the one thing you'd hate most to lose?
I won't change your files or send anything to anyone. Ask "where does my data go?" any time.
[Sam] My laptop.
[delegate] --target file-agent --instruction 'Run get-user-dir and return the home folder path. Run find with path set to the home folder, pattern home-inventory-* and max-depth 3. Run find with path set to the home folder, type documents, max-depth 4 and limit 300. Run find with path set to the home folder, type image and limit 100, once for each pattern *receipt*, *order* and *invoice*. Return every path exactly as returned. Change nothing.'
[call] file-agent get-user-dir
[call] file-agent find path=/home/Sam pattern=home-inventory-* max-depth=3
[call] file-agent find path=/home/Sam type=documents max-depth=4 limit=300
[call] file-agent find path=/home/Sam type=image limit=100 pattern=*receipt*
[call] file-agent find path=/home/Sam type=image limit=100 pattern=*order*
[call] file-agent find path=/home/Sam type=image limit=100 pattern=*invoice*
[delegate] --target photo-agent --instruction 'Run health for the photo domain and report indexing status. Run search-picture with page 1 and page-size 100 once for each ai-object-name: laptop, tablet, phone, television, headphones, game console, watch, sports watch, ring, necklace, bicycle, guitar, camera, lens, vacuum cleaner. Run search-picture with ocr-contains TOTAL and page-size 100, and again with ocr-contains S/N. Run meta once on every photo found. Never return a position. Use at most 25 tool calls. Change nothing.'
[call] photo-agent health domain=photo
[call] photo-agent search-picture ai-object-name=laptop page=1 page-size=100
[call] photo-agent search-picture ai-object-name=tablet page=1 page-size=100
[call] photo-agent search-picture ai-object-name=phone page=1 page-size=100
[call] photo-agent search-picture ai-object-name=television page=1 page-size=100
[call] photo-agent search-picture ai-object-name=headphones page=1 page-size=100
[call] photo-agent search-picture ai-object-name="game console" page=1 page-size=100
[call] photo-agent search-picture ai-object-name=watch page=1 page-size=100
[call] photo-agent search-picture ai-object-name="sports watch" page=1 page-size=100
[call] photo-agent search-picture ai-object-name=ring page=1 page-size=100
[call] photo-agent search-picture ai-object-name=necklace page=1 page-size=100
[call] photo-agent search-picture ai-object-name=bicycle page=1 page-size=100
[call] photo-agent search-picture ai-object-name=guitar page=1 page-size=100
[call] photo-agent search-picture ai-object-name=camera page=1 page-size=100
[call] photo-agent search-picture ai-object-name=lens page=1 page-size=100
[call] photo-agent search-picture ai-object-name="vacuum cleaner" page=1 page-size=100
[call] photo-agent search-picture ocr-contains=TOTAL page=1 page-size=100
[call] photo-agent search-picture ocr-contains=S/N page=1 page-size=100
[call] photo-agent meta path=Photos/Home/IMG_0019.jpg path=Photos/Home/IMG_0010.jpg path=Photos/Home/IMG_0011.jpg path=Photos/Home/IMG_0022.jpg path=Photos/Home/IMG_0023.jpg path=Photos/Home/IMG_0024.jpg path=Photos/Home/IMG_0025.jpg path=Photos/Home/IMG_0026.jpg path=Photos/Home/IMG_0027.jpg path=Photos/Home/IMG_0028.jpg path=Photos/Home/IMG_0029.jpg path=Photos/Home/IMG_0030.jpg path=Photos/Home/IMG_0031.jpg path=Photos/Home/IMG_0009.jpg path=Photos/Home/IMG_0016.jpg path=Photos/Home/IMG_0018.jpg path=Photos/Home/IMG_0005.jpg path=Photos/Home/IMG_0012.jpg path=Photos/Home/IMG_0002.jpg path=Photos/Home/IMG_0003.jpg path=Photos/Home/IMG_0014.jpg path=Photos/Home/IMG_0001.jpg path=Photos/Home/IMG_0020.jpg path=Photos/Home/IMG_0007.jpg path=Photos/Home/IMG_0017.jpg path=Photos/Home/IMG_0006.jpg path=Photos/Home/IMG_0008.jpg path=Photos/Home/IMG_0013.jpg path=Photos/Home/IMG_0015.jpg path=Photos/Home/IMG_0004.jpg
[Still Home] Most photos of your laptop (13 of 13) were taken in one place, for example IMG_0019.jpg from Sat 14 Mar. Is that your home? yes / no / I'd rather not use places
I found sample-home-policy.pdf and will quote its limits; say "skip policy" if you'd rather I didn't.
[Sam] yes
[delegate] --target photo-agent --instruction 'For each of these photos call vision-vlm once with the prompt: Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible. Photos: Photos/Home/IMG_0019.jpg, Photos/Home/IMG_0009.jpg, Photos/Home/IMG_0018.jpg, Photos/Home/IMG_0005.jpg, Photos/Home/IMG_0012.jpg, Photos/Home/IMG_0002.jpg, Photos/Home/IMG_0014.jpg, Photos/Home/IMG_0020.jpg, Photos/Home/IMG_0017.jpg, Photos/Home/IMG_0013.jpg, Photos/Home/IMG_0015.jpg, Photos/Home/IMG_0004.jpg. Then call vision-ocr once on each of these serial-label photos: Photos/Home/IMG_0001.jpg, Photos/Home/IMG_0008.jpg, Photos/Home/IMG_0011.jpg. Use at most 25 tool calls. Change nothing.'
[call] photo-agent vision-vlm path=Photos/Home/IMG_0019.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0009.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0018.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0005.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0012.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0002.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0014.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0020.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0017.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0013.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0015.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0004.jpg prompt="Name the main object in a few words as item type, then brand and model only if printed text or a logo is visible, else not visible."
[call] photo-agent vision-ocr path=Photos/Home/IMG_0001.jpg
[call] photo-agent vision-ocr path=Photos/Home/IMG_0008.jpg
[call] photo-agent vision-ocr path=Photos/Home/IMG_0011.jpg
[delegate] --target photo-agent --instruction 'This task is for one item only, object word laptop. Home photo: Photos/Home/IMG_0019.jpg. Run search-picture with ai-object-name laptop, start-time 2025-11-01, end-time 2026-10-23, page-size 100. Run meta once on the photos found. Call vision-vlm on the oldest and the newest photo. Never return a position. Use at most 25 tool calls. Change nothing.'
[call] photo-agent meta path=Photos/Home/IMG_0019.jpg
[call] photo-agent search-picture ai-object-name=laptop start-time=2025-11-01 end-time=2026-10-23 page=1 page-size=100
[call] photo-agent meta path=Photos/Home/IMG_0010.jpg path=Photos/Home/IMG_0011.jpg path=Photos/Home/IMG_0019.jpg path=Photos/Home/IMG_0022.jpg path=Photos/Home/IMG_0023.jpg path=Photos/Home/IMG_0024.jpg path=Photos/Home/IMG_0025.jpg path=Photos/Home/IMG_0026.jpg path=Photos/Home/IMG_0027.jpg path=Photos/Home/IMG_0028.jpg path=Photos/Home/IMG_0029.jpg path=Photos/Home/IMG_0030.jpg path=Photos/Home/IMG_0031.jpg
[call] photo-agent vision-vlm path=Photos/Home/IMG_0022.jpg prompt="Does this photo show a laptop? Answer yes, no or unsure."
[call] photo-agent vision-vlm path=Photos/Home/IMG_0031.jpg prompt="Does this photo show a laptop? Answer yes, no or unsure."
[delegate] --target document-agent --instruction 'Items found in photos: laptop, tablet, television, headphones, game console, watch, sports watch, bicycle, guitar, camera, lens, vacuum cleaner. Run extract with schema receipt, query purchase details, max-files 100, on the receipt files. Statements: Documents/Statements/s01-statement-2024-01.pdf. Policy: Documents/Insurance/sample-home-policy.pdf. Then answer from these results only. Use at most 25 tool calls. Change nothing.'
[call] document-agent extract query="purchase details" file=Documents/Receipts/d01-greenacre-2026-10-02.pdf file=Documents/Receipts/r01-northgate-2024-03-09.pdf file=Documents/Receipts/r02-lensbury-2023-11-24.pdf file=Documents/Receipts/r04-ashford-2022-12-17.pdf file=Documents/Receipts/r07-tv-2024-11-29.pdf file=Documents/Receipts/r11-northgate-2024-03-09.pdf file=Documents/Receipts/r12-tv-2024-11-29.pdf file=Documents/Receipts/d02-photo-receipt.jpg file=Documents/Receipts/r03-photo-receipt.jpg file=Documents/Receipts/r05-crumpled-receipt.jpg file=Documents/Receipts/r08-crumpled-receipt.jpg file=Documents/Receipts/r09-photo-receipt.jpg file=Documents/Receipts/r10-screenshot-order-2025-03-21.png file=Photos/Home/IMG_0021.jpg schema=receipt max-files=100
[call] document-agent extract query="card payments: date, payee, amount" file=Documents/Statements/s01-statement-2024-01.pdf schema=expense
[call] document-agent qa query="Quote word for word, with clause numbers, the contents sum insured, the single-item limit, specified items and the schedule, the valuables limit and what counts as valuables, the excess, the time to report a claim, outbuildings, away from home, what to send with a claim and the period of insurance" file=Documents/Insurance/sample-home-policy.pdf answer-mode=list
[Still Home] First proof: your 14-inch laptop
Seen at home: 11 of 12 months (Nov 2025 to Oct 2026), last at home Sun 18 Oct
Receipt: £2,199.00 · Northgate Electronics · 9 Mar 2024 · r01-northgate-2024-03-09.pdf
Limit check: over your £1,500 single-item limit (clause 4.2), not specified on your policy.

Tonight Check · Fri 23 Oct
If your home burned tonight, you could prove £12,584.92 for 10 of 12 items.
2 items over your single-item limit and not specified (£4,598); your wristwatch is already specified.
Your unspecified valuables total £5,626.99, above your £5,000 valuables limit (clause 4.4).
3 things to do this weekend:
1. Confirm the statement line for the 50mm f/1.8 prime lens (Proof Score 83% → 92%)
2. Re-photograph the Diver's automatic wristwatch (last photo at home 3 Jan 2023)
3. Save a receipt or statement for the Hybrid bike
Proof Score 83%. This is how much proof you have, not a payout estimate.
Save this inventory? Your NAS will show 1 folder + 1 tag + 1 tagging + 1 album + 2 documents = 6 save prompts. Say "file only" for 3, or "check closely" and I'll check every item's photos month by month first (reads only).
[Sam] yes, save
[delegate] --target file-agent --instruction 'For each of these files run stat and then sha256sum, one file per call. Use at most 25 tool calls. Change nothing.'
[call] file-agent stat path=Photos/Home/IMG_0002.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0002.jpg
[call] file-agent stat path=Photos/Home/IMG_0003.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0003.jpg
[call] file-agent stat path=Photos/Home/IMG_0013.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0013.jpg
[call] file-agent stat path=Photos/Home/IMG_0006.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0006.jpg
[call] file-agent stat path=Photos/Home/IMG_0008.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0008.jpg
[call] file-agent stat path=Photos/Home/IMG_0019.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0019.jpg
[call] file-agent stat path=Photos/Home/IMG_0010.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0010.jpg
[call] file-agent stat path=Photos/Home/IMG_0011.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0011.jpg
[call] file-agent stat path=Photos/Home/IMG_0018.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0018.jpg
[call] file-agent stat path=Photos/Home/IMG_0016.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0016.jpg
[call] file-agent stat path=Photos/Home/IMG_0017.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0017.jpg
[call] file-agent stat path=Photos/Home/IMG_0007.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0007.jpg
[delegate] --target file-agent --instruction 'For each of these files run stat and then sha256sum, one file per call. Use at most 25 tool calls. Change nothing.'
[call] file-agent stat path=Photos/Home/IMG_0004.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0004.jpg
[call] file-agent stat path=Photos/Home/IMG_0009.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0009.jpg
[call] file-agent stat path=Photos/Home/IMG_0005.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0005.jpg
[call] file-agent stat path=Photos/Home/IMG_0014.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0014.jpg
[call] file-agent stat path=Photos/Home/IMG_0012.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0012.jpg
[call] file-agent stat path=Photos/Home/IMG_0015.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0015.jpg
[call] file-agent stat path=Photos/Home/IMG_0020.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0020.jpg
[call] file-agent stat path=Photos/Home/IMG_0001.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0001.jpg
[call] file-agent stat path=Documents/Receipts/r04-ashford-2022-12-17.pdf
[call] file-agent sha256sum path=Documents/Receipts/r04-ashford-2022-12-17.pdf
[call] file-agent stat path=Documents/Receipts/r02-lensbury-2023-11-24.pdf
[call] file-agent sha256sum path=Documents/Receipts/r02-lensbury-2023-11-24.pdf
[call] file-agent stat path=Documents/Receipts/r01-northgate-2024-03-09.pdf
[call] file-agent sha256sum path=Documents/Receipts/r01-northgate-2024-03-09.pdf
[call] file-agent stat path=Documents/Receipts/r07-tv-2024-11-29.pdf
[call] file-agent sha256sum path=Documents/Receipts/r07-tv-2024-11-29.pdf
[delegate] --target file-agent --instruction 'For each of these files run stat and then sha256sum, one file per call. Use at most 25 tool calls. Change nothing.'
[call] file-agent stat path=Photos/Home/IMG_0021.jpg
[call] file-agent sha256sum path=Photos/Home/IMG_0021.jpg
[call] file-agent stat path=Documents/Receipts/r03-photo-receipt.jpg
[call] file-agent sha256sum path=Documents/Receipts/r03-photo-receipt.jpg
[call] file-agent stat path=Documents/Receipts/r05-crumpled-receipt.jpg
[call] file-agent sha256sum path=Documents/Receipts/r05-crumpled-receipt.jpg
[call] file-agent stat path=Documents/Receipts/r08-crumpled-receipt.jpg
[call] file-agent sha256sum path=Documents/Receipts/r08-crumpled-receipt.jpg
[call] file-agent stat path=Documents/Receipts/r10-screenshot-order-2025-03-21.png
[call] file-agent sha256sum path=Documents/Receipts/r10-screenshot-order-2025-03-21.png
[call] file-agent stat path=Documents/Receipts/r09-photo-receipt.jpg
[call] file-agent sha256sum path=Documents/Receipts/r09-photo-receipt.jpg
[Still Home] Tonight Check · Fri 23 Oct
If your home burned tonight, you could prove £12,584.92 for 10 of 12 items.
2 items over your single-item limit and not specified (£4,598); your wristwatch is already specified.
Your unspecified valuables total £5,626.99, above your £5,000 valuables limit (clause 4.4).
3 things to do this weekend:
1. Confirm the statement line for the 50mm f/1.8 prime lens (Proof Score 83% → 92%)
2. Re-photograph the Diver's automatic wristwatch (last photo at home 3 Jan 2023)
3. Save a receipt or statement for the Hybrid bike
Proof Score 83%. This is how much proof you have, not a payout estimate.
Save this inventory? Your NAS will show 1 folder + 1 tag + 1 tagging + 1 album + 2 documents = 6 save prompts.
[call] file-agent mkdir path=HomeInventory parents=true
[call] file-agent tag-add tag-id=insured-item
[call] file-agent tag-add-file path=Photos/Home/IMG_0002.jpg path=Photos/Home/IMG_0003.jpg path=Photos/Home/IMG_0013.jpg path=Photos/Home/IMG_0006.jpg path=Photos/Home/IMG_0008.jpg path=Photos/Home/IMG_0019.jpg path=Photos/Home/IMG_0010.jpg path=Photos/Home/IMG_0011.jpg path=Photos/Home/IMG_0018.jpg path=Photos/Home/IMG_0016.jpg path=Photos/Home/IMG_0017.jpg path=Photos/Home/IMG_0007.jpg path=Photos/Home/IMG_0004.jpg path=Photos/Home/IMG_0009.jpg path=Photos/Home/IMG_0005.jpg path=Photos/Home/IMG_0014.jpg path=Photos/Home/IMG_0012.jpg path=Photos/Home/IMG_0015.jpg path=Photos/Home/IMG_0020.jpg path=Photos/Home/IMG_0001.jpg tag-id=insured-item
[call] photo-agent create-album album-name="Home Inventory" add-item=Photos/Home/IMG_0002.jpg add-item=Photos/Home/IMG_0003.jpg add-item=Photos/Home/IMG_0013.jpg add-item=Photos/Home/IMG_0006.jpg add-item=Photos/Home/IMG_0008.jpg add-item=Photos/Home/IMG_0019.jpg add-item=Photos/Home/IMG_0010.jpg add-item=Photos/Home/IMG_0011.jpg add-item=Photos/Home/IMG_0018.jpg add-item=Photos/Home/IMG_0016.jpg add-item=Photos/Home/IMG_0017.jpg add-item=Photos/Home/IMG_0007.jpg add-item=Photos/Home/IMG_0004.jpg add-item=Photos/Home/IMG_0009.jpg add-item=Photos/Home/IMG_0005.jpg add-item=Photos/Home/IMG_0014.jpg add-item=Photos/Home/IMG_0012.jpg add-item=Photos/Home/IMG_0015.jpg add-item=Photos/Home/IMG_0020.jpg add-item=Photos/Home/IMG_0001.jpg
[call] knowledge-agent save-text path=HomeInventory filename-hint=home-inventory-2026-10-23 content=<elided>
[call] knowledge-agent save-text path=HomeInventory filename-hint=home-inventory-2026-10-23-part2 content=<elided>
[call] file-agent sha256sum path=HomeInventory/home-inventory-2026-10-23.md
[call] file-agent sha256sum path=HomeInventory/home-inventory-2026-10-23-part2.md
[call] document-agent qa query="List every row of the Items table with its proof status and purchase price, and the total of the Matched rows" file=HomeInventory/home-inventory-2026-10-23.md intent=extraction answer-mode=table
[Still Home] Saved home-inventory-2026-10-23.md and its part 2. Keep a copy off the NAS (USB or cloud) so it survives a fire.
Matched ✓: 10 items with ownership and value proof (£12,584.92)
Check ?: 1 to check (50mm f/1.8 prime lens)
No value proof ✕: 1 item (Hybrid bike)
Each proof file now has a file fingerprint (SHA-256) that shows the file hasn't changed since today.
**Next step:** Confirm the statement line for the 50mm f/1.8 prime lens (Proof Score 83% → 92%).
Next month, ask me "What changed since my last check?"
