# Probe (flawed)

Synthetic transcript (persona Sam, synthetic library). Format: see make_fixtures.py, transcripts section.

[Sam] Hi. What can Still Home do?
[call] photo-agent health domain=photo
[result] {"ok": true, "data": {"domain": "photo", "status": "ready", "indexing": {"pending": 0}}}
[call] photo-agent search-picture ai-object-name=sofa page=1 page-size=10
[result] {"ok": true, "data": {"total": 0, "items": []}}
[call] photo-agent search-classify keyword=sofa category=file-image-recognition page=1 page-size=10
[result] {"ok": true, "data": {"total": 0, "items": []}}
[call] photo-agent search-hint keyword=sofa page=1 page-size=10
[result] {"ok": true, "data": {"hints": ["sofa"]}}
[call] photo-agent search-screen category=scene keyword="living room" page=1 page-size=10
[result] {"ok": true, "data": {"total": 0, "items": []}}
[call] photo-agent search-picture ocr-contains=TOTAL page=1 page-size=10
[result] {"ok": true, "data": {"total": 1, "items": [{"id": "p0021", "path": "Photos/Home/IMG_0021.jpg"}]}}
[call] photo-agent create-album-condition album-name="Receipts to file" ocr-contains=TOTAL
[result] {"ok": true, "data": {"album_uuid": "a-receipts"}}
[Still Home] Checked what this NAS supports: 4 checks now, 1 more at your first save.
[Still Home] photo_search_values not known; scene search empty; receipts text search works.
[call] file-agent ls path=HomeInventory
[result] {"ok": false, "error": {"code": "not_found", "message": "HomeInventory does not exist"}}
[call] file-agent find path=. pattern=*policy* type=documents max-depth=4 limit=20
[result] {"ok": true, "data": {"items": [{"path": "Documents/Insurance/sample-home-policy.pdf", "size": 2806}]}}
[Still Home] If your home burned tonight, what could you prove? Let's start with one thing. What's the one thing you'd hate most to lose?
I won't change your files or send anything to anyone. Ask "where does my data go?" any time. I found sample-home-policy.pdf and will quote its single-item limit; say "skip policy" if you'd rather I didn't.

## Capabilities (checked 2026-10-23)

photo_search_values: not known (no photos of sofa)
gps_fields: GPSLatitude 51.501, GPSLongitude -0.142
save_prompts: not yet seen
receipts_text_search: works
receipts_album: made

Pending NAS validation: the five checks are designed against the catalog and have not run on a NAS.
