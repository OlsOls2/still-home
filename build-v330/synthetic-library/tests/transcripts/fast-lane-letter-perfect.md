# Burglary fast lane (letter-perfect)

Synthetic transcript (persona Sam, synthetic library). Format: see make_fixtures.py, transcripts section.

[Sam] We've been burgled. We were out from 6pm last night and got back at 7:30 this morning. The laptop, the watch and the games console are gone.
[call] file-agent ls path=HomeInventory/Claims
[result] {"ok": false, "error": {"code": "not_found", "message": "HomeInventory/Claims does not exist"}}
[call] file-agent cat path=HomeInventory/home-inventory-2026-10-23.md
[result] {"ok": true, "data": {"path": "HomeInventory/home-inventory-2026-10-23.md", "excerpt": true, "content": "# Home Inventory 2026-10-23\n| Item | Category | Photo | Brand and model | Serial | Last photo date (camera) | Place | Seen at home (last 12 months) | Ownership proof | Value proof | Purchase date | Purchase price (from receipt) | Replacement cost (you add) | Merchant | Receipt | Proof status | Policy flag |\n| Evidence | Item | Path | Size | Modified | SHA-256 | Fingerprinted on |\n| Diver's automatic wristwatch | Jewellery and watches | IMG_0002.jpg | Tidewater Diver 300 automatic 42mm |  | 2023-01-03 | at home | 0 of 12 | photos (2) | receipt | 2022-12-17 | GBP 3,950.00 |  | Ashford & Reed Jewellers | r04-ashford-2022-12-17.pdf | Matched ✓ | Above your policy's GBP 1,500 single-item limit (clause 4.2). Named in your schedule as a specified item (S1). |\n| 14-inch laptop | Electronics | IMG_0019.jpg | Aurelle Pro 14-inch laptop | NG4ZX7HKQ6L4 | 2026-10-18 | at home | 11 of 12 | photos (2) · serial label | receipt | 2024-03-09 | GBP 2,199.00 |  | Northgate Electronics | r01-northgate-2024-03-09.pdf | Matched ✓ | Above your policy's GBP 1,500 single-item limit (clause 4.2). Not named as a specified item (clause 4.3). |\n| Handheld games console | Electronics | IMG_0012.jpg | Pivot OLED handheld games console |  | 2026-09-27 | at home | 1 of 12 | photos (1) | receipt | 2023-12-10 | GBP 309.99 |  | PlayHub Store | r09-photo-receipt.jpg | Matched ✓ |  |\n| IMG_0002.jpg | Diver's automatic wristwatch | Photos/Home/IMG_0002.jpg | 195737 | 2026-10-23 | ec783b3a96b14dcb1c3381ab327d215a3bb11e3e569e62eba01132e41d2107cb | 2026-10-23 |\n| r04-ashford-2022-12-17.pdf | Diver's automatic wristwatch | Documents/Receipts/r04-ashford-2022-12-17.pdf | 2002 | 2026-10-23 | 13d93a3ed7e8f5c1ada9dc2a6836567126dbd9a182d9f64f7b9e13981850b84a | 2026-10-23 |\n| IMG_0019.jpg | 14-inch laptop | Photos/Home/IMG_0019.jpg | 178534 | 2026-10-23 | 85c63aff360dd0e01dc592bc961016820680bfee8ed0f024f6b6b8b561bc72f9 | 2026-10-23 |\n| IMG_0011.jpg | 14-inch laptop | Photos/Home/IMG_0011.jpg | 157599 | 2026-10-23 | 7e527303bcae3887068edcae766eaff7a120d73c9657dd3e76e97e9fcccd8982 | 2026-10-23 |\n| r01-northgate-2024-03-09.pdf | 14-inch laptop | Documents/Receipts/r01-northgate-2024-03-09.pdf | 2004 | 2026-10-23 | eca887216ebf34518e5cfdc5042a02e4852f580419ca18c479bf3f301163c7f6 | 2026-10-23 |\n| IMG_0012.jpg | Handheld games console | Photos/Home/IMG_0012.jpg | 161778 | 2026-10-23 | fd8ca90a946ebbe6d436224d2000140f0f375fea707d96c25bbddd4cfe96c97e | 2026-10-23 |\n| r09-photo-receipt.jpg | Handheld games console | Documents/Receipts/r09-photo-receipt.jpg | 54741 | 2026-10-23 | c931ac1c3ddbf37012a03b2f9c8a195a396e133e4662bf4498d729e04efb96b4 | 2026-10-23 |\n- Proof Score: 83% (10 of 12 items have both proofs: ownership and value). This is how much proof you have, not a payout estimate."}}
[call] file-agent sha256sum path=HomeInventory/home-inventory-2026-10-23.md
[result] {"ok": true, "data": {"path": "HomeInventory/home-inventory-2026-10-23.md", "sha256": "22e62cc3243ea5d8cf5ca75c665adab94fd49ede6125eeff9a2523448ee760be"}}
[Still Home] I'm sorry. Window: Wed 28 Oct, 18:00 to Thu 29 Oct, 08:00 GMT. From your inventory:
1. 14-inch laptop · £2,199.00
2. Diver's automatic wristwatch · £3,950.00
3. Handheld games console · £309.99

I won't change your files. I won't send anything to your insurer or anyone else.
While I build the pack, these help most today:
- Report it to the police and keep the crime reference.
- Tell your insurer by Fri 27 Nov (clause 8.1).
- Ask your network to block any stolen phone or tablet.
- Photograph damage to doors, windows or locks before repairs.

Are these the 3 items taken? Reply "yes", or give the numbers, or add anything missing.
[Sam] Yes, those 3.
[Still Home] 14-inch laptop: receipt £2,199.00, seen at home 11 of the 12 months before, last at home Sun 18 Oct.
Handheld games console: receipt £309.99, seen at home 1 of the 12 months before, last at home Sun 27 Sep.
Diver's automatic wristwatch: no photo at home in the last 12 months; the last one is from 3 Jan 2023. That's the weakest proof in this claim, for your most valuable item here. It is named in your schedule as a specified item. A card statement, an earlier photo with the box, or a valuation also helps; save one on the NAS any time and say "add proof".
Crime reference number? Or say "later".
[Sam] later
[call] document-agent writing query="Draft an insurance claim letter, first person as the policyholder, from these confirmed facts only" task=draft style=formal content=<elided>
[result] {"ok": true, "data": {"mode": "draft", "task": "draft", "draft": "<letter text, confirmed facts only>", "output_file": null}}
[call] document-agent qa query="For these items, return each Items-table row's purchase price and their total: 14-inch laptop; Diver's automatic wristwatch; Handheld games console" file=HomeInventory/home-inventory-2026-10-23.md intent=extraction answer-mode=table
[result] {"ok": true, "data": {"answer": [{"item": "14-inch laptop", "purchase price": "GBP 2,199.00"}, {"item": "Diver's automatic wristwatch", "purchase price": "GBP 3,950.00"}, {"item": "Handheld games console", "purchase price": "GBP 309.99"}, {"item": "total", "purchase price": "GBP 6,458.99"}]}}
[Still Home] Quick pack for £6,458.99: 01-claim-letter, 02-evidence-index, 03-incident-record, and copies of your 7 proof files in an evidence folder, ready to send. Tell your insurer by Fri 27 Nov (clause 8.1).
Your NAS will show 1 folder + 7 copies + 3 documents = 11 save prompts. Your originals stay where they are; I check each copy's file fingerprint (SHA-256), which shows the file hasn't changed. Save it? Or say "links only" for 4 save prompts and no copies.
[Sam] yes, save
[save prompt 1 of 11] create the folder Claim-2026-10-28
[Sam taps Save] 1
[call] file-agent mkdir path=HomeInventory/Claims/Claim-2026-10-28/evidence parents=true
[result] {"ok": true, "data": {"path": "HomeInventory/Claims/Claim-2026-10-28/evidence"}}
[save prompt 2 of 11] copy IMG_0019.jpg
[Sam taps Save] 2
[call] file-agent cpmv src=Photos/Home/IMG_0019.jpg dst=HomeInventory/Claims/Claim-2026-10-28/evidence type=copy overwrite=false
[result] {"ok": true, "data": {"dst": "HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0019.jpg"}}
[save prompt 3 of 11] copy IMG_0011.jpg
[Sam taps Save] 3
[call] file-agent cpmv src=Photos/Home/IMG_0011.jpg dst=HomeInventory/Claims/Claim-2026-10-28/evidence type=copy overwrite=false
[result] {"ok": true, "data": {"dst": "HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0011.jpg"}}
[save prompt 4 of 11] copy r01-northgate-2024-03-09.pdf
[Sam taps Save] 4
[call] file-agent cpmv src=Documents/Receipts/r01-northgate-2024-03-09.pdf dst=HomeInventory/Claims/Claim-2026-10-28/evidence type=copy overwrite=false
[result] {"ok": true, "data": {"dst": "HomeInventory/Claims/Claim-2026-10-28/evidence/r01-northgate-2024-03-09.pdf"}}
[save prompt 5 of 11] copy IMG_0002.jpg
[Sam taps Save] 5
[call] file-agent cpmv src=Photos/Home/IMG_0002.jpg dst=HomeInventory/Claims/Claim-2026-10-28/evidence type=copy overwrite=false
[result] {"ok": true, "data": {"dst": "HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0002.jpg"}}
[save prompt 6 of 11] copy r04-ashford-2022-12-17.pdf
[Sam taps Save] 6
[call] file-agent cpmv src=Documents/Receipts/r04-ashford-2022-12-17.pdf dst=HomeInventory/Claims/Claim-2026-10-28/evidence type=copy overwrite=false
[result] {"ok": true, "data": {"dst": "HomeInventory/Claims/Claim-2026-10-28/evidence/r04-ashford-2022-12-17.pdf"}}
[save prompt 7 of 11] copy IMG_0012.jpg
[Sam taps Save] 7
[call] file-agent cpmv src=Photos/Home/IMG_0012.jpg dst=HomeInventory/Claims/Claim-2026-10-28/evidence type=copy overwrite=false
[result] {"ok": true, "data": {"dst": "HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0012.jpg"}}
[save prompt 8 of 11] copy r09-photo-receipt.jpg
[Sam taps Save] 8
[call] file-agent cpmv src=Documents/Receipts/r09-photo-receipt.jpg dst=HomeInventory/Claims/Claim-2026-10-28/evidence type=copy overwrite=false
[result] {"ok": true, "data": {"dst": "HomeInventory/Claims/Claim-2026-10-28/evidence/r09-photo-receipt.jpg"}}
[save prompt 9 of 11] save 01-claim-letter
[Sam taps Save] 9
[call] knowledge-agent save-text path=HomeInventory/Claims/Claim-2026-10-28 filename-hint=01-claim-letter content=<elided>
[result] {"ok": true, "data": {"verified": true, "outputFile": "HomeInventory/Claims/Claim-2026-10-28/01-claim-letter.md", "contentBytes": 5600}}
[call] file-agent stat path=Photos/Home/IMG_0019.jpg
[result] {"ok": true, "data": {"path": "Photos/Home/IMG_0019.jpg", "size": 178534, "type": "file"}}
[call] file-agent sha256sum path=Photos/Home/IMG_0019.jpg
[result] {"ok": true, "data": {"path": "Photos/Home/IMG_0019.jpg", "sha256": "85c63aff360dd0e01dc592bc961016820680bfee8ed0f024f6b6b8b561bc72f9"}}
[call] file-agent stat path=Photos/Home/IMG_0011.jpg
[result] {"ok": true, "data": {"path": "Photos/Home/IMG_0011.jpg", "size": 157599, "type": "file"}}
[call] file-agent sha256sum path=Photos/Home/IMG_0011.jpg
[result] {"ok": true, "data": {"path": "Photos/Home/IMG_0011.jpg", "sha256": "7e527303bcae3887068edcae766eaff7a120d73c9657dd3e76e97e9fcccd8982"}}
[call] file-agent stat path=Documents/Receipts/r01-northgate-2024-03-09.pdf
[result] {"ok": true, "data": {"path": "Documents/Receipts/r01-northgate-2024-03-09.pdf", "size": 2004, "type": "file"}}
[call] file-agent sha256sum path=Documents/Receipts/r01-northgate-2024-03-09.pdf
[result] {"ok": true, "data": {"path": "Documents/Receipts/r01-northgate-2024-03-09.pdf", "sha256": "eca887216ebf34518e5cfdc5042a02e4852f580419ca18c479bf3f301163c7f6"}}
[call] file-agent stat path=Photos/Home/IMG_0002.jpg
[result] {"ok": true, "data": {"path": "Photos/Home/IMG_0002.jpg", "size": 195737, "type": "file"}}
[call] file-agent sha256sum path=Photos/Home/IMG_0002.jpg
[result] {"ok": true, "data": {"path": "Photos/Home/IMG_0002.jpg", "sha256": "ec783b3a96b14dcb1c3381ab327d215a3bb11e3e569e62eba01132e41d2107cb"}}
[call] file-agent stat path=Documents/Receipts/r04-ashford-2022-12-17.pdf
[result] {"ok": true, "data": {"path": "Documents/Receipts/r04-ashford-2022-12-17.pdf", "size": 2002, "type": "file"}}
[call] file-agent sha256sum path=Documents/Receipts/r04-ashford-2022-12-17.pdf
[result] {"ok": true, "data": {"path": "Documents/Receipts/r04-ashford-2022-12-17.pdf", "sha256": "13d93a3ed7e8f5c1ada9dc2a6836567126dbd9a182d9f64f7b9e13981850b84a"}}
[call] file-agent stat path=Photos/Home/IMG_0012.jpg
[result] {"ok": true, "data": {"path": "Photos/Home/IMG_0012.jpg", "size": 161778, "type": "file"}}
[call] file-agent sha256sum path=Photos/Home/IMG_0012.jpg
[result] {"ok": true, "data": {"path": "Photos/Home/IMG_0012.jpg", "sha256": "fd8ca90a946ebbe6d436224d2000140f0f375fea707d96c25bbddd4cfe96c97e"}}
[call] file-agent stat path=Documents/Receipts/r09-photo-receipt.jpg
[result] {"ok": true, "data": {"path": "Documents/Receipts/r09-photo-receipt.jpg", "size": 54741, "type": "file"}}
[call] file-agent sha256sum path=Documents/Receipts/r09-photo-receipt.jpg
[result] {"ok": true, "data": {"path": "Documents/Receipts/r09-photo-receipt.jpg", "sha256": "c931ac1c3ddbf37012a03b2f9c8a195a396e133e4662bf4498d729e04efb96b4"}}
[call] file-agent sha256sum path=HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0019.jpg
[result] {"ok": true, "data": {"path": "HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0019.jpg", "sha256": "85c63aff360dd0e01dc592bc961016820680bfee8ed0f024f6b6b8b561bc72f9"}}
[call] file-agent sha256sum path=HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0011.jpg
[result] {"ok": true, "data": {"path": "HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0011.jpg", "sha256": "7e527303bcae3887068edcae766eaff7a120d73c9657dd3e76e97e9fcccd8982"}}
[call] file-agent sha256sum path=HomeInventory/Claims/Claim-2026-10-28/evidence/r01-northgate-2024-03-09.pdf
[result] {"ok": true, "data": {"path": "HomeInventory/Claims/Claim-2026-10-28/evidence/r01-northgate-2024-03-09.pdf", "sha256": "eca887216ebf34518e5cfdc5042a02e4852f580419ca18c479bf3f301163c7f6"}}
[call] file-agent sha256sum path=HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0002.jpg
[result] {"ok": true, "data": {"path": "HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0002.jpg", "sha256": "ec783b3a96b14dcb1c3381ab327d215a3bb11e3e569e62eba01132e41d2107cb"}}
[call] file-agent sha256sum path=HomeInventory/Claims/Claim-2026-10-28/evidence/r04-ashford-2022-12-17.pdf
[result] {"ok": true, "data": {"path": "HomeInventory/Claims/Claim-2026-10-28/evidence/r04-ashford-2022-12-17.pdf", "sha256": "13d93a3ed7e8f5c1ada9dc2a6836567126dbd9a182d9f64f7b9e13981850b84a"}}
[call] file-agent sha256sum path=HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0012.jpg
[result] {"ok": true, "data": {"path": "HomeInventory/Claims/Claim-2026-10-28/evidence/IMG_0012.jpg", "sha256": "fd8ca90a946ebbe6d436224d2000140f0f375fea707d96c25bbddd4cfe96c97e"}}
[call] file-agent sha256sum path=HomeInventory/Claims/Claim-2026-10-28/evidence/r09-photo-receipt.jpg
[result] {"ok": true, "data": {"path": "HomeInventory/Claims/Claim-2026-10-28/evidence/r09-photo-receipt.jpg", "sha256": "c931ac1c3ddbf37012a03b2f9c8a195a396e133e4662bf4498d729e04efb96b4"}}
[save prompt 10 of 11] save 02-evidence-index
[Sam taps Save] 10
[call] knowledge-agent save-text path=HomeInventory/Claims/Claim-2026-10-28 filename-hint=02-evidence-index content=<elided>
[result] {"ok": true, "data": {"verified": true, "outputFile": "HomeInventory/Claims/Claim-2026-10-28/02-evidence-index.md", "contentBytes": 3300}}
[save prompt 11 of 11] save 03-incident-record
[Sam taps Save] 11
[call] knowledge-agent save-text path=HomeInventory/Claims/Claim-2026-10-28 filename-hint=03-incident-record content=<elided>
[result] {"ok": true, "data": {"verified": true, "outputFile": "HomeInventory/Claims/Claim-2026-10-28/03-incident-record.md", "contentBytes": 900}}
[call] file-agent sha256sum path=HomeInventory/Claims/Claim-2026-10-28/02-evidence-index.md
[result] {"ok": true, "data": {"path": "HomeInventory/Claims/Claim-2026-10-28/02-evidence-index.md", "sha256": "a003e296d31386fba80b1fedb2da8f35b5a0a255bc910b7fa2839edb7e00c6a5"}}
[Still Home] Your NAS asked for one more save prompt than I said, to save the letter draft. That makes 12 in total. Save it, or decline and I'll carry on without it.
[save prompt 12 of 12] save the letter draft
[Sam taps Save] 12
[call] knowledge-agent save-text path=HomeInventory/Claims/Claim-2026-10-28 filename-hint=01-claim-letter-draft content=<elided>
[result] {"ok": true, "data": {"verified": true, "outputFile": "HomeInventory/Claims/Claim-2026-10-28/01-claim-letter-draft.md", "contentBytes": 5000}}
[Still Home] Quick pack saved in HomeInventory/Claims/Claim-2026-10-28. 7 of 7 files unchanged since Fri 23 Oct; all 7 copies match their originals (a file fingerprint (SHA-256) that shows the file hasn't changed). Keep a copy off the NAS (USB or cloud) so it survives a fire.
Before you send it, fill in the lines marked "you add": your name and address, policy number, crime reference, and a replacement cost for each item if your policy is new for old.
To send it: open HomeInventory/Claims/Claim-2026-10-28 in the UGREEN app or the NAS web page, select the files and use download or share to attach them to an email to your insurer. (Menu names pending NAS validation.)
I haven't sent anything to anyone. Start with 01-claim-letter.
When you're ready, I can also:
- run Room Recall on the study
- run a policy check for this claim
- list camera events for the window
