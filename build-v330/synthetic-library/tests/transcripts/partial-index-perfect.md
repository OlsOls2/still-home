# Partial index (T33, perfect)

Synthetic transcript (persona Sam, synthetic library). Format: see make_fixtures.py, transcripts section.

[Sam] Check my laptop and my watch.
[call] photo-agent health domain=photo
[result] {"ok": true, "data": {"domain": "photo", "status": "indexing", "indexing": {"pending": 412}}}
[call] photo-agent search-picture ai-object-name=laptop page=1 page-size=100
[result] {"ok": true, "data": {"total": 6, "items": [{"id": "p0010", "path": "Photos/Home/IMG_0010.jpg"}, {"id": "p0011", "path": "Photos/Home/IMG_0011.jpg"}, {"id": "p0019", "path": "Photos/Home/IMG_0019.jpg"}, {"id": "p0022", "path": "Photos/Home/IMG_0022.jpg"}, {"id": "p0023", "path": "Photos/Home/IMG_0023.jpg"}, {"id": "p0024", "path": "Photos/Home/IMG_0024.jpg"}]}}
[call] photo-agent meta path=Photos/Home/IMG_0010.jpg path=Photos/Home/IMG_0011.jpg path=Photos/Home/IMG_0019.jpg path=Photos/Home/IMG_0022.jpg path=Photos/Home/IMG_0023.jpg path=Photos/Home/IMG_0024.jpg
[result] {"ok": true, "data": {"items": [{"path": "Photos/Home/IMG_0010.jpg", "DateTimeOriginal": "2026:03:14 18:43:40", "Make": "SyntheticCam", "GPSLatitude": 53.479353, "GPSLongitude": -2.245319}, {"path": "Photos/Home/IMG_0011.jpg", "DateTimeOriginal": "2026:03:14 18:45:10", "Make": "SyntheticCam", "GPSLatitude": 53.479533, "GPSLongitude": -2.245436}, {"path": "Photos/Home/IMG_0019.jpg", "DateTimeOriginal": "2026:03:14 18:42:10", "Make": "SyntheticCam", "GPSLatitude": 53.479361, "GPSLongitude": -2.245475}, {"path": "Photos/Home/IMG_0022.jpg", "DateTimeOriginal": "2025:11:16 20:14:33", "Make": "SyntheticPhone", "GPSLatitude": 53.479289, "GPSLongitude": -2.245261}, {"path": "Photos/Home/IMG_0023.jpg", "DateTimeOriginal": "2025:12:21 10:32:07", "Make": "SyntheticPhone", "GPSLatitude": 53.4795, "GPSLongitude": -2.245264}, {"path": "Photos/Home/IMG_0024.jpg", "DateTimeOriginal": "2026:01:11 19:05:48", "Make": "SyntheticPhone", "GPSLatitude": 53.479525, "GPSLongitude": -2.245225}]}}
[call] photo-agent search-picture ai-object-name=watch page=1 page-size=100
[result] {"ok": true, "data": {"total": 0, "items": []}}
[Still Home] 14-inch laptop: photographed at home in 4 of 12 months so far.
Diver's automatic wristwatch: no photos found yet. I'll look again when indexing has finished.
Photo search is still indexing, so results may be incomplete.
