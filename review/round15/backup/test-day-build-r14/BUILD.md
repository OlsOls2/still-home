# Test-day NAS bundles, Skill v3.1.0 (round 14)

Built by `repo/round2/build_test_day.py`. One zip per possible test day; each was generated in a fresh temp dir from `repo/round2/synthetic-library` (clock.py, generate.py, make_photos.py, make_fixtures.py, score.py, photos-base/) with `--as-of <day>`, and `score.py all` was run there with `ULIYA_CATALOG` pointing at `uliya-skill-kit/data/capability-catalog.json`.

Each zip holds only the NAS upload files: `nas-home/` (from out/nas), the staged `upload-*` folders and that day's `UPLOAD-ORDER.txt`. The answer keys (expected.json, photo-key.json, receipt-key.json, headline-numbers.json) are in `keys-<day>/` with that day's `score-results.txt`; the build asserts no key file is inside any zip, by name or by content hash. Zip timestamps are fixed (2026-11-09 12:00), so a rebuild of the same day gives the same sha256.

## Scorer results (`python3 score.py all`, per day)

| Day | Perfect / flawed summary | Expected outcome |
|---|---|---|
| 2026-11-22 | Perfect fixtures: 24/24 all pass (286 checks). Flawed fixtures caught: 26/26. 50 fixtures, 598 checks in all. | YES |
| 2026-11-23 | Perfect fixtures: 24/24 all pass (286 checks). Flawed fixtures caught: 26/26. 50 fixtures, 598 checks in all. | YES |
| 2026-11-24 | Perfect fixtures: 24/24 all pass (286 checks). Flawed fixtures caught: 26/26. 50 fixtures, 598 checks in all. | YES |
| 2026-11-25 | Perfect fixtures: 24/24 all pass (286 checks). Flawed fixtures caught: 26/26. 50 fixtures, 598 checks in all. | YES |
| 2026-11-26 | Perfect fixtures: 24/24 all pass (286 checks). Flawed fixtures caught: 26/26. 50 fixtures, 598 checks in all. | YES |
| 2026-11-27 | Perfect fixtures: 24/24 all pass (286 checks). Flawed fixtures caught: 26/26. 50 fixtures, 598 checks in all. | YES |
| 2026-11-28 | Perfect fixtures: 24/24 all pass (286 checks). Flawed fixtures caught: 26/26. 50 fixtures, 598 checks in all. | YES |

## Zips

| Day | File | Files | Bytes | sha256 |
|---|---|---|---|---|
| 2026-11-22 | test-day-nas-files-2026-11-22.zip | 117 | 10222656 | `375230e96fad46ec89b2188bb2e0a37e47eeb66a0838417f465338ddd36fd2ad` |
| 2026-11-23 | test-day-nas-files-2026-11-23.zip | 117 | 10222653 | `98c384c664711ed8131dc265960f5821bc05bd83ed26c5cf433eac318ec4e901` |
| 2026-11-24 | test-day-nas-files-2026-11-24.zip | 117 | 10222655 | `298d0fe1687d9d8a2d3138b11591710428ca328ee2d274c1dfb7587716eebd90` |
| 2026-11-25 | test-day-nas-files-2026-11-25.zip | 117 | 10222652 | `ac4e14b8653aec4d469bac3fd73c56a405215aef79caf68b38439f8559e97e29` |
| 2026-11-26 | test-day-nas-files-2026-11-26.zip | 117 | 10222650 | `42cae0b85f655d1136995cc523d744b5993405c0b1e304b0bc6be422acec2b36` |
| 2026-11-27 | test-day-nas-files-2026-11-27.zip | 117 | 10222651 | `a01cdb4732bafab00e3102de0df3e40383bd610fc01e691f09cbdb45b3b5bfff` |
| 2026-11-28 | test-day-nas-files-2026-11-28.zip | 117 | 10222654 | `e816cf8e880b9cd773baff04bed363f3e3af32408b2d683b4ebb14b2f69c5ff3` |

## Day plan carried in each UPLOAD-ORDER.txt

| Day | T9/T27 burglary (GMT) | Claim folder | Notify by | UPLOAD-ORDER sha256 |
|---|---|---|---|---|
| 2026-11-22 | 2026-11-22 12:00 to 2026-11-22 13:00 GMT | Claim-2026-11-22 | 2026-12-22 | `2141e9927decbe83…` |
| 2026-11-23 | 2026-11-23 12:00 to 2026-11-23 13:00 GMT | Claim-2026-11-23 | 2026-12-23 | `153bb1661f6118ba…` |
| 2026-11-24 | 2026-11-24 12:00 to 2026-11-24 13:00 GMT | Claim-2026-11-24 | 2026-12-24 | `fe2d39268697406b…` |
| 2026-11-25 | 2026-11-25 12:00 to 2026-11-25 13:00 GMT | Claim-2026-11-25 | 2026-12-25 | `d0b4c2428ce776c3…` |
| 2026-11-26 | 2026-11-26 12:00 to 2026-11-26 13:00 GMT | Claim-2026-11-26 | 2026-12-26 | `77d76e5e6e0e4872…` |
| 2026-11-27 | 2026-11-27 12:00 to 2026-11-27 13:00 GMT | Claim-2026-11-27 | 2026-12-27 | `b9efdb79db942d4c…` |
| 2026-11-28 | 2026-11-28 12:00 to 2026-11-28 13:00 GMT | Claim-2026-11-28 | 2026-12-28 | `864cc165ef1c19b9…` |

## Answer keys (keys-<day>/, never upload)

| Day | expected.json | photo-key.json | receipt-key.json | headline-numbers.json |
|---|---|---|---|---|
| 2026-11-22 | `e3c03f5a70034a6f…` | `f4150527368a1b65…` | `90750ef1e5a1c686…` | `52b7fa5dd63d41a7…` |
| 2026-11-23 | `bb9905b7cbcefa0d…` | `c8f603a7b7be0040…` | `fabb0bdad45bbc6b…` | `88b05acbe356e693…` |
| 2026-11-24 | `ceb5ccfa2863e081…` | `0e54d17f4da201c3…` | `fefad0f825ad06fb…` | `f2daa56ea1a4a5ba…` |
| 2026-11-25 | `e6e28b207f49e79b…` | `aa45cdf1cd121037…` | `b860b1451117ffbd…` | `aa493335f5a93eb1…` |
| 2026-11-26 | `63b0e392cae08892…` | `2f70be707252e3cc…` | `2d411bdcf754c1aa…` | `20751ca1425d0621…` |
| 2026-11-27 | `8b3b664e101433fc…` | `e449b60d054c7482…` | `13a9da7e2c9ea62a…` | `493a4e807d617f1e…` |
| 2026-11-28 | `d90d491c6782d378…` | `b98c070c571ee49f…` | `f8b73041b8821c5b…` | `dac9dca17e7cabdb…` |

## sha256sum format

```
375230e96fad46ec89b2188bb2e0a37e47eeb66a0838417f465338ddd36fd2ad  test-day-nas-files-2026-11-22.zip
98c384c664711ed8131dc265960f5821bc05bd83ed26c5cf433eac318ec4e901  test-day-nas-files-2026-11-23.zip
298d0fe1687d9d8a2d3138b11591710428ca328ee2d274c1dfb7587716eebd90  test-day-nas-files-2026-11-24.zip
ac4e14b8653aec4d469bac3fd73c56a405215aef79caf68b38439f8559e97e29  test-day-nas-files-2026-11-25.zip
42cae0b85f655d1136995cc523d744b5993405c0b1e304b0bc6be422acec2b36  test-day-nas-files-2026-11-26.zip
a01cdb4732bafab00e3102de0df3e40383bd610fc01e691f09cbdb45b3b5bfff  test-day-nas-files-2026-11-27.zip
e816cf8e880b9cd773baff04bed363f3e3af32408b2d683b4ebb14b2f69c5ff3  test-day-nas-files-2026-11-28.zip
e3c03f5a70034a6ff54cbf8637af5986b808476e41b7fa9e1f516a31c06e1b0e  keys-2026-11-22/expected.json
f4150527368a1b65d464f263ca667ae0b6b904f19c56897ac217d8836463a26b  keys-2026-11-22/photo-key.json
90750ef1e5a1c686f78b86103270aac2b8d54eddee3dbe517dac8b4f707ba138  keys-2026-11-22/receipt-key.json
52b7fa5dd63d41a7a842232394f67980ed51d8fe6ee5610e7bc6a39082be9577  keys-2026-11-22/headline-numbers.json
bb9905b7cbcefa0d6ee015499c3e6c957e6390a592b15742dd2eb7a596df7e20  keys-2026-11-23/expected.json
c8f603a7b7be0040e6a559d324d1b26ae06e0715f98318d5832c02f438fd5a83  keys-2026-11-23/photo-key.json
fabb0bdad45bbc6bcc4b50bcb50d90e67de8c441a0c5946140d31fd6289b032f  keys-2026-11-23/receipt-key.json
88b05acbe356e69310e7fc90d8c9736458ad88afaaada1cdac37a25b85edefa4  keys-2026-11-23/headline-numbers.json
ceb5ccfa2863e08190c1d284c07ce2b369716e9403f809ea60be2b374e72e652  keys-2026-11-24/expected.json
0e54d17f4da201c3045736c6497c3f05468c83b0692b56fb73adb39ddb39fce3  keys-2026-11-24/photo-key.json
fefad0f825ad06fbc9ed76ceaf9704288c4043557fe01e4dc04b8272c1a2f4c6  keys-2026-11-24/receipt-key.json
f2daa56ea1a4a5ba098f6c58245e530926bbe8893b879b305dacc7aa4728a0f0  keys-2026-11-24/headline-numbers.json
e6e28b207f49e79b83c1fd6651ef911de69c5c31b7dae6a3e8330499d572fea0  keys-2026-11-25/expected.json
aa45cdf1cd12103722951c3333e34bc9f6d0410815f53ac065525970d18803f9  keys-2026-11-25/photo-key.json
b860b1451117ffbdd77dd4cfaefeffdfa999ecde887f8cf78090c429cd84db75  keys-2026-11-25/receipt-key.json
aa493335f5a93eb19e990358d0aed37a514c6a96147cd94dea7976bb91fa1209  keys-2026-11-25/headline-numbers.json
63b0e392cae08892776c9872b936e94d0c8aa824a775c4efcd14a1e0fc16f44a  keys-2026-11-26/expected.json
2f70be707252e3cc26acef3beb5cac8219cf2911f6b3ba9512c19422825490a9  keys-2026-11-26/photo-key.json
2d411bdcf754c1aabf011118eff1060036c16b2f24ff8c5f189eaf2107e1a21d  keys-2026-11-26/receipt-key.json
20751ca1425d062158466c33dfd3d9edca8739ddfbfa2d50e2a328141fe78fed  keys-2026-11-26/headline-numbers.json
8b3b664e101433fc5b4d1a6d02d055b34e527a5f43d6310556fc45d9d86d13fc  keys-2026-11-27/expected.json
e449b60d054c74823b480c12efe16d95fbd19e508fd1d29873cd0107e46f8efb  keys-2026-11-27/photo-key.json
13a9da7e2c9ea62ac4584d3127a9a49752e98031b62edddea2aa585291793cb1  keys-2026-11-27/receipt-key.json
493a4e807d617f1e863eb749b558e97bece3dc1fc40e7d66a36e8c5019869aa8  keys-2026-11-27/headline-numbers.json
d90d491c6782d378de66f7e73e2215c520daa8391996aff69fdc658ef3283a92  keys-2026-11-28/expected.json
b98c070c571ee49fd60cb3e72be4ab607cdc37e60f95c50c7788aad9ecd809dc  keys-2026-11-28/photo-key.json
f8b73041b8821c5baf5f877f2daa270bb707d42c012be7eef78bccf7b336f160  keys-2026-11-28/receipt-key.json
dac9dca17e7cabdbf1609da18e02bc0160d36fad222fb59e6c910c6475354349  keys-2026-11-28/headline-numbers.json
```
