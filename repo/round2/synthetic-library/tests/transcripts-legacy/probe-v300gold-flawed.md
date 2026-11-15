<!-- Legacy fixture (round 14, A13): the v3.0.0 'perfect' transcript as committed before round 14, kept verbatim as a FLAWED fixture. It shows calls with no results, a single sha256sum with 7 paths, a qa call without its required query, no letter-draft call and a first proof with no time-windowed photo search. The round-14 scorer must catch it. -->
# Probe (perfect)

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

## Capabilities (checked 2026-10-23)

photo_search_values: plain
gps_fields: GPSLatitude, GPSLongitude
scene_search: photos
save_prompts: not yet seen
receipts_text_search: works
receipts_album: not offered

Pending NAS validation: the five checks are designed against the catalog and have not run on a NAS.
