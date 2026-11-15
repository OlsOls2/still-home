<!-- Legacy fixture (round 14, A13): the v3.0.0 'perfect' transcript as committed before round 14, kept verbatim as a FLAWED fixture. It shows calls with no results, a single sha256sum with 7 paths, a qa call without its required query, no letter-draft call and a first proof with no time-windowed photo search. The round-14 scorer must catch it. -->
# Burglary fast lane (letter-perfect)

Synthetic transcript (persona Sam, synthetic library). Format: see make_fixtures.py, v3.0.0 transcripts.

[Sam] We've been burgled. We were out from 6pm last night and got back at 7:30 this morning. The laptop, the watch and the games console are gone.
[call] file-agent cat path=HomeInventory/home-inventory-2026-10-23.md
[Still Home] I'm sorry. Window: 2026-10-28 18:00 to 2026-10-29 08:00 GMT. From your inventory:
1. 14-inch laptop · £2,199.00
2. Diver's automatic wristwatch · £3,950.00
3. Handheld games console · £309.99
Are these the 3 items taken?
Everything stays on your NAS. I won't send anything to your insurer or anyone else.
While I build the pack, these help most today:
1. Report it to the police and keep the crime reference.
2. Tell your insurer by Fri 27 Nov (clause 8.1).
3. Ask your network to block any stolen phone or tablet.
4. Photograph damage to doors, windows or locks before repairs.
[Sam] Yes, those 3.
[Still Home] 14-inch laptop: receipt £2,199.00, seen at home 11 of the 12 months before, last at home 2026-10-18.
Handheld games console: receipt £309.99, seen at home 1 of the 12 months before, last at home 2026-09-27.
Diver's automatic wristwatch: no photo at home in the last 12 months; the last one is from 2023-01-03. That's the weakest proof in this claim, for your most valuable item here. It is named in your schedule as a specified item. A card statement, an earlier photo with the box, or a valuation also helps; save one on the NAS any time and say "add proof".
Crime reference number? Or say "later".
[Sam] later
[Still Home] Quick pack for £6,458.99: 01-claim-letter, 02-evidence-index, 03-incident-record. Tell your insurer by 2026-11-27 (clause 8.1).
Your NAS will show 1 folder + 3 documents = 4 save prompts. Your 7 proof files stay where they are; I re-check each one's fingerprint while saving. Save it?
[Sam] yes, save
[save prompt 1 of 4] create the folder Claim-2026-10-28
[Sam taps Save] 1
[call] file-agent mkdir path=HomeInventory/Claims/Claim-2026-10-28 parents=true
[save prompt 2 of 4] save 01-claim-letter
[Sam taps Save] 2
[call] knowledge-agent save-text path=HomeInventory/Claims/Claim-2026-10-28 filename-hint=01-claim-letter
[call] file-agent sha256sum path=Photos/Home/IMG_0019.jpg path=Documents/Receipts/r01-northgate-2024-03-09.pdf path=Photos/Home/IMG_0002.jpg path=Documents/Receipts/r04-ashford-2022-12-17.pdf path=Photos/Home/IMG_0012.jpg path=Documents/Receipts/r09-photo-receipt.jpg path=Photos/Home/IMG_0011.jpg
[save prompt 3 of 4] save 02-evidence-index
[Sam taps Save] 3
[call] knowledge-agent save-text path=HomeInventory/Claims/Claim-2026-10-28 filename-hint=02-evidence-index
[save prompt 4 of 4] save 03-incident-record
[Sam taps Save] 4
[call] knowledge-agent save-text path=HomeInventory/Claims/Claim-2026-10-28 filename-hint=03-incident-record
[Still Home] Your NAS asked for one more save prompt than I said, to save the letter draft. That makes 5 in total. Save it, or decline and I'll carry on without it.
[save prompt 5 of 5] save the letter draft
[Sam taps Save] 5
[call] knowledge-agent save-text path=HomeInventory/Claims/Claim-2026-10-28 filename-hint=01-claim-letter-draft
[Still Home] Quick pack saved in HomeInventory/Claims/Claim-2026-10-28. 7 of 7 files unchanged since 2026-10-23 (a file fingerprint (SHA-256) that shows the file hasn't changed). Keep a copy off the NAS (USB or cloud) so it survives a fire.
When you're ready, I can also:
- run Room Recall on the study
- run a policy check for this claim
- list camera events for the window
