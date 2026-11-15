# Round 4 panel review: Home Inventory Claim Pack (v2.0.0, as it stands on 3 Nov 2026)

Panel: Judge A (UGREEN product manager), Judge B (UGOS/Uliya platform engineer), Judge C (external hackathon judge, Most Creative lens).
Written 3 Nov 2026, 22:30 GMT. Editing closes 15 Nov 2026 23:45 PST, which is **16 Nov 2026 07:45 GMT** (about 12 days away).

## What was judged

| Item | Path | State |
|---|---|---|
| Skill source | `/workspace/work/ugreen/repo/skill/home-inventory-claim-pack/` (SKILL.md + 10 references) | Byte-identical to the root mirror `home-inventory-claim-pack/` and to the ZIP |
| Skill ZIP | `home-inventory-claim-pack.zip` = `out/` = `repo/dist/` (md5 `118efcba…f5ac`) | 13 entries, 37.6 KB |
| PDF | `home-inventory-claim-pack-proposal.pdf` = `out/` = `repo/proposal/` (md5 `83b18a7b…`). Source `repo/proposal/answers_v2.py` | 2 pages, viewed as rendered pages |
| About | `out/about.md` (the live About still opens with the generic paragraph; Olly will paste the new Inspiration himself) | Read, not scored as a Round 1 input |
| Tagline, tags | `out/tagline.txt`, `out/built-with.txt` | Read |
| Gallery | `img/thumbnail.png`, `img/gallery-1-inventory.png`, `img/gallery-2-claim-pack.png`, `img/gallery-3-agents.png` | All four viewed |
| Kit | `uliya-skill-kit/` (catalog 2.0.0, checker) | Used for the checks below |
| Earlier reviews | `review/round3/rejudge.md` (28.3/40), `review/round3/fixlog.md`, `review/round3/competitors.md` | Read. Every round-3 P0/P1/P2 fix in the fixlog is present in the files, except the personal Inspiration sentence, which only Olly can write |

### Rules and judging criteria, fetched live on 3 Nov 2026

Sources: https://ugreenhackathon.devpost.com/rules, https://ugreenhackathon.devpost.com/resources (FAQ), https://ugreenhackathon.devpost.com/updates (the only update is a community giveaway, with no rule change).

- **Round 1 inputs.** "Judges will review the Round 1 PDF and ZIP Pre-test Skill Package." So the gallery, thumbnail and tagline are secondary: they are seen on the Devpost page, but they are not the judged inputs.
- **Gate.** A pass/fail check that the entry "reasonably fits the theme and reasonably proposes an AI NAS solution". We pass easily.
- **Four equally weighted criteria:**
  - **User Value:** clear problem, clear workflow, useful feedback, meaningful result.
  - **Innovation & Differentiation:** "a substantive new function, interaction, or workflow that differs from conventional AI tools and existing solutions".
  - **Technical Quality:** orchestration, appropriate CLIs and expert agents, permissions and errors, reliability "appropriate to its development stage".
  - **AI NAS Fit & Validation:** "meaningful use of UGREEN AI NAS capabilities … rather than merely running on NAS", and the validation plan.
- **No runtime penalty.** Lack of NAS runtime evidence does not lower a Round 1 score.
- **Finalists and tie-break.** Up to 30 finalists. Ties are broken by User Value first, then by the criteria in order.
- **PDF.** Ten answers, at most 500 English words in total; declarations and licences are excluded.
- **ZIP.** SKILL.md plus references/ only. Name 2–64 characters, lowercase and hyphenated; description at most 1,024 characters; at most 10 MB.
- **FAQ on AI writing.** It recommends skipping AI for "Naming your project", "Writing your text description and PDF answers" and "Coming up with your core idea": "Judges want to hear your ideas in your own words." This matters because the PDF's AI disclosure says Hark gave "drafting and review assistance on … this proposal".

## Checks run today

| Check | Result |
|---|---|
| `node uliya-skill-kit/scripts/check-skill.mjs repo/skill/home-inventory-claim-pack` | static-pass. errors 0, warnings 0, info 0 |
| Frontmatter | Name valid. Description 750 characters |
| Word count (`repo/proposal/wc_v2.py`) | **488 whitespace-separated words** (the number printed in the PDF). **528 by a strict count** that splits on hyphens and slashes. Q6 alone is 56 vs 89, because of `photo-agent`, `search-picture` and similar names. Word and Google Docs count hyphenated names as one word, so 488 is defensible. The margin is 12 words, so every addition below comes with a cut |
| Catalog cross-check of the new proposals | `ug-photo meta` (read, none; returns EXIF data). `create-album-condition` (state-change, **workflow** approval; parameters include `ocr-contains`, `location`, `dir`). `albums` has `album-type` with the values `condition`, `location` and `city`, which confirms smart albums and photo place data exist in UGOS Photos. `album-detail` (read, none). Not documented: the names of the GPS fields that meta returns, the format of the `location` object, whether condition albums update themselves, and how several ocr-contains values combine |
| Fixtures | `repo/round2/synthetic-library/make_photos.py` writes EXIF date and make only. **No GPS**, so nothing about photo place has been tested |

---

## 1. Scores (current files, before any change)

| Criterion | A (PM) | B (Platform) | C (External) | Mean |
|---|---|---|---|---|
| User Value | 8 | 7 | 7 | 7.3 |
| Innovation & Differentiation | 6 | 6 | 6 | 6.0 |
| Technical Quality | 8 | 8 | 7.5 | 7.8 |
| AI NAS Fit & Validation | 8 | 8 | 7.5 | 7.8 |
| **Total /40** | **30** | **29** | **28** | **29.0** |

The score moved from 28.3 (round 3) to 29.0. The round-3 fixes landed:
- The Q5 rewrite, the Q6 agents, the Q8 three-way status and the Q10 answer on losing the NAS.
- The gallery dates, the inventory fingerprint the user keeps off the NAS, and the fallback when the photo index isn't ready.

They removed every defect a judge could point at, but they did not change the idea. Innovation is still the ceiling. 12 of the 50 visible entries are claim-pack or home-inventory Skills (`review/round3/competitors.md`), and judges are unlikely to pass more than 1–3 of them.

**Finalist chance now: about 45–50%.** If changes 1–4 below land, my estimate is about 55–60%. That is a judgement, not a measurement.

### Judge A: UGREEN product manager (30)
- **User Value 8.**
  - Strengths: the problem is concrete (Q2: "can you prove you owned it, and what did it cost?"). Q4 shows both modes in four lines with real numbers. The NAS-loss answer is now in Q10. Approval counts are announced before they happen.
  - Why not 9: Q2 is still a product line ("Insured households…"), not a person. The slim burglary pack costs 12 approvals for 7 files. It is announced and justified, but it is friction at the worst moment.
- **Innovation 6.**
  - What works: Q5 now leads with the two uncommon ideas, the last-photographed date and the limits check before a loss.
  - What a PM asks next: "last photographed **at home**" is the headline promise (PDF header, thumbnail "Still at home ✓"), but the Skill only reads the EXIF **date**. A photo of the laptop taken on holiday would count. The most distinctive claim is asserted, not checked.
  - What a PM sees: everything else (Proof Score, three cheapest fixes, SHA-256 baseline) is also in Claim-Ready and ClaimReady.
- **Technical 8.** The flow is sound, writes are copies, the approvals are honest and the run budget is sensible.
- **NAS Fit 8.** It chains six UGOS areas on local data and leaves a native Home Inventory album and an insured-item tag. But every artefact is a one-off. Nothing keeps working after the Skill finishes, even though an always-on box is the best thing a NAS has over a phone app.

### Judge B: platform engineer (29)
- **Technical 8.**
  - Strengths: it passes the checker, every action and flag is in catalog 2.0.0, the delegations are self-contained, and all five states are handled. The "Conditional capabilities and fallbacks" table is still the best in the niche.
  - Remaining deductions:
    - (a) **Q6 row "14–15 Pack" reads `ug-document, ug-filesystem → file-agent`.** That says ug-document runs under file-agent; it runs under document-agent. Step 15 also uses ug-knowledge save-text, which is missing from the row. Row 8 names `ug-photo` without its agent.
    - (b) **Q8 "Not yet implemented: nothing in this proposal."** Nothing has run on a NAS yet, so this reads as an overclaim. An engineer trusts a list of real gaps more than "nothing".
    - (c) **"Last photographed at home" has no place check** (see Judge A). `meta` returns EXIF and UGOS Photos has location albums, so the data is probably there and unused.
    - (d) The 12-approval headline can become 13: Step 14 `writing` is a gateway action and may prompt. Q9 Core 2 should say what is counted.
    - (e) **Status naming.** "✕ No proof" (inventory-record.md, conversation.md, gallery-1) is used for items that do have ownership proof but lack value proof. The bike row in gallery-1 shows "photo, serial" under Ownership next to "✕ No proof". That works against the "ownership and value kept apart" idea.
- **NAS Fit 8.** The use is meaningful and the data-flow note is correct. It could use more of what is native: smart (condition) albums and photo place data are both in the catalog and both suit this job.
- **User Value 7.** Same 12-prompt concern. The slim pack mitigates it.
- **Innovation 6.** The inventory-time hash with re-verification is good engineering, but it is not unique.

### Judge C: external, Most Creative lens (28)
- **Innovation 6** (up from 5). The rare ideas are now up front. Two things still hold it at 6:
  - **The core "still at home" idea is shallow as built.** A date is not a place. A sharp judge says "so it's a file date".
  - **Voice.** The PDF reads as an expertly edited spec sheet. The FAQ asks for the entrant's own words in exactly these answers. The disclosure says AI drafted parts of the proposal. Q2 and Q5 have no human detail. The About Inspiration is better ("I build small web tools for a living…"), but it isn't live yet, and Round 1 judges read the PDF.
- **User Value 7.** It is credible and testable, and the numbers are consistent.
- **Technical 7.5, Fit 7.5.** Solid. As above, every artefact is one-shot, so nothing makes it feel alive on the box.

### Remaining small defects (all cheap, folded into the changes below)
1. Q6 agent attribution in rows 8 and 14–15 (B-a).
2. Q8 "nothing" (B-b).
3. "✕ No proof" naming for missing value proof (B-e). This appears in the Skill and in gallery-1. The About "Challenges" line uses it too; Olly can align that when he pastes.
4. The approval count may become 13 when the letter-draft prompt appears (B-d).
5. Re-date the PDF meta line and the signature date when the PDF is re-issued. Both currently say 30 October 2026.
6. Gallery-2 folder `Claim-2026-10-29` for an incident starting at 18:00 on 28 Oct. The Skill says `Claim-[incident date]`, so either use 2026-10-28 or define "incident date" as the date the window ends. This is minor.
7. Q3 spends 10 words on "Proof Score with its three cheapest fixes", which is the idea the rival Claim-Ready headlines. Those words would do more as differentiators.

---

## 2. The five highest-leverage changes, ranked by expected score gain

All five are feasible before 16 Nov 07:45 GMT and touch only editable items: the Skill ZIP, the PDF, the gallery, the thumbnail, the tagline and the tags. No runtime results are invented: anything not tested is listed as **pending NAS validation**. A change counts as tested only if the synthetic fixtures and scorer are actually extended and re-run.

### Change 1: Make "still at home" real by checking where the last photo was taken (ZIP + PDF). Expected gain: +0.8 (range +0.5 to +1.2)
**Why.** This is our most distinctive idea, and it sits in the header, the thumbnail and Q5. Right now it is only a date. Adding a place check turns the one idea no rival headlines into a mechanism a platform engineer can verify.
- Innovation: +0.4 mean (A +0.5, B +0.5, C +0.5).
- Technical: +0.2. It closes the gap a judge would otherwise find.
- Fit: +0.2. It uses photo place data that only a photo-indexing NAS holds.

**Skill edits (version 2.1.0):**
- **Step 1 delegation and the fallback meta delegation.** Change "the EXIF capture date and camera model from meta" to: `the EXIF capture date, camera model and GPS position from meta, or "place not recorded"`.
- **New parent rule after grouping in Step 1.**
  > Home place: round each item photo's GPS position to 3 decimal places (about 100 m) and take the position shared by the most item photos. Ask once: "Most of your item photos were taken in one place, for example [photo name]. Is that your home?" Never write or show coordinates; record only "at home", "elsewhere" or "place not recorded".
- **`references/inventory-record.md`.**
  - Field row: rename "Last photographed" to **"Last photographed at home"**: the newest EXIF date among the item's photos at the confirmed home place. Photos with no GPS give the date labelled "place not recorded". If the newest photo is elsewhere, show "last at home [date] · last photo elsewhere [date]".
  - "Last seen" section: an item whose last at-home photo is more than 12 months old goes under Re-photograph, even if a newer photo was taken elsewhere.
- **Step 10 (no inventory).** Apply the same rule to "newest photo before the incident".
- **Step 13 and `claim-pack-layout.md` item block.** `Last photographed at home: [YYYY-MM-DD] (place matches home | place not recorded)`.
- **`capability-map.md`, new conditional row.**
  > Photo place | meta returns EXIF data; GPS field names and the search-picture `location` object format are not documented | GPS read from meta when present; otherwise "place not recorded". The location search parameter is not used.
- **`edge-cases.md`.**
  > No GPS (camera without GPS, stripped metadata): date only, labelled "place not recorded"; place is never guessed from the folder name or the scene.
- **`disclosures.md`.**
  > Photo positions are compared during the run and never saved; with a cloud model, the positions it reads go to that provider.
- **`validation.md` and the changelog.** Add a 2.1.0 entry. Re-run the checker on the unzipped ZIP.
- **Optional, only if time allows.** Add a GPS IFD to the fixture photos in `make_photos.py`. One item (e.g. the mirrorless camera) gets a newer photo taken elsewhere. Then extend `expected.json` and `score.py`, re-run, and only then say "tested on synthetic data". Otherwise it goes under Q8 "pending".

**PDF edits.**
- Q3 and Q5 say "last photographed at home (place-checked)".
- Tile 4: "1 item not photographed at home for over a year".
- Q6 row 1: "1–2 Find, last at home | … | search-picture, meta, vision-vlm, vision-ocr".
- Q8 pending: "photo place data".

**Gallery-1.** Header "Item · last at home". On the camera row, optionally show "last at home 2026-02-07 · elsewhere 2026-08-…" (photo capture dates may be before the Hackathon; only Skill-run dates must be ≥ 22 Oct).

### Change 2: A smart receipts album that keeps collecting proof after the Skill finishes (ZIP + PDF). Expected gain: +0.6 (range +0.3 to +0.9)
**Why.** This answers "rather than merely running on NAS".
- UGOS supports condition (smart) albums: `create-album-condition` with `ocr-contains`, and `albums album-type condition`.
- One approval sets up a "Receipts to file" album that should collect every future photo with TOTAL printed on it. The next refresh starts from that album.
- That is a native, always-on part with no scripts. The strongest broad rival, Home Inventory Keeper, says outright that the platform has no scheduler. This is the platform-native answer to that.
- Fit: +0.3. Innovation: +0.3. It also strengthens the "keeps that proof ready" promise in the Goal.

**Skill edits.**
- **Step 8: new delegation, offered as optional.** Announce "up to 6 prompts on a first run".
  `delegate --target photo-agent --instruction 'Run albums with keyword Receipts to file and album-type condition. If no album has exactly that name, call create-album-condition with album-name Receipts to file and ocr-contains TOTAL, and return its real album_uuid and status. If one exists, change nothing and return its album_uuid.'`
- **`conversation.md` "Inventory saved", one line:**
  > From now on, any photo with a till total on it lands in the album **Receipts to file**. Snap receipts at the till; next time you say "update my home inventory", I start there.
- **Step 3 on a refresh.** Before the text searches, call `album-detail` with that album_uuid and get-type full, and add its photos to the receipt candidates. The text searches still run.
- **`capability-map.md` row.**
  > Smart album updates | create-album-condition exists and albums lists album-type condition; whether new photos are added automatically, and how several ocr-contains values combine, are not documented | One keyword (TOTAL). Refresh always runs the full text search, so nothing depends on the album updating.
- **`edge-cases.md`.**
  > Smart album empty or not updating: refresh uses the Step 3 text search as before.
- **`validation.md`, a testing-day check.** Photograph a new synthetic receipt after the album exists and see whether it appears. This is pending, not claimed.
- Add both new actions (create-album-condition, album-detail) to "Actions used", making **33**.

**PDF edits.**
- Q6 row 8: "8 Save, keep filing | ug-filemgr → file-agent; ug-knowledge → knowledge-agent; ug-photo → photo-agent | tag-add-file, save-text, create-album, create-album-condition".
- One clause in Q5 or Q3: "and leaves a smart album that keeps collecting receipts".
- Q8 pending: "smart-album updates".

### Change 3: Q2 and Q5 rewritten by Olly in his own words, around one sharp idea (PDF; tagline optional). Expected gain: +0.5 (range +0.2 to +1.0, the highest variance)
**Why.**
- The FAQ says judges want the entrant's own words in the PDF answers and the core idea, and our disclosure admits AI drafting help. In a niche where many rivals read alike, one human, specific paragraph is the cheapest way to stand out.
- It lifts Judge C's Innovation score most, and helps A's User Value.
- The text must come from Olly. A reviewer, or Hark, writing it for him would defeat the point. Also, do not invent a personal story.

**What to give Olly (facts only; he writes the prose):**
- **Q2 (budget 45 words).** Who it is for, and why he cares. Use a true detail if he has one: something he owns, a time he couldn't find a receipt, a friend's claim. If he has none, a plain statement of why the problem annoyed him is fine. No invention.
- **Q5 (budget 55 words). Lead with one idea**, then the rest. Suggested lead: *"Proof that it was still at home, not just that you once bought it."* Facts available:
  - built from photos already taken, with nothing typed in;
  - last photographed **at home**, place-checked (change 1);
  - UK single-item, valuables and specified-items limits flagged **before** a loss;
  - a smart album keeps filing receipts (change 2);
  - works with no inventory after a loss.
  - Fingerprints only as support, since rivals claim them too.
- **Tagline (optional, Devpost card only).** The current one is not a copy of a rival and can stay. If Olly rewrites it, keep it under 200 characters and lead with "still at home".
- **After he writes them,** update the AI disclosure to say so truthfully (e.g. "Answers 2 and 5 are my own words; AI checked grammar"), but only if that is what happened.

### Change 4: Accuracy and word-budget pass on Q3, Q6, Q8, Q9 and Q10, plus the status label (PDF + ZIP). Expected gain: +0.3 (Technical, mostly Judge B; it also removes the word-count risk)
1. **Q6 rows** (agents corrected; includes changes 1 and 2):
   - `1–2 Find, last at home | ug-photo → photo-agent | search-picture, meta, vision-vlm, vision-ocr`
   - `3–5 Value, policy | ug-photo → photo-agent; ug-document → document-agent | search-picture (ocr-contains), extract, reconcile, qa`
   - `7, 11 Baseline | ug-filesystem → file-agent | sha256sum`
   - `8 Save, keep filing | ug-filemgr → file-agent; ug-knowledge → knowledge-agent; ug-photo → photo-agent | tag-add-file, save-text, create-album, create-album-condition`
   - `12a Cameras | ug-surveillance → security-monitor-agent | cameras, event-timeline, event-evidence`
   - `14–15 Pack | ug-document → document-agent; ug-filesystem → file-agent | writing, mkdir, cpmv copy`
2. **Q8**, replacing "nothing in this proposal":
   > ✓ Implemented: SKILL.md v2.1.0, ten references; static-pass, 0 errors, 0 warnings; 33 catalog actions verified; synthetic scorer passes every perfect fixture and catches every seeded fault. ✕ Not yet implemented: no NAS run yet; replacement-cost lookup and mailbox import are out of scope. ○ Pending NAS validation: OCR quality, photo place data, smart-album updates, approval counts, snapshot export.

   If the fixtures are not re-run after changes 1 and 2, keep "33 catalog actions verified" (a static check), but do not say the scorer covers the place check.
3. **Q3**, replacing "Proof Score with its three cheapest fixes", which is the rival's headline:
   > Inventory mode matches valuables in photos to receipts or statement lines, keeps ownership and value proof apart, finds when each was last photographed at home, quotes policy limits and fingerprints every proof file. Incident mode re-checks those fingerprints and builds a theft or damage pack.

   That is 45 words, against 48 now.
4. **Q9 Core 2.** "approvals announced equal prompts seen (12 for the folder, copies and saves)". Swap in for "12 approvals announced" only if it fits the budget.
5. **Q10.** Drop "Snapshot export and", since it now sits in Q8 pending. Q7: drop "One opening question with defaults." These cuts pay for changes 1 and 2.
6. **Word budget.** Measured with `wc_v2.py`-style counting on these drafts, with Q5 at 55 words: **493 words** before the Q7 and Q10 trims, about **485** after. Keep the printed figure ≤ 490, and recount from the rendered PDF, not the source. Change the note to "Word count of the ten substantive responses (whitespace-separated words): N (limit 500)". The strict hyphen-splitting count will stay above 500 because of CLI and agent names. That is unavoidable without dropping the agent names Judge B asked for. I judge the risk as low, but Olly should know about it.
7. **Status label.** Rename "✕ No proof" to **"✕ No value proof"** in `inventory-record.md` (lines 58 and 78), `conversation.md` (line 11) and gallery-1 (bike row). Re-date the PDF meta line and the signature to the re-issue date. Bump SKILL.md "Version 2.1.0" and the PDF meta line. Re-zip, run the checker on the unzipped ZIP, and copy to `out/` and `repo/dist/`.

### Change 5: Replace gallery-3 and refresh the thumbnail so the gallery shows the differentiators, not generic control (images). Expected gain: +0.2 (low, because Round 1 judges read the PDF and ZIP; it is higher for anyone who opens the Devpost page)
**Why.** Gallery-3, "You stay in control at every step", repeats what every rival shows: approvals, read-only cameras, nobody identified. It spends a whole image on the minimum standard.
- **New gallery-3: "Proof it was still at home"**, for one item, in a mock-up style:
  - a strip of the camera's photo dates marked **at home / elsewhere / place not recorded**;
  - "last at home 2026-02-07";
  - the limits line "above £1,500 single-item limit, not specified (cl. 4.3)";
  - a small card "Receipts to file · smart album · keeps collecting";
  - the off-NAS fingerprint line.
  - Keep the "Illustrative mock-up · synthetic data · not a NAS screenshot" bar. Skill-run dates must be ≥ 2026-10-22 (consistent with the inventory saved 2026-10-23).
- **Thumbnail.** Keep the layout. Change the card row "Still at home" to "**At home** 07 Feb" or similar, so the unique promise is concrete. Optionally swap the "Burgled or flooded?" headline (the rivals' framing) for Olly's tagline from change 3.
- **Gallery-1.** Apply the change 1 column label and the change 4 status label.
- **Built-with tags.** No change needed; the current list has no python, reportlab or pillow. Optionally add `create-album-condition` once change 2 lands.
- Edit `repo/images/mkimg_v2.py`, re-render to `img/` and `repo/images/`, and view every image again (text overflow, dates, labels).

### Considered and not recommended
- **Cutting the 12 approvals** by tagging evidence (one prompt) instead of copying it. This would help User Value, but it changes the headline numbers across the PDF, images, fixtures and the About. The About can't be edited by automation, so the risk of inconsistency outweighs the gain this late.
- **Including the family's shared photo space** (search-picture `range-share`). Useful, because proof often sits on a partner's phone. But it is a second new mechanism, with undocumented semantics, on top of changes 1 and 2. Mention it in "What's next" at most.
- **More capabilities for their own sake** (timeline, scan-dedupe, collect-evidence). These would add catalog surface without user value. Judge B would read it as padding.

## 3. Expected scores if changes 1–5 land (estimate, not a measurement)

| Criterion | A | B | C | Mean |
|---|---|---|---|---|
| User Value | 8 | 7.5 | 7.5 | 7.7 |
| Innovation & Differentiation | 7 | 6.5 | 7 | 6.8 |
| Technical Quality | 8.5 | 8.5 | 7.5 | 8.2 |
| AI NAS Fit & Validation | 8.5 | 8.5 | 8 | 8.3 |
| **Total /40** | **32** | **31** | **30** | **31.0** (about +2.0) |

Changes 1 and 3 carry most of the Innovation gain. Change 3 depends entirely on Olly writing it himself.

## 4. Order of work suggested (about 1.5 days of edits, plus Olly's 30 minutes)
1. Change 1 and change 2 Skill edits → bump to 2.1.0 → checker on the unzipped ZIP.
2. Change 4 Q3/Q6/Q8/Q10 text in `answers_v2.py`, and the status label in the Skill.
3. Olly writes Q2 and Q5 (change 3) → rebuild the PDF with `mkpdf_v2.py` → recount from the rendered PDF (≤ 490) → re-date.
4. Change 5 images.
5. Sync `out/` and `repo/dist/`, and check that md5s match.
6. Upload the ZIP, PDF, images and thumbnail before 16 Nov 07:45 GMT. Olly pastes the About Inspiration himself.

## Notes and discrepancies
- The assignment names `repo/skill/home-inventory-claim-pack/` as the source. The root `home-inventory-claim-pack/` folder and all three ZIPs are identical to it.
- While I worked, another process wrote files under `review/round4/raw/` (Devpost page harvests). They are not mine and I did not use or change them.
- Nothing here was run on a NAS. All behaviour of meta GPS fields and condition albums is unverified; the changes are written so they degrade to today's behaviour if those features don't work as hoped.
