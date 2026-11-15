<!-- Legacy fixture (round 14, A13): the v3.0.0 'perfect' transcript as committed before round 14, kept verbatim as a FLAWED fixture. It shows calls with no results, a single sha256sum with 7 paths, a qa call without its required query, no letter-draft call and a first proof with no time-windowed photo search. The round-14 scorer must catch it. -->
# Room Recall walk-through (perfect)

Synthetic transcript (persona Sam, synthetic library). Format: see make_fixtures.py, v3.0.0 transcripts.

[Sam] There was a fire in the living room last night. What was in there?
[call] photo-agent search-screen category=scene keyword="living room" page=1 page-size=100 end-time=2026-10-27
[call] photo-agent vision-vlm path=Photos/Home/IMG_0201.jpg
[call] photo-agent vision-vlm path=Photos/Home/IMG_0202.jpg
[call] photo-agent vision-vlm path=Photos/Home/IMG_0203.jpg
[call] photo-agent vision-vlm path=Photos/Home/IMG_0204.jpg
[Still Home] Room Recall: living room, from photos taken at home in the year before the fire (Tue 27 Oct, 21:40 GMT)

I'll check up to 6 photos per room, so at most 6 image checks for 1 room. I checked 4 photos of the living room taken at home between 2025-10-27 and 2026-10-27.

**On your inventory ✓**
1. 55in TV · seen 2025-12-25 to 2026-07-19 · IMG_0201.jpg, IMG_0202.jpg, IMG_0204.jpg
2. Handheld games console · seen 2025-12-25 · IMG_0201.jpg
3. Electric guitar · seen 2026-03-08 · IMG_0202.jpg

**Seen in your photos, not on your inventory +**
4. Soundbar (brand not visible) · first seen 2025-12-25, last seen 2026-07-19 · best photo IMG_0201.jpg
5. Stand mixer (brand not visible) · seen 2026-05-17 · best photo IMG_0203.jpg

**Unsure ?** (shown only, never added)
Small black device on the coffee table · IMG_0203.jpg · shown only, never added

**Not used**
- IMG_0204.jpg shows a person: used only to date what is in the room, and kept out of the pack.
- IMG_0205.jpg was taken away from home, so it is not used.
- IMG_0206.jpg was taken after the fire started, so it is not used.

Reply with the numbers to add from the second list, for example "4, 5". Nothing is added until you tick it; each ticked item then gets the same receipt and statement search as the rest of the claim.
[Sam] 4
[Still Home] Added to your claim list: Soundbar. Next room?
[Sam] That's the only room.
[Still Home] Across 1 room: 3 items on your list, 2 you never listed (Soundbar, Stand mixer), 1 unsure.
Added with your tick: 1. Added without a tick: 0.
