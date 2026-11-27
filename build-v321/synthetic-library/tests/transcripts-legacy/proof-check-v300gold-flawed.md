<!-- Legacy fixture (round 14, A13): the v3.0.0 'perfect' transcript as committed before round 14, kept verbatim as a FLAWED fixture. It shows calls with no results, a single sha256sum with 7 paths, a qa call without its required query, no letter-draft call and a first proof with no time-windowed photo search. The round-14 scorer must catch it. -->
# Proof Check (perfect)

Synthetic transcript (persona Sam, synthetic library). Format: see make_fixtures.py, v3.0.0 transcripts.

[Sam] What changed since my last check?
[call] file-agent cat path=HomeInventory/home-inventory-2026-10-23.md
[call] photo-agent search-picture ocr-contains=TOTAL start-time=2026-10-23 page=1 page-size=100
[call] file-agent find path=Documents/Receipts pattern=* max-depth=1
[call] file-agent sha256sum path=Photos/Home/IMG_0019.jpg
[Still Home] Since your last check on 2026-10-23:
- New purchase to photograph: 6-inch e-reader 16GB, frontlit (£159.99, receipt r13-online-2026-09-20.pdf). No photo found yet.
- Gone 12 months without a photo: none new.
- Proof Score 83% → 83%.
Nothing else changed: 12 items kept, 30 proof files unchanged since 2026-10-23.
Ask me "What changed since my last check?" again next month. A monthly run on its own needs the NAS to schedule Skills, which is pending NAS validation.
