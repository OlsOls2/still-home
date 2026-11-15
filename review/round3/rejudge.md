# Fresh panel re-judge: Home Inventory Claim Pack v2.0.0 (Round 1)

Panel: Judge A (UGREEN PM), Judge B (Uliya/UGOS platform engineer), Judge C (external AI/startup judge, Most Creative lens). Judged blind: I did not read the earlier judges.md.
Date: 30 Oct 2026, 12:00 GMT.

Files judged:
- PDF `/workspace/work/ugreen/home-inventory-claim-pack-proposal.pdf`
- ZIP `/workspace/work/ugreen/home-inventory-claim-pack.zip`
- Images `/workspace/work/ugreen/img/*.png`
- `out/about.md`, `out/tagline.txt`, `out/built-with.txt`

Rules: https://ugreenhackathon.devpost.com/rules (local copy `review/round3/raw/rules.html`).

---

## 0. Verdict

| | A (PM) | B (Platform) | C (External) | Mean |
|---|---|---|---|---|
| User Value | 8 | 7 | 7 | 7.3 |
| Innovation & Differentiation | 6 | 6 | 5 | 5.7 |
| Technical Quality | 8 | 8 | 7 | 7.7 |
| AI NAS Fit & Validation | 8 | 8 | 7 | 7.7 |
| **Total /40** | **30** | **29** | **26** | **28.3 (7.1 avg)** |

- **PDF first-30-seconds score: 7.5/10.** In 30 seconds a judge can tell what it is, who it is for and what comes out. Two things cost points: the tiles are cryptic ("£4,598 over limit, unspecified", "0/0/0"), and the headline difference (Q5) is one a public rival also claims.
- **Predicted tier: upper band.** I estimate the top ~10–15% of eligible entries, and #1–3 of the 12-strong inventory/claim cluster on depth and honesty.
- **Finalist probability: about 45% (range 35–55%).** The ceiling is the niche, not the build. Judges are unlikely to pass more than 1–3 look-alike claim Skills into a 30-slot final. Your Innovation score has to beat ClaimReady and Claim-Ready head-to-head.
- **Most Creative chance: low (<10%).** Innovation is the weakest criterion, and that is the one that decides this prize.

---

## 1. Checks run

| Check | Result |
|---|---|
| `node uliya-skill-kit/scripts/check-skill.mjs repo/skill/home-inventory-claim-pack` | **static-pass**, 0 errors / 0 warnings / 0 info, catalog 2.0.0, 11 files |
| Unzipped ZIP to a temp dir and ran the checker on it | **static-pass**, 0/0/0 |
| ZIP contents vs `repo/skill/…` vs `home-inventory-claim-pack/` | Byte-identical (`diff -r` clean). `out/` copies of the PDF and ZIP are identical to the root copies (`cmp`) |
| ZIP layout | `home-inventory-claim-pack/SKILL.md` + 10 `references/*.md`. 36 KB zipped, 82,947 B unzipped. No scripts, manifests, binaries, README or credentials |
| Frontmatter | name `home-inventory-claim-pack` (valid). Description 750 chars (limit 1,024) |
| References linked from SKILL.md | 10 of 10 linked directly |
| Capability evidence heading and format | `# Generation-time capability evidence`, ``- `cli` → `agent` ``, 7 CLIs, 5 agents (matches the checker's regex) |
| PDF | 2 pages, A4, 52 KB. The 10 question headings match the rules' 10 questions. DejaVu is embedded; Helvetica uses the standard-14 (not embedded, fine) |
| TODO/TBD, third-party brands in the entry | None found. Only sponsor marks (UGREEN, UGOS, Uliya, iDX6011 Pro) and tool names in the licence and AI disclosure |

### Judge B: catalog verification (every action and flag in SKILL.md and PDF Q6 checked against `uliya-skill-kit/data/capability-catalog.json` 2.0.0)

All **31 actions** exist under the right CLI and agent, and every parameter and enum value used is in the catalog:

| CLI → agent | Actions used | Notes |
|---|---|---|
| ug-photo → photo-agent | health(domain), object-albums(album-name), search-classify(category file-image-recognition, keyword), search-picture(ai-object-name, dir, ocr-contains, start-time, end-time, page-size), search-screen(category screen/ocr/scene, keyword), meta, vision-vlm(path, prompt), vision-ocr(path), albums(keyword), create-album(album-name, add-item[+]) | create-album is `workflow` approval ✓ |
| file-workflow → file-agent | get-user-dir | ✓ |
| ug-filesystem → file-agent | ls, find(path, pattern, type documents/image, max-depth, limit), stat, cat(offset, length), sha256sum, mkdir(parents), cpmv(src, dst, type copy, overwrite) | cpmv src is not repeatable, so one copy per call is correct. mkdir and cpmv are `gateway` ✓ |
| ug-filemgr → file-agent | tag-get-by-name(name), tag-add(tag-id), tag-add-file(path[+], tag-id), tag-filter(tag-id) | tag-add has no `name` parameter. Passing the name as tag-id follows the catalog example, then the tag is re-read ✓ |
| ug-document → document-agent | extract(query, file, schema receipt, max-files ≤500), reconcile(file, max-files ≤200), qa(query, file, intent extraction, answer-mode list/table), writing(task draft, style formal) | writing is `gateway` / mixed ✓ |
| ug-knowledge → knowledge-agent | save-text(path, content, filename-hint; returns outputFile, contentBytes, verified), audio-transcription(path) | ✓ |
| ug-surveillance → security-monitor-agent | cameras(status 0..3, include-deleted), event-timeline(start-time*, end-time*, timezone, camera-id[+], limit), event-evidence(event-id[+], evidence-type snapshot, purpose export_request, max-items, ttl-sec) | Face, identity and plate actions are not used ✓ |

Semantics the catalog does **not** document. The Skill or About relies on these:
1. What each `cameras` status value 0–3 means. The capability map hedges this. About and edge-cases.md assert "unplugged/removed cameras are listed".
2. Whether `event-evidence` saves a NAS file. Hedged with a fallback ✓.
3. Whether `search-picture` dates are capture or upload dates. Hedged: re-checked against EXIF ✓.
4. Whether `search-picture dir` works while AI indexing is not ready. Not hedged (see P1-7).
5. Whether `writing` triggers an approval prompt. Handled in Step 14, but not counted in announcements (see P2-9).

---

## 2. Judge-by-judge evidence

### Judge A: UGREEN PM (30/40)
- **User Value 8.** The problem is real and well framed (Q2: "can you prove you owned it, and what did it cost?"). Q4 shows the whole loop in two exchanges with concrete numbers (£12,584.92 for 10 of 12, "7 files, 12 approvals… £6,458.99"). Three things make it useful before any loss: the before-loss limits check, the "three cheapest fixes" and the burglary drill. Approval counts announced in advance and plain-English templates (conversation.md) show product care. It loses a point because **the PDF never answers "what if the NAS is stolen or burnt too?"**. That is the first question a PM asks about a burglary/fire Skill. The Skill does tell users to keep a copy away from home (conversation.md, "Inventory saved"), but the PDF doesn't say so.
- **Innovation 6.** It is a better-executed member of a crowded idea. The genuinely rare parts are buried. The last-photographed recency ("was it still at home?") isn't in the PDF at all. The UK policy mechanics (single-item, specified items, valuables limit, average clause, quote-only) get one clause in Q3.
- **Technical 8.** The flow is sensible and honest about approvals, and there are clear fallbacks.
- **NAS Fit 8.** It uses Photos AI search, OCR, vision, Documents extract/reconcile/qa, Knowledge save, Files hashing/copy, Tags, Albums and Surveillance: six areas, all on local data. This is exactly the "chain capabilities" story UGREEN's starter kit promotes. A Home Inventory album in UGOS Photos is a nice native artefact.

### Judge B: platform engineer (29/40)
- **Technical 8.** It passes the checker on both the repo and the unzipped ZIP. All 31 actions and their flags are valid. The parent only delegates, and every instruction is self-contained with real upstream values. All five states are handled. It has a run budget, resumable drafts, copy-not-move with `overwrite false`, one cpmv per file (correct: src isn't repeatable), and a re-read tag id after tag-add. capability-map.md's "Conditional capabilities and fallbacks" table is the best platform-honesty artefact I have seen in this niche.
  Deductions:
  - (a) PDF Q6 lists `ocr-contains` as an **action**. It is a search-picture parameter.
  - (b) The Step 1 fallback for "indexing not ready" is another photo-index search (`search-picture dir`), not a file-system listing.
  - (c) The "unplugged cameras" claim rests on undocumented status semantics.
  - (d) The baseline lives on the same NAS, and the inventory's own fingerprint is never handed to the user. So "unchanged since" is self-attested unless the user keeps something off-box (only the claim-pack index gets an off-box fingerprint).
- **NAS Fit 8.** The use is meaningful and local-first. The data-flow disclosure is correct: on-device means nothing leaves; a cloud model means content goes to that provider.
- **User Value 7.** The approval count is honest, but 12 prompts for a slim pack after a burglary is a lot. That is mitigated by announcing it and offering the slim pack.
- **Innovation 6.** Technically the inventory-time hash plus re-verify is good, but Claim-Ready describes the same mechanism publicly.

### Judge C: external AI/startup, Most Creative lens (26/40)
- **Innovation 5.** Q5's headline is "Fingerprinting at inventory time lets the pack say 'unchanged since'". The public Claim-Ready page says it "re-verifies each file's SHA-256 fingerprint against the one recorded at inventory time". Its "Claim-Ready score… plus the three missing proofs that would raise it most" is the same idea as Proof Score plus three cheapest fixes. A judge who reads both will see a copy, whoever was first. The distinct ideas, which no visible rival headlines, are:
  - **last photographed = proof it was still at home**
  - the **UK limits check before a loss** (unspecified items over the single-article limit, the valuables limit, the average clause quoted)
  - **ownership vs value as separate proofs**, with statement lines accepted after confirmation
  - the **damage path with emergency-cost receipts**

  These are spread across About and the Skill, not put up front.
- **Voice / AI-sounding prose.** The FAQ says judges "want to hear your ideas in your own words". Stock or AI-pattern signals I see:
  - The tagline "Burgled or flooded? Your proof is already on your NAS." is a close variant of the rivals' "Your NAS already holds the proof". It appears in the tagline, PDF subtitle, SKILL.md Goal and thumbnail.
  - About relies on staccato "It never… It never…" triplets.
  - Aphorisms: "Proof made before the loss, checked after it."
  - Four bolded coined terms in one page (proof baseline, Proof Score, burglary drill, verifiable integrity record).
  - Inspiration has no personal or specific moment, only a generic "The morning after a break-in…".

  To be fair, the prose is plain, British and free of hype words, which is cleaner than most rivals. But it reads as an expertly edited product sheet, not a person.
- **User Value 7, Technical 7, Fit 7.** Solid, credible and testable. The validation numbers are concrete and internally consistent (I verified them against the fixtures).

---

## 3. Versus the strongest rivals (from their public Devpost pages)

| Rival | What it has that we don't (publicly) | Where we are ahead |
|---|---|---|
| **ClaimReady** (devpost.com/software/claimready-tfrdxo). Strongest | Missing-evidence alternatives list; notification deadline with the date computed (we also do this: policy-check.md "claim-time use", but the PDF doesn't say so); append-only manifest with re-runs; **photos showing people excluded by default**; voice-memo transcription (we have it, optional, but it's unmentioned) | UK limits check before loss; last-photographed column; damage path with extra costs; concrete validation numbers and an auto-scorer; approval counts announced |
| **Claim-Ready** (claim-ready-kc431p) | Same inventory-time hash re-verify and score + 3 fixes, **in a tighter 620-word pitch** | Ownership/value split, statement lines, receipt-by-text, incident paths, policy depth, validation |
| **Homeproof** (homeproof-2n1rgy) | **Local dry run with 12 real photos** and the holes it found; CSV; explicit answer to "the NAS burns with the house" | Zero new capture (Homeproof asks you to photograph rooms); claim/incident side; policy check |
| **Home Inventory Keeper** | Breadth (warranty watch, manuals, move-out, estate export) | Focus and depth on the claim moment |
| **Claim Evidence Pack** (hi-05awpv) | Five claim types; reconcile against the other side's list; ~13 images | Inventory-before-loss and baseline; policy limits |

Net: on the materials, we are at least level with ClaimReady and ahead of the rest on depth and honesty. We are not clearly ahead on **idea**. The cheapest lever is to put the rare ideas (recency, before-loss UK limits check, NAS-loss answer) in Q5 and the tiles.

---

## 4. Number and term consistency audit (PDF × Skill × images × About × fixtures)

I checked these against `repo/round2/synthetic-library/headline-numbers.json` and `out/expected.json`. All are consistent:
- 12 items; 10 receipted = £12,584.92 (sum of the 10 receipt prices checks out)
- Proof Score 83% (10/12), 92% after the lens line (11/12)
- 3 over the £1,500 limit = £8,548.00; laptop + camera unspecified = £4,598.00
- unspecified valuables £5,626.99 vs £5,000 (4.4); 25% of the £50,000 sum insured
- 30 fingerprints
- burglary laptop + watch + console = £6,458.99, slim pack 7 files / 12 prompts (1 folder + 7 copies + 4 saved files)
- no-inventory £2,508.99
- flood £1,648.00, 3 damage photos, £265.00 extras, notify by 2026-12-01
- vacuum £599.99 → £699.99
- 31 actions; version 2.0.0 everywhere; catalog 2.0.0
- Laptop serial NG4ZX7HKQ6L4 matches the gallery's "NG4Z…Q6L4"
- The gallery E03 fingerprint `eca88721…163c7f6` is the real SHA-256 of the r01 fixture
- 7 seeded inventory faults, all caught (so "every seeded fault caught" holds)

The inconsistencies I found are listed as defects below.

---

## 5. Remaining defects, prioritised

### P0: fix before upload (judged files, cheap)

**P0-1. The changelog in the judged ZIP calls 1.0.0 the "Round 1 submission".** `references/changelog.md`, last section. This *is* the Round 1 submission (v2.0.0). The rules say "Previously developed Skills or submission materials may not be reused". A Judge B reading this may wonder whether 1.0.0 was submitted elsewhere or earlier.
Fix: replace
`## 1.0.0`
`Round 1 submission.`
with
`## 1.0.0`
`First working draft, October 2026, written during the Hackathon.`
Then re-zip, re-run the checker on the unzipped ZIP, and copy to `out/`.

**P0-2. PDF Q6 lists a parameter as an action, and agents are missing from half the rows.** Row "3–5 Value, policy" says `ocr-contains` under Actions. Rows 3–5, 8 and 14–15 give CLIs without their agents, so document-agent and knowledge-agent are never named, although Q7 says "five registered experts". This is the platform engineer's core question.
Fix (Q6 rows; +6 words):
- `3–5 Value, policy | ug-photo → photo-agent; ug-document → document-agent | search-picture (ocr-contains), extract, reconcile, qa`
- `8 Save | ug-filemgr → file-agent; ug-knowledge → knowledge-agent; ug-photo | tag-add-file, save-text, create-album`
- `14–15 Pack | ug-document, ug-filesystem → file-agent | writing, mkdir, cpmv copy`

### P1: should fix (score-moving or credibility)

**P1-1. Q5 leads with a difference a public rival also claims, and omits our rare ones.** (Innovation; Most Creative.)
Replace Q5 with (59 words, +19). Olly should reword it in his own voice:
> Inventory apps need fresh data entry and estimate values; chat AIs can't see your files. This builds the list from photos you already took, shows when each item was last photographed at home, and flags policy limits before a loss. Fingerprints taken at inventory time let the pack say "unchanged since" that date. It also works with no inventory.

**P1-2. Q10 omits "external dependencies / technical risks" in name, and the NAS-loss scenario.** Replace Q10 with (61 words, +22; drop "One approval per copied file." to save 5 if needed):
> Depends on image quality and photo indexing. Unphotographed items can't be found; emailed receipts must be saved first. Purchase prices only; replacement cost is the user's. One approval per copied file. Snapshot export and camera status values are undocumented, so fallbacks exist. If the NAS itself is stolen or burnt, only the off-site copy the Skill asks you to keep survives.

**P1-3. Q8 lacks the "not yet implemented" category the rules ask for**, and "21/21" is jargon. Replace Q8 with (51 words, +10):
> ✓ Implemented: SKILL.md v2.0.0, ten references. Checker static-pass: 0 errors, 0 warnings, 0 info. 31 catalog actions verified. Synthetic auto-scorer: all perfect fixtures pass (inventory 21 of 21 checks, four claim cases); every seeded fault caught. ✕ Not yet implemented: nothing in this proposal. ○ Pending NAS validation: OCR quality, approval counts, snapshot export.

**Word budget:** with P0-2 + P1-1/2/3, the ten answers go from 434 to **491** (the alnum-token count the entry uses). That is under 500, but tight. If you want margin, drop "One approval per copied file." from Q10 (→ 486) and recount from the rendered PDF.

**P1-4. The word-count note invites a recount that fails.** The note "counting the header line, tiles and Figure 1 text as well: 495 (limit 500)" is a problem. By the same counter, the 19-word meta line under the title and the title itself aren't in that 495. A strict counter (splitting on "/" and "–") gives 535 for the same set, and 576 with headings. Only the ten responses are limited, so the extra figure only creates risk.
Fix: `Excluded from the word limit. Word count of the ten substantive responses: [N] (limit 500). Question headings follow the rules' ten questions.`

**P1-5. The integrity claim overstates what an on-NAS baseline proves (About; Skill template).**
- About says "If you claim later, each file can be shown to be unchanged since that date" and "Fingerprinting at inventory time shows the receipt hasn't changed since that date."
- The Skill's "Inventory saved" template says "after a loss I can show it is unchanged since [date]."

The baseline is stored in an editable file on the same NAS, so to a third party it is self-attested. Only the claim-pack index's fingerprint is handed to the user to keep off-box.
- About fix: `…each file can be checked against the fingerprint taken that day. Email the inventory's fingerprint to yourself when you save it, and that email's date backs up the "unchanged since" line.`
- Skill fix (optional, strengthens the core idea; no new capability, since sha256sum is already used):
  - After the Step 8 save-text, add `delegate --target file-agent --instruction 'Run sha256sum on [inventory outputFile from knowledge-agent] and return the value.'`
  - In conversation.md "Inventory saved", replace "Every proof file was fingerprinted today, so after a loss I can show it is unchanged since [date]." with: `Every proof file was fingerprinted today. Keep this code somewhere other than the NAS (email it to yourself): Inventory fingerprint: [full 64-character value]. After a loss it shows your inventory, and every file in it, hasn't changed since [date].`
  - Then bump the "up to 5 prompts" text only if it changes (it doesn't: sha256sum is read-only), add a changelog line, and re-run the checker.

**P1-6. Gallery mock-up dates fall before the Hackathon started (22 Oct 2026).** gallery-1 says "Home Inventory saved 2026-10-12". gallery-2 and gallery-3 say "Claim-2026-10-18" and "prepared 2026-10-18". Your PDF declaration says the Skill was developed during the Hackathon Period, and the fixtures use 2026-11-23. A sharp judge reads these as the Skill having run before the Hackathon.
Fix in `mkimg_v2.py`: inventory date `2026-11-02`; claim folder, prepared date and baseline lines `2026-11-08`; "unchanged since 2026-11-02". Change the incident zone **BST → GMT** (UK clocks go back 25 Oct 2026). Re-render and re-check.

**P1-7. Step 1 fallback depends on the same photo index it is falling back from.** "If indexing is not ready or every search is empty, use search-picture with dir…" is still a photo-index query.
Fix (SKILL.md Step 1, replace that sentence): `If indexing is not ready or every search is empty, return that status and stop; the parent then asks file-agent to find type image under [home folder path or the named photo folder], at most 300 files, and asks photo-agent for meta on those paths only.` Add a matching line to edge-cases.md ("Photo index not ready").

**P1-8. "Lists every camera including unplugged ones" is asserted, not documented.** It appears in About (theft path bullet) and in edge-cases.md ("Offline and removed cameras are still listed, and earlier events are still returned").
- About fix: `…lists cameras for every status the NAS reports, including offline and deleted ones…`
- edge-cases.md fix: `Cameras are queried for every status value and with include-deleted, so offline and removed cameras should still be listed; what each status value means is checked on testing day.`

### P2: polish

1. **Gallery-3 picker reply is inconsistent with the Skill's own picker.** conversation.md lists "1 TV · 2 Games console · 4 14-inch laptop · 7 Diver's watch". By that list, "1, 4, 7" = TV + laptop + watch = £7,048.00, not £6,458.99. Change to `Reply "2, 4, 7"`.
2. **Status wording.** gallery-1 says "✕ No value proof"; the Skill and About say "✕ No proof". Use `✕ No proof` (sub-label "Value needed" is fine).
3. **Currency format.** The burglary drill reads "GBP 12,584.92" in gallery-1 and About, but "£12,584.92" in PDF Q4 and elsewhere. Use `£12,584.92` in About and the image.
4. **Gallery-2 cover summary** shows "Incident Burglary · 01:00–01:45 BST". The Skill's cover template uses the confirmed window. Use `Burglary · 18:00–08:00 GMT` (with the new dates), or label it `events 01:00–01:45`.
5. **Gallery-2 exhibit order** (laptop E01–E03 first) vs item blocks (highest price first: watch). Optional: number exhibits in block order, or say nothing.
6. **PDF tiles.**
   - "£4,598 over limit, unspecified" → `£4,598 above the single-item limit, not specified`
   - "0/0/0 checker errors, warnings, info" → `0 errors, 0 warnings · official checker`
   - Consider swapping the checker tile for `last photographed: 1 item over a year` to show the rare idea.
7. **AI disclosure vs licence line conflict.** The PDF says Hark was used "to generate the synthetic test images and the illustrative mock-ups", and also "the mock-up images were drawn with Pillow". Fix: `…to generate the synthetic test photos, and to write the Pillow script that draws the illustrative mock-ups.`
8. **Third-party "sources" missing** (the rules ask for "third-party components, their sources and applicable licenses"). Fix: `ReportLab (BSD licence, reportlab.com); Pillow (HPND licence, python-pillow.org); DejaVu fonts (DejaVu Fonts licence, dejavu-fonts.github.io).`
9. **Writing-step approval isn't announced.** Step 14 `writing` is gateway and may prompt; the announcement rule says "before any write, state… how many prompts". Add to Step 14: `Before calling writing, say: "Your NAS may ask once to save a draft of the letter."`
10. **Incident templates say "Nothing is sent anywhere".** With a cloud model, images and documents go to that provider. Change to `I won't send anything to your insurer or anyone else` (and keep the disclosures.md rule).
11. **People in photos.** Rivals exclude photos showing people by default. Cheap privacy add: Step 2 VLM prompt, append `Say if a person is visible.`; Step 13: `Photos with a person visible are left out of the pack unless the user adds them.`
12. **Built-with tags** include python, reportlab and pillow. To a skim reader that signals scripts. Drop them (the note in built-with.txt already suggests this).
13. **Voice (Judge C).** Only Olly can supply this; don't invent it. Add one true, specific sentence in Inspiration in his own words (why he cares, or a real moment). Thin the bolded coined terms in About to two (Proof Score, proof baseline). Consider a tagline that isn't a variant of the rivals' "your NAS already holds the proof". The FAQ calls naming and taglines the entrant's own call.
14. **Q7 data handling is compressed** ("on-device, nothing leaves the NAS"). If there is room: `On-device model recommended; with a cloud model, images go to that provider.` The disclosure box already covers this, so it's optional.
15. **Visual.** gallery-3: "Approve" heading nearly touches the card's right border, and the quote boxes are half empty. thumbnail: the "Claim pack" card has dead space below "Unchanged". PDF page 1 has ~8% blank space at the bottom, which could carry a "last photographed" line or a NAS-loss line.

### Rule compliance summary
- ✓ ZIP ≤10 MB, SKILL.md entry point, references linked, no scripts or binaries, no real personal data, no credentials.
- ✓ Name and description format; static pass.
- ✓ Ten questions answered: 434 words by the entry's counter, 470 by a strict counter. Both are under 500.
- ✓ AI tools disclosed in both PDF and ZIP (disclosures.md).
- ✓ External data flows disclosed with the cloud-model caveat.
- ✓ Mock-ups labelled "Illustrative mock-up · synthetic data · not a NAS screenshot" on all 4 images and in About.
- ✓ No third-party trademarks in the images or Skill.
- ✗ Third-party licences named but without sources (P2-8).
- ✗ Changelog wording (P0-1).
- ✗ Q8 lacks the "not yet implemented" category (P1-3).

---

## 6. If you only do five things
1. P0-1 changelog line.
2. P0-2 Q6 table.
3. P1-1 Q5 rewrite (in Olly's words).
4. P1-2 Q10 NAS-loss line.
5. P1-6 gallery dates.

Then recount the words from the rendered PDF, re-run the checker on the unzipped ZIP, and look at every image again.
