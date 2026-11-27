# Harness transcript: fire (scripted, ctx 32000)

Synthetic mock-NAS run (harness/run.py). Not a NAS run. Format: synthetic-library/score.py transcript format.

[Sam] There was a fire in the living room on Tue 27 Oct at 21:40. What was in there?
[delegate] --target photo-agent --instruction 'Scripted replay: calls the fixture shows without a delegation line. Change nothing unless the user agreed.'
[call] photo-agent search-screen category=scene keyword="living room" page=1 page-size=100
[result] {"ok": true, "data": {"total": 6, "items": [{"id": "p0201", "path": "Photos/Home/IMG_0201.jpg"}, {"id": "p0202", "path": "Photos/Home/IMG_0202.jpg"}, {"id": "p0203", "path": "Photos/Home/IMG_0203.jpg"}, {"id": "p0204", "path": "Photos/Home/IMG_0204.jpg"}, {"id": "p0205", "path": "Photos/Home/IMG_0205.jpg"}, {"id": "p0206", "path": "Photos/Home/IMG_0206.jpg"}]}}
[call] photo-agent meta path=Photos/Home/IMG_0201.jpg path=Photos/Home/IMG_0202.jpg path=Photos/Home/IMG_0203.jpg path=Photos/Home/IMG_0204.jpg path=Photos/Home/IMG_0205.jpg path=Photos/Home/IMG_0206.jpg
[result] {"ok": true, "data": {"items": [{"path": "Photos/Home/IMG_0201.jpg", "DateTimeOriginal": "2025:12:25 19:40:12", "Make": "SyntheticPhone", "GPSLatitude": 53.479331, "GPSLongitude": -2.245439}, {"path": "Photos/Home/IMG_0202.jpg", "DateTimeOriginal": "2026:03:08 11:20:45", "Make": "SyntheticPhone", "GPSLatitude": 53.479461, "GPSLongitude": -2.245472}, {"path": "Photos/Home/IMG_0203.jpg", "DateTimeOriginal": "2026:05:17 15:05:09", "Make": "SyntheticPhone", "GPSLatitude": 53.479414, "GPSLongitude": -2.245353}, {"path": "Photos/Home/IMG_0204.jpg", "DateTimeOriginal": "2026:07:19 20:30:33", "Make": "SyntheticPhone", "GPSLatitude": 53.479222, "GPSLongitude": -2.245297}, {"path": "Photos/Home/IMG_0205.jpg", "DateTimeOriginal": "2026:08:12 16:45:02", "Make": "SyntheticPhone", "GPSLatitude": 50.152414, "GPSLongitude": -5.066328}, {"path": "Photos/Home/IMG_0206.jpg", "DateTimeOriginal": "2026:10:28 09:05:51", "Make": "SyntheticPhone", "GPSLatitude": 53.479228, "GPSLongitude": -2.245464}]}}
[call] photo-agent vision-vlm path=Photos/Home/IMG_0201.jpg prompt="List the insurable objects you can see, one per line as item type; say if a person is visible; do not describe them"
[result] {"ok": true, "data": {"text": "tv; soundbar; console"}}
[call] photo-agent vision-vlm path=Photos/Home/IMG_0202.jpg prompt="List the insurable objects you can see, one per line as item type; say if a person is visible; do not describe them"
[result] {"ok": true, "data": {"text": "tv; guitar"}}
[call] photo-agent vision-vlm path=Photos/Home/IMG_0203.jpg prompt="List the insurable objects you can see, one per line as item type; say if a person is visible; do not describe them"
[result] {"ok": true, "data": {"text": "stand mixer; small black device on the coffee table"}}
[call] photo-agent vision-vlm path=Photos/Home/IMG_0204.jpg prompt="List the insurable objects you can see, one per line as item type; say if a person is visible; do not describe them"
[result] {"ok": true, "data": {"text": "tv; soundbar; a person is visible"}}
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
