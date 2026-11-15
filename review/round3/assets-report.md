# v2 submission assets report: Home Inventory Claim Pack (Skill v2.0.0)

30 Oct 2026. Built from v2-spec.md, build-report.md, uiux.md, judges.md, users.md and competitors.md, the v2 Skill and `headline-numbers.json`. Devpost was not touched.

## 1. Files written

| Deliverable | Path(s) |
|---|---|
| Proposal PDF v2 (2 pages, A4) | `/workspace/work/ugreen/home-inventory-claim-pack-proposal.pdf` and `/workspace/work/ugreen/repo/proposal/home-inventory-claim-pack-proposal.pdf` (byte-identical, md5 8ce328a0…2e8e) |
| Answers as plain text | `/workspace/work/ugreen/repo/proposal/answers-v2.txt` |
| PDF source (new) | `repo/proposal/answers_v2.py` (all content, one source), `repo/proposal/mkpdf_v2.py` (builds the PDF and answers-v2.txt, and stops if the count is over 495), `repo/proposal/wc_v2.py` (count table) |
| Thumbnail + gallery (1500×1000, same size as before) | `/workspace/work/ugreen/img/thumbnail.png`, `gallery-1-inventory.png`, `gallery-2-claim-pack.png`, `gallery-3-agents.png` (overwritten, same names) |
| Image source (new) | `/workspace/work/ugreen/mkimg_v2.py` (reads headline-numbers.json; flags text overflow) |
| Devpost About v2 | `/workspace/work/ugreen/out/about.md` = `/workspace/work/ugreen/repo/proposal/devpost-about.md` |
| Tagline (173 characters) | `/workspace/work/ugreen/out/tagline.txt` |
| Built-with suggestions | `/workspace/work/ugreen/out/built-with.txt` |
| Demo video script v2 | `/workspace/work/ugreen/repo/round2/demo-video-script.md` |
| Renders I checked | `/workspace/work/ugreen/review/round3/renders/` (pdf-1.png, pdf-2.png, hi-*.png, thumb-card-333.png, g1-half.png) |

The v1 generators (`repo/proposal/answers.py`, `mkpdf.py`, `/workspace/work/ugreen/mkimg.py`) were left as they were.

## 2. Word count (ten substantive responses)

Primary count: whitespace tokens that contain a letter or digit, which matches a word processor. The strict column also splits on hyphens, slashes and dashes, so `search-picture` counts as 2.

| # | Question | Words | Strict |
|---|---|---|---|
| 1 | One sentence: what does the Skill do? | 25 | 26 |
| 2 | Target user and problem | 39 | 40 |
| 3 | Proposed solution | 48 | 49 |
| 4 | Core user flow (exchange, speaker labels counted) | 58 | 58 |
| 5 | Substantive difference | 40 | 41 |
| 6 | Capabilities at each step (table, header row counted) | 50 | 77 |
| 7 | Technical approach | 46 | 48 |
| 8 | Development status | 41 | 44 |
| 9 | Validation plan | 48 | 48 |
| 10 | Known limitations | 39 | 39 |
| | **Ten answers** | **434** | 470 |
| | Header promise line | 10 | 10 |
| | At-a-glance tiles (label counted) | 18 | 20 |
| | Figure 1 labels | 33 | 35 |
| | **Total, conservative** | **495** | 535 |

- Total is 495, within the ≤495 target and the 500 limit.
- Adding the ten question headings gives 576. The rules limit the "responses", and the headings restate the rules' questions, so I don't count them.
- Excluded, as the rules allow: entrant, licences, data flows, AI disclosure and declaration. The PDF footer box states both counts.

## 3. What the PDF now does (uiux redesign)

- **Header band** (deep green): title; promise line "Burgled or flooded? Your proof is already on your NAS."; one-line meta (track, Skill v2.0.0, 30 October 2026).
- **At-a-glance tiles** labelled "Synthetic data":
  - 83% Proof Score
  - £4,598 over the limit, unspecified
  - 30 files fingerprinted before loss
  - 0/0/0 checker errors, warnings, info
- **Figure 1** (vector): NAS sources lead to Inventory mode, then the "✓ You check" checkpoint, then Home Inventory + proof baseline. A dashed "after a loss" link leads to Incident mode, then the "✓ You approve" checkpoint, then Claim Pack (letter, E01… evidence index).
- **Q4** is shown as chat bubbles: user on the right in grey, the Skill on the left in pale green.
- **Q6** is a step → CLI → agent → actions table. It names ug-photo/photo-agent, ug-document, ug-filesystem/file-agent, ug-filemgr, ug-knowledge and ug-surveillance/security-monitor-agent, with the real action names (search-picture, vision-vlm, vision-ocr, ocr-contains, extract, reconcile, qa, sha256sum, tag-add-file, save-text, create-album, cameras, event-timeline, event-evidence, writing, mkdir, cpmv copy). Every action is in `capability-map.md`. The "200-event" claim is gone.
- **Q8** uses a symbol and a word for each status:
  - ✓ Implemented: checker static-pass 0/0/0; 31 catalog actions verified; synthetic auto-scorer with inventory 21/21 and four claim cases, every seeded fault caught (score-results.txt).
  - ○ Pending NAS validation: OCR quality, approval counts, snapshot export.
- **Q9** has two core tests and one edge case, matching `repo/round2/test-plan.md`: Core 1 inventory (T1–T6), Core 2 burglary (T9), Edge no saved inventory (T10).
- **Typography and layout:** upright bold green headings; Helvetica body at 10.8/15 pt, with DejaVu only for ✓ ○ → ≥. Both pages are filled: page 1 runs from the header to Q5, page 2 from Q6 to Q10 plus the excluded box.
- **Excluded box:**
  - Licences: the Skill package contains no third-party material. ReportLab (BSD), Pillow (HPND) and DejaVu fonts were used only for the PDF and images.
  - Data flows: the cloud-model caveat is stated honestly.
  - AI disclosure: Hark used for research, drafting and review assistance, simulated reviews, the test generator and scorer, and synthetic image generation including the mock-ups.
  - Declaration dated 30 October 2026, without "(revised)".
- **Voice:** first person, short sentences. The opener is a concrete moment: "The morning after a break-in, the insurer asks…". A grep of the PDF, About, tagline and answers finds no "seamless", "leverage", "empower", "revolutionize", em dashes, "tamper" or "200-event".

## 4. Images

All four images carry a full-width dark badge: "Illustrative mock-up · synthetic data · not a NAS screenshot" (26 px on the gallery images, 36 px on the thumbnail). They are brand-neutral: the merchant and product names come from the synthetic library.

- **Thumbnail:**
  - Hook: "Burgled / or flooded?" (128 px) and "Your proof is already on your NAS." (66 px).
  - Title: Home Inventory Claim Pack.
  - A "Claim pack" card: ✓ Owned, ✓ Paid, ! Limits, ✓ Unchanged.
  - Checked at Devpost card size (333×222): the headline, sub-line, title and card words read clearly. The badge is about 8 px at that size: present, but small.
- **Gallery 1 (inventory):**
  - Table with item and last photo, ownership, value proof and status (✓ Matched / ? Check / ✕ No value proof), plus "! Over limit", "Specified" and "Found by text" notes.
  - The wristwatch's 2023-01-03 last photo is flagged.
  - Proof Score card: 83%, 10 of 12, 92% after confirming.
  - Verbatim burglary drill, the three cheapest fixes, and a quote-only policy box (£8,548.00 over the 4.2 limit; £4,598.00 not specified; £5,626.99 vs £5,000 at 4.4; 25% of £50,000).
  - No full serials are shown.
- **Gallery 2 (claim pack):**
  - 01-claim-letter summary box: 3 items, £6,458.99, 7 files, "7 unchanged since 2026-10-12", 2 camera events with footage on request.
  - Wristwatch item block: purchase price, "[you add]" replacement cost, last photographed, exhibits, specified.
  - 02-evidence-index E01–E07, each "✓ match" and "unchanged since 2026-10-12".
  - A truncated real E03 fingerprint (eca88721…163c7f6).
  - Also shown: 03-incident-timeline, 04-police-serial-list (masked serial NG4Z…Q6L4) and evidence/.
- **Gallery 3 (four steps):**
  - Ask → Check → Approve → Pack. Check and Approve are amber human checkpoints ("✓ You check", "✓ You approve"); Ask and Pack are green "Skill confirms" / "Skill builds".
  - Real figures: £6,458.99; 7 files, 12 approvals; "All 7 unchanged".
  - Agent names appear as small captions.
  - Footer line: "Read-only cameras · nobody identified · originals never moved".
- **Dates:** the claim folder is Claim-2026-10-18 and the inventory is saved 2026-10-12, both on or before 30 Oct 2026. Every "last photo" date shown is on or before 2026-10-11.

## 5. Checks done

1. **Rendered and inspected:**
   - Both PDF pages at 110 dpi, and page 1's top at 200 dpi (tiles, figure pills, bubbles).
   - All four images at full size, the thumbnail at 333×222, and gallery 1 at half size.
   - Fixed along the way: a pill label overflowing its pill, the tile caption touching its border, a mostly blank half page, table cell collisions in galleries 1 and 2, the "83%" overlapping its caption, and uneven card margins in gallery 3.
2. **Overflow guard:** `mkimg_v2.py` measures every string against its box. The final run reports "no overflow detected".
3. **Numbers:**
   - A script pulled every £, GBP and % value from the PDF text, the About, the image generator and the video script, and checked each against `headline-numbers.json` plus the answer key's item prices and policy values. Result: none outside the key.
   - Counts also match the JSON: 12/10 items, 30 fingerprints, 7 files/12 approvals, 83%/92%, 3 over the limit with 2 not specified, 21/21.
   - Item-level prices in the gallery (£2,199.00, £2,399.00, £3,950.00, £749.00, statement £449.00) come from `out/expected.json` and `tests/perfect-inventory.md`.
4. **Contrast (WCAG):**

   | Pair | Ratio |
   |---|---|
   | Green #0B5D3B on white | 7.95 |
   | Green on pale green | 6.99 |
   | Amber #8A5A00 on pale amber | 5.31 |
   | Amber on white | 5.93 |
   | Red #B42318 on white | 6.57 |
   | Grey #555 on white | 7.46 |
   | Light text on green | 6.37 |
   | Header meta on green | 6.00 |
   | Badge text | 15.9 |

   Every pair is at least 4.5:1, and status is never shown by colour alone.
5. **Rules:**
   - All 10 set questions are answered in order, in English. Headings follow the rules' wording, with Q5 and Q6 lightly shortened.
   - Licences, third-party components and external data flows are identified.
   - The AI disclosure is present.
6. **Terminology:**
   - "verifiable integrity record" in the About; "tamper" appears nowhere.
   - "fingerprint" is the plain-language word in the PDF and images.

## 6. Judgement calls and open points

- **Opener moment:** the opener is a generic but concrete moment (the morning after a break-in), not a personal story. Nothing in the files says Olly has been burgled, so I didn't invent one. If Olly has a real moment of his own, it would strengthen Q2 and the About's Inspiration (the organisers' FAQ asks for your own voice). Keep Q2 at 39 words or fewer.
- **Q4 drill wording:** Q4 paraphrases the drill as "Burglary drill: you could prove £12,584.92 for 10 of 12 items" to save words. Gallery 1 and the About quote the JSON string verbatim, including "GBP".
- **Illustrative dates:** the fixtures use 2026-11-23 (inventory/claim) and 2026-11-01 (flood). The mock-ups use 2026-10-12 and 2026-10-18, as the brief asked, so the mock-up dates differ from the fixture dates by design. The flood "notify by 2026-12-01" date is not shown in any asset.
- **Incident time zone:** the incident time in gallery 2 reads "01:00–01:45 BST", because 18 Oct is in BST. The fixture used GMT for its November date.
- **Not touched (outside my assigned paths):**
  - `repo/images/` still holds the **v1** images and v1 mkimg.py, and the README describes that folder as the Devpost images.
  - `out/home-inventory-claim-pack-proposal.pdf` (and `out/pv-*.png`) are still **v1**.
  - Suggested sync: `cp img/*.png repo/images/ && cp mkimg_v2.py repo/images/ && cp home-inventory-claim-pack-proposal.pdf out/`, then rebuild `home-inventory-claim-pack-repo.zip` if it is used.
- **Built with:** `built-with.txt` lists python, reportlab and pillow with a note that they were used only for tests and assets, not in the Skill. Drop them if the list should show only NAS-side components.
- **Approval counts:** "one approval per copied file" (Q10, About) follows the Skill's documented assumption (build-report §5 item 11). It is still pending test-day confirmation, and Q8 says so.
