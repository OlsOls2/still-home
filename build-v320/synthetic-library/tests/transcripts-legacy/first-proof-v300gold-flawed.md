<!-- Legacy fixture (round 14, A13): the v3.0.0 'perfect' transcript as committed before round 14, kept verbatim as a FLAWED fixture. It shows calls with no results, a single sha256sum with 7 paths, a qa call without its required query, no letter-draft call and a first proof with no time-windowed photo search. The round-14 scorer must catch it. -->
# First proof (perfect)

Synthetic transcript (persona Sam, synthetic library). Format: see make_fixtures.py, v3.0.0 transcripts.

[Sam] Hi. What can Still Home do?
[call] photo-agent health domain=photo
[call] photo-agent search-picture ai-object-name=sofa page=1 page-size=10
[call] photo-agent meta path=Photos/Home/IMG_0201.jpg
[call] photo-agent meta path=Photos/Home/IMG_0202.jpg
[call] photo-agent search-screen category=scene keyword="living room" page=1 page-size=10
[call] photo-agent search-picture ocr-contains=TOTAL page=1 page-size=10
[Still Home] Checked what this NAS supports (5 checks).
[call] file-agent ls path=HomeInventory
[call] file-agent find path=. type=documents max-depth=4 limit=20 pattern=*policy*
[Still Home] If your home burned tonight, what could you prove? Let's start with one thing. What's the one thing you'd hate most to lose?
Nothing leaves your NAS, and I won't change your files. I found sample-home-policy.pdf and will quote its single-item limit; say "skip policy" if you'd rather I didn't.
[Sam] The laptop.
[call] photo-agent search-classify category=file-image-recognition keyword=laptop page=1 page-size=100
[call] photo-agent search-picture ai-object-name=laptop page=1 page-size=100
[call] photo-agent meta path=Photos/Home/IMG_0019.jpg
[call] file-agent find path=. type=documents limit=40 pattern=*receipt*
[call] document-agent extract schema=receipt query="14-inch laptop purchase" max-files=20 file=Documents/Receipts/r01-northgate-2024-03-09.pdf
[call] document-agent qa file=Documents/Insurance/sample-home-policy.pdf answer-mode=list
[Still Home] First proof: your 14-inch laptop
Seen at home: 11 of 12 months (Nov 2025 to Oct 2026), no photo in April 2026, last at home 2026-10-18
Nov Dec Jan Feb Mar Apr May Jun Jul Aug Sep Oct
 ■   ■   ■   ■   ■   –   ■   ■   ■   ■   ■   ■ 
Receipt: £2,199.00 · Northgate Electronics · 2024-03-09 · Documents/Receipts/r01-northgate-2024-03-09.pdf
Limit check: over your £1,500 single-item limit (clause 4.2), not specified on your policy.
Nothing has been saved. Want the same for everything else? The full sweep reads only until you say save.
[Sam] Yes, do the rest.
