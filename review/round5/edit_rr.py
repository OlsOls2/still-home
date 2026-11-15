p='room-recall.md'; t=open(p).read()
def rep(old,new):
    global t
    assert t.count(old)==1,old[:70]; t=t.replace(old,new)
rep('"Lost the whole room? Your photos remember what was in it."',
    '"Your photos remember what was in the room."')
rep("- Offered once on every incident path after the item picker, with the cap stated up front (Room Recall offer in [conversation.md](conversation.md)).",
    "- Offered once on every incident path after the item picker, with the cap stated up front. The offer is worded by loss type: fire or flood asks about a lost room; burglary offers to compare before and after photos (Room Recall offers in [conversation.md](conversation.md)).\n- The same offer asks once: \"Photos with people in them: use them only to date things, or skip them? use / skip\".")
rep("""1. `search-screen` with `category scene` and the room word as `keyword` (the catalog's own example is a scene keyword). The scene vocabulary is not documented.
2. If that returns nothing: `search-classify` with `category file-image-recognition` and the room word.
3. If both return nothing: error E9; the user may name a folder, searched with `search-picture` `dir` plus `start-time` and `end-time`. Nothing else widens the search.
4. `meta` on every result: EXIF capture date and GPS position if present.""",
"""Every search reads page 1 with page-size 100 only.

1. `search-screen` with `category scene` and the room word as `keyword` (the catalog's own example is a scene keyword). The scene vocabulary is not documented.
2. If that returns nothing: `search-classify` with `category file-image-recognition` and the room word.
3. **Object fallback**, if both return nothing or return only categories rather than photos: `search-picture` with `ai-object-name` set to each everyday object for the room (table below), with `start-time` and `end-time`. A photo is kept only when it was returned for **at least 2** of the room's objects, so a close-up of one television does not count as the living room.
4. If that is empty too: error E9; the user may name a folder, searched with `search-picture` `dir` plus `start-time` and `end-time`. Nothing else widens the search.
5. `meta` on at most 100 results: EXIF capture date and GPS position if present.

| Room (and common variants) | Everyday objects searched |
| --- | --- |
| living room, lounge, sitting room | sofa, television |
| kitchen | oven, fridge |
| bedroom | bed, wardrobe |
| study, home office | desk, monitor |
| any other room | ask the user for two objects that are always in it, or a folder |

The objects only find photos of the room; they are never listed as claim items unless the vision read lists them and the user asked for "everything".""")
rep("- Pick at most **6 groups per room**, newest first, spreading across different months.",
    "- Pick at most **6 groups per room**, newest first, spreading across different months. The object fallback never raises this cap.")
rep("- Photos marked as showing a person are used only to date objects and are kept out of the pack. The catalog has no crop or blur action, so they cannot be cleaned up.",
    "- \"use\" (default): photos marked as showing a person are used only to date objects and are kept out of the pack. The catalog has no crop or blur action, so they cannot be cleaned up.\n- \"skip\": a photo is dropped as soon as the image check reports a person; its objects and dates are not used, and the next photo is taken instead, still within the 6-photo cap. The image check still sees that photo once, because without face recognition, which this Skill does not use, the NAS cannot tell beforehand which photos show people. This is said in the offer.")
rep("- Scene search may not know a room word; the three-level fallback and E9 cover this.",
    "- Scene search may not know a room word, and scene or classify search may return categories instead of photos; the object fallback, the folder and E9 cover this.")
rep("- This is pending NAS validation: scene search results for room words, vision recall of background objects, and timing.",
    "- This is pending NAS validation: scene search results for room words, the value format of `ai-object-name` (capability map, test-day check #1), vision recall of background objects, and timing.")
open(p,'w').write(t)
