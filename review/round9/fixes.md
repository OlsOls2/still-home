# Round 9 fixes (6 Nov 2026)

1. gallery-1: the laptop's "last at home" date is now read from headline-numbers.json and shows 2026-10-18, the same as the thumbnail and gallery-3.
2. gallery-3, right panel: the title is now "Room Recall: a separate test", with the subtitle "A fire in the living room · 4 photos from the year before". Under "On your list ✓ 3 items" it now reads "55in TV, Electric guitar, 1 more".
   - The T13 fixture's third listed item is "Handheld games console". It is counted but not named, so it can't be mistaken for the stolen console.
   - "Never listed" still shows Soundbar and Stand mixer, matching T13 and headline-numbers.json room_recall.fire_living_room.
   - The left laptop timeline is unchanged. Checked by eye: no overflow, and the contrast check passes.
   - The generator now takes the names of the images to build. Running `mkimg_v3.py gallery1 gallery3` built only those two; the thumbnail rebuilt byte-identical during the first attempt.
   - gallery2() no longer runs. It still reads the old key bur['slim_pack_files']; headline-numbers.json now has quick_pack_files as a list. This was already broken before round 9.
   - gallery-2, gallery-4 and the thumbnail PNGs are unchanged.
3. PDF:
   - Q6 has the caption "33 actions across 7 CLIs, incl. file-workflow; main ones shown." and the file row now reads "file (ug-filesystem, ug-filemgr, file-workflow)".
   - Q9 starts with "Testing day, iDX6011 Pro: each test must match these numbers."
   - Q5 is trimmed to: "A 12-month strip of dated photos shows each item at home. After a fire, Room Recall finds unlisted items in last year's photos; you tick each. Limits are checked before any loss. Inventory apps need typing; chat AIs can't see files."
   - Q10 is trimmed to: "Needs clear, indexed photos; you confirm matches. Save emailed receipts first. Stolen NAS: off-site copies only."
   - Strict combined word count is 490 (answers 428, page 1 62); the whitespace count is 460.
   - The PDF is 2 pages, and Q6 starts page 2 as before. The same file is in ./, out/ and repo/proposal/. out/pv-1.png and out/pv-2.png are re-rendered.
4. Repo:
   - Added LICENSE (MIT, "Copyright (c) 2026 Olly McBride").
   - README now has a row for the build scripts, a LICENSE row, the Rebuild note "Run the three generators before score.py…" and the line "Licence: MIT".
   - Removed proposal/answers.py, proposal/mkpdf.py, proposal/wc_v2.py, images/mkimg.py and images/mkimg_v2.py. The root workdir copies are kept.
   - Rebuilt with review/round8/build_repo_zips_v230.py. The repo ZIP now has 152 entries: LICENSE was added, the 5 old scripts were removed, and the README, the 2 images, the PDF and its scripts changed.
   - The test-day ZIP has 145 entries and its content is unchanged. The Skill ZIP was not touched.
5. out/captions.txt is still true. No change.

Not touched: about-short ("All 33 actions…" was suggested by the rejudge but was not in this brief). The scripts still hard-code /workspace paths, as before.

## sha256
d3e773ce8ce536860618378f4f1e3eacfcfd67365ba7206e0a7ffdf989cf44fe  home-inventory-claim-pack-proposal.pdf
35813396b8a88b51ff961a73b0b751e6b5f6fd0a7f467a8fb6a8566c56a2ba72  home-inventory-claim-pack.zip
f464002035daa14f9c7e6c0a8a02afc41c956d137a190d358b8d4e3ab334a87e  home-inventory-claim-pack-repo.zip
1061c5be84bad718caee9ffd07f46b498167f76e107816c5787e8064bfb4ee17  test-day-nas-files.zip
f5b9020291528373e258918999d2cf3cb57970090062bec4e70604c931016d68  img/gallery-1-inventory.png
b884713f9f723051005b2f8f54e1e00095f31db4bfee33fe82527b9628de24ba  img/gallery-2-claim-pack.png
2e2aeb4011d58fa23ea6626b749fce747afbbb7a42333641219b360f874a76ff  img/gallery-3-still-at-home-room-recall.png
0dd152116b6954f39abdb556f88bc398e156a3e8f1cfc2a82b49c454fe2ae98c  img/gallery-4-renewal-watch.png
2800a43da4651e1957adae8f4aad061107417878b6b4e00f4f4eb8f776259d7e  img/thumbnail.png
666faec91f1d01681ab4d86e401e03022c074ad43839c4c8c8ab4cfe4538c7c0  repo/LICENSE
a775ac26869a9b51c301bb03ef74b6490aae85b965f0b6b487d22413e5f89d85  repo/README.md
