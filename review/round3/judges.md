# Round 3 mock judging: "Home Inventory Claim Pack" (UGREEN Hackathon 2026 on AI NAS, Round 1)

Panel: Judge A (UGREEN product manager), Judge B (Uliya/UGOS platform engineer), Judge C (external AI/startup judge).
Materials judged: the proposal PDF `/workspace/work/ugreen/home-inventory-claim-pack-proposal.pdf` (byte-identical to `repo/proposal/home-inventory-claim-pack-proposal.pdf`; source `repo/proposal/answers.py`), the Skill `repo/skill/home-inventory-claim-pack/` (SKILL.md v1.1.0 + 5 references), the official kit `uliya-skill-kit/` (catalog 2.0.0), the public Devpost page (fetched 2026-10-30), and the rules (https://ugreenhackathon.devpost.com/rules).
No entry files were edited.

---

## 0. Pass/fail gate

**PASS.** It fits the theme and clearly proposes an AI NAS solution: a pure-Markdown orchestration Skill across five registered experts, using local photos, documents and camera events. The PDF answers all 10 questions. Measured word count is **488** (answers only, matching the PDF's footer). If a judge also counts the question headings, it is **532**. That is a small but real risk with only 12 words of margin. The ZIP-side rules hold: frontmatter has only `name` and `description` (437 chars, under 1,024); all references are linked from the root; there are no scripts; and the official checker `node scripts/check-skill.mjs` returns `static-pass` with 0 errors, 0 warnings and 0 info (re-run today).

---

## 1. Context that changes the scores: the idea is crowded

The project gallery is not published yet ("The hackathon managers haven't published this gallery yet"). Public Devpost project pages, though, show at least **11 entries with essentially the same concept**: photos + receipts + camera events → insurance claim pack on the NAS. Several of them also use SHA-256 fingerprints:

| Entry (devpost.com/software/…) | Tagline / differentiator seen on its page |
|---|---|
| `claimready-tfrdxo` ClaimReady | "sealed, insurer-ready claim pack"; an evidence matrix of ownership/value/**damage** proof; policy coverage check incl. **notification deadline with the date calculated** |
| `claim-ready-kc431p` Claim-Ready | **"Claim-Ready score"** (share of value fully proven + top 3 missing proofs); **re-verifies each file's SHA-256 against the one recorded at inventory time** |
| `claim-proof-pack` Claim Proof Pack | "hash-verified insurance proof dossier"; Proven/Weak/Missing matrix; **before vs after incident** separation; chain-of-custody framing |
| `hi-05awpv` Claim Evidence Pack | five claim types (burglary, deposit, "delivered" parcel…); reconciles against the other side's document; SHA-256 of original and copy |
| `incident-claim-pack` Incident Claim Pack | same five agents; snapshots *and* clips; serials from warranty docs |
| `insurance-claim-pack`, `claimready-home-inventory`, `homeproof-2n1rgy`, `home-inventory-keeper`, `claim-ready-t5keyv`, `homemaker` | home inventory / claim pack variants (`claimready-home-inventory` also finds receipt photos **by their OCR text** and fingerprints every evidence file) |

Implication: Round 1 judges will very likely read several of these side by side. The SHA-256 manifest, "never invents values" and "copy, never move" are now **baseline features, not differentiators**. Two strong rivals already have features this entry lacks: a pre-loss fingerprint that is re-verified at claim time, and a readiness score. The Innovation score below reflects this. (Caveat: I read the rival pages' public text only, not their PDFs or ZIPs.)

---

## 2. Judge B's verification of every CLI, action, parameter and agent against `data/capability-catalog.json`

All 7 CLIs map to the correct single agent: `ug-photo→photo-agent`, `ug-filesystem→file-agent`, `ug-filemgr→file-agent`, `file-workflow→file-agent`, `ug-document→document-agent`, `ug-knowledge→knowledge-agent`, `ug-surveillance→security-monitor-agent`. The evidence block uses the backticked `→` form the checker regex requires (check-lib.mjs line 560). The kit prose shows `->`, but the checker enforces `→`, so this is correct.

| Used in Skill | In catalog? | Notes / problems |
|---|---|---|
| ug-photo `health`, `object-albums`, `search-picture` (+`dir`), `search-classify`, `search-screen`, `meta`, `vision-vlm`, `vision-ocr`, `albums`, `create-album` | ✅ all exist | Step 1 says "**keyword picture search** for each category", but `search-picture` has **no `keyword` parameter**. Keyword search is `search-classify --category file-image-recognition --keyword` or `search-picture --ai-object-name`. Name the real one. `create-album` is `approval: workflow` ✅ handled. |
| file-workflow `get-user-dir` | ✅ | returns `fileId` + `path` ✅ |
| ug-filesystem `find` (pattern, max-depth), `stat`, `cat` (offset, length), `mkdir`, `cpmv` (type copy, overwrite false), `sha256sum` | ✅ all exist with those params | `mkdir`/`cpmv` are `gateway` ✅ declared. `mkdir` has `parents`, which the Skill does not use. It creates the parent and then 2 subfolders, so it triggers 3 approvals where `parents true` on the two leaf paths gives 2. |
| ug-filemgr `tag-get-by-name`, `tag-add`, `tag-add-file`, `tag-filter` | ✅ | `tag-add` takes **`tag-id`** (the catalog example passes the name as tag-id) and `tag-add-file` needs the real `tag-id`. Step 7 never says to **re-run tag-get-by-name after creating the tag** to get the id. `tag-add-file --path` is repeatable, so all paths can go in one call (fewer approvals). Approval is `conditional` ✅. |
| ug-document `extract` (schema receipt/invoice, max-files), `reconcile` (≤200), `qa`, `writing` | ✅ | `extract` max-files is **1..500** and `reconcile` 1..200, so the "200" batches are right for reconcile and conservative for extract. `extract` requires `query`, which is implied by the instruction text (OK). `writing` is **mixed + gateway** and returns `output_file`: the Skill correctly expects `waiting_approval` ✅. |
| ug-knowledge `save-text` (path, filename-hint) | ✅ | returns `verified=true`, `outputFile`, `contentBytes` exactly as the Skill asks ✅. `content-ref` exists for large content and is not used; a 12+ row table plus totals inside an instruction string is fine, but 100+ rows may not be. |
| ug-surveillance `cameras` (status 0–3), `event-timeline` (no camera-id/topic/identity-type/person-name, start/end/timezone, limit), `event-evidence` (purpose user_review, evidence-type snapshot, max-items 2) | ✅ all exist | (1) **"200-event timelines" is presented as a catalog limit in PDF Q7 and on Devpost. It is not one.** The catalog gives `limit` "integer>=0, default 10" with no maximum. 200 is the Skill's own choice, and a platform judge will flag the claim as inaccurate. (2) `cameras` also has `include-deleted`, which is the right flag for "unplugged/removed" cameras and is unused. (3) `event-evidence` offers `purpose=export_request`, `evidence-type=clip` and `ttl-sec`. The Skill uses only `user_review` snapshots and then tells the user in PDF Q10 and on Devpost that "footage needs manual export". A platform engineer will ask why the documented export purpose was not tried. (4) `event-id` is repeatable, so one call covers all confirmed events. |
| Not used but directly relevant | — | `search-picture --ocr-contains` / `search-screen --category ocr` to find **photographed receipts named IMG_xxxx.jpg** (Step 3 currently finds receipts by *file or folder name* only); `search-picture --start-time/--end-time` for **post-incident damage photos**; `ug-filesystem md5sum` (not needed); `ug-knowledge collect-evidence` (optional). |

**Nothing undocumented is invoked, and no agent name is wrong.** The problems are an inaccurate claim (200-event "catalog limit"), one ambiguous action ("keyword picture search"), one missing id round-trip (tag-add → tag-get-by-name), and unused documented parameters that would fix stated limitations (`export_request`, `ocr-contains`, `include-deleted`, `parents`).

---

## 3. Judge A: UGREEN product manager

Cares about: showing off AI NAS (local AI, storage, cameras, privacy), appeal to UGREEN customers globally, and a demo that looks good on test day.

| Criterion | Score | Justification (exact text cited) |
|---|---|---|
| User Value | **7** | The problem is real and well put: "insurers ask for proof of ownership and value… found late or never, and unproven items may be settled for less" (Q2). The Q4 output line is the best thing in the PDF. Points lost: (a) **flood/fire/accidental damage get no proof of damage**. Incident mode collects inventory proof and camera events, but never the after-the-incident photos the user takes of the damage, which is the first thing an insurer asks for in a flood. (b) Incident mode is approval-heavy: "each mkdir and each copy is its own gateway approval, so expect about two prompts per file" means ~20 prompts for an 8-file pack, under stress. (c) UK-locked: "Draft… in British English", the £ figures, and "For the UK, the offset is +00:00 in GMT (from 2026-10-25)". UGREEN sells worldwide. |
| Innovation & Differentiation | **5** | "fingerprints every claim file" (Q5) is also in ClaimReady, Claim Proof Pack, Claim Evidence Pack and others. Nothing here is unique to this entry at headline level. "Last photographed" date and refresh diffing are good but buried. |
| Technical Quality | **7** | Reads as disciplined: every write is approval-gated, copies never move, "never invents a… policy term". I can't judge parameter detail, but it looks like it will run. |
| AI NAS Fit & Validation | **7** | Uses all the things I want to show: on-device vision/OCR, document AI, photo albums, tags, cameras, local storage, privacy ("No data leaves the NAS"). Points lost: the camera part ends in "evidence references… time-limited playback links the user should export manually". **The NAS is the storage device, yet the Claim Pack contains no camera image.** Validation is concrete (T1–T9, thresholds), which I like. |
| **PDF first 30 s** | **6** | Clean title and a clear subtitle. Then 1.1 pages of uniform paragraphs, with no picture, no headline number and no NAS imagery. Page 2 is ~80% blank and could hold a figure (figures don't count as words). The strong hook on the Devpost thumbnail, **"Burgled at 1am. Claim pack ready by breakfast."**, is missing from the PDF. |

**Top weaknesses (A):** no damage-photo step; no camera imagery stored in the pack; approval fatigue in the demo flow; UK-only wording; no visual in the PDF.

**Changes that would raise A's scores most:**
- UV +1: add a damage step to Incident mode. `photo-agent` `search-picture --start-time [incident start] --end-time [now]` with `dir` = the user's photo folder; the user confirms the damage photos; they are copied to `Claim-…/damage/` and hashed.
- NAS Fit +1: Step 10 evidence first tries `purpose export_request`, `evidence-type snapshot` (and `clip` if the user agrees) with a documented `ttl-sec`. If the expert returns a NAS file path, copy and hash it into `Claim-…/camera/`; otherwise fall back to the reference and say so.
- UV +0.5: cut the approval count. Use `mkdir --parents true` for `photos` and `receipts` (2 prompts instead of 3), and say in the PDF that copies are approved per batch where the gateway allows it. Verify on test day whether `file-workflow batch-move` supports a copy `actionType` (unverified; do not claim it).
- First impression +2: add a one-line hook under the title and put screenshot 1 (draft inventory) on page 2.

---

## 4. Judge B: Uliya/UGOS platform engineer

Cares about: correct use of documented CLIs and agents, permissions, confirmations, failure handling, Standard compliance, and whether it runs on test day.

| Criterion | Score | Justification |
|---|---|---|
| User Value | **7** | Clear two-mode workflow and honest proof statuses ("matched, possible match, no proof found, not seen this run"). Receipt recall in a real home directory is weak (see Technical), so value outside the test fixture is uncertain. |
| Innovation & Differentiation | **5** | Good engineering, a familiar product. The refresh diff ("not seen this run", "new purchases to photograph") and the IMEI Luhn check are nice touches, not new functions. |
| Technical Quality | **7** | **Strengths:** checker static-pass 0/0/0; all 17 delegations use only `delegate --target` with the correct agents; every one of the five states is handled ("Never retry a write until the approval outcome is known", "Retry once only for read steps"); the DST split; all-status camera listing; copy with `overwrite false`; hashing original and copy; "Saved paths and SHA-256 values must come from a completed knowledge-agent or file-agent result". **Defects that cost points:** (1) the inaccurate "Catalog limits are respected (… 200-event timelines)" (PDF Q7, Devpost). (2) **Step 3 finds receipts by name**: "images whose file or folder names suggest receipt, invoice or order". Real photographed receipts are `IMG_4821.jpg`; `search-picture --ocr-contains` exists and is unused. T1 passes only because the user names `Documents/Receipts`. (3) **Runtime cost**: Step 1 allows "at most 40 photos per category" across ≥6 categories, and Step 2 runs `vision-vlm` **and** `vision-ocr` on *every* photo in every group. That is up to ~480 model calls in one delegation on a NAS, a real timeout risk on a single test day. (4) "Group shots that show the same object" and "Mark the sharpest" have no backing capability; they depend on the expert's VLM judgement, yet grouping drives the one-row-per-object rule and T1. (5) Step 7 misses the tag-id round-trip after `tag-add`. (6) Step 0/9 `find … max-depth 3` under home, while Step 8 allows saving to "[approved folder path]". An inventory saved elsewhere or deeper is invisible to the next run. Fix: always tag the saved inventory `insured-item` or save under a fixed `HomeInventory/` folder. (7) A hard-coded locale line: "For the UK, the offset is +00:00 in GMT (from 2026-10-25) and +01:00 in BST" looks fixture-tuned and is wrong for a March incident. (8) `event-timeline` with no `identity-type` may return **known-person names inside event summaries**. "Do not identify" is asked of the expert, but nothing tells the parent to strip names before writing `incident-timeline`. (9) Matching rule 1 needs "the same brand, or the same model". If the synthetic AI-generated photos show no legible logo, Step 2 returns "item type only" and **nothing can reach `matched`**, so T1 ("8 of 10 matched") is at risk. Serial-on-invoice matching is the obvious stronger rule and is missing. (10) Standard nit: the template headings are "Capability evidence / Expert orchestration"; the Skill uses "# Workflow". The checker accepts it, but a reviewer comparing to the template will notice. |
| AI NAS Fit & Validation | **7** | Validation is the best part: a synthetic library with decoys (grocery, pharmacy, laptop care plan), a duplicate, label close-ups, a staged incident, and pass thresholds (T1 "≥10 of 12… ≥8 of 10… no wrong match labelled matched"). It lacks a runtime budget test (time and number of approvals per mode) and any test for photographed receipts outside the named folder. |
| **PDF first 30 s** | **6** | **The PDF never names a single CLI or agent.** Q6 says "Photos: object and screenshot search, EXIF…" and Q7 says "delegating to five expert agents". Q6 asks "at which step", and the answer gives domains, not steps. I have to open the ZIP to verify anything. |

**Top weaknesses (B):** the inaccurate catalog claim; filename-only receipt discovery; an unbounded VLM/OCR workload; no CLI/agent identifiers in the PDF; UK hard-code; an unverified grouping/primary-photo dependency; the tag-id gap.

**Changes that would raise B's scores most:**
- Technical +1: replace Step 3's name heuristic with a two-path search. `file-agent find --type documents` in the scope, **plus** `photo-agent search-picture --ocr-contains` for "TOTAL", "VAT", "Receipt", "Invoice", "Order" (and `search-screen --category screen` for order screenshots). Union, dedupe by path, cap at 400.
- Technical +0.5: bound Step 2. Run `vision-vlm` on the **primary photo only**, and `vision-ocr` only on photos whose `search-picture --ocr-contains` hit "S/N|Serial|IMEI|Model" (label close-ups). Process one category per delegation and report progress.
- Technical +0.5: fix the claim text to "event queries use limit 200 and are split when full (no pagination in event-timeline)". Add `include-deleted true` to `cameras`. In Step 7 add "then run tag-get-by-name again and use the returned tag-id". Pass all paths in **one** `tag-add-file` call (`--path` is repeatable).
- Technical +0.5: replace the UK line with "derive the offset for each end of the window from the confirmed timezone; split if they differ". Draft the letter "in the user's language".
- Technical +0.25: add matching rule 0: "serial or IMEI on the receipt equals the confirmed OCR serial → matched". Add "strip any person names or face labels from event summaries before saving".
- First impression +2 / Technical +0.5: rewrite Q6 as a step→CLI→agent map (draft in §7).

---

## 5. Judge C: external AI/startup judge

Cares about: innovation, clarity of story, and whether it could take Most Creative.

| Criterion | Score | Justification |
|---|---|---|
| User Value | **7** | A great "moment of need" story. The output line "23 items found; 18 matched to receipts (£6,240)… 3 need proof" is concrete. **But the numbers don't add up:** 23 − 18 − 3 = 2 items unaccounted for. They also contradict the Devpost screenshot ("3 of 6 matched · £8,548") and the validation set (12 items, 10 receipted). A careful judge notices this in 30 seconds and it dents trust. |
| Innovation & Differentiation | **4** | Q5's moat is "fingerprints every claim file so insurers can verify nothing was altered". (a) This is overclaimed: hashing at claim time proves only that the copy equals the original *since the pack was built*, not that the receipt existed before the loss. (b) ≥5 rival entries say the same. No signature interaction, no surprise. **Not a Most Creative contender** in its current form. |
| Technical Quality | **7** | Careful, honest and testable; reads as a serious builder. |
| AI NAS Fit & Validation | **6** | "Private, on NAS" is the right instinct, but the PDF never says *why only a NAS can do this*: the photo library, receipts and cameras live on one always-on box, so proof can be fingerprinted **at the time it is created** and checked later without a cloud. That is the argument that wins this criterion, and it is not made. |
| **PDF first 30 s** | **6** | The title and tagline are good. The answers are dense and similar in rhythm, with no bolded key number and no "before/after" contrast. |

**Top weaknesses (C):** a crowded concept with no stated unique mechanism; the overclaimed integrity guarantee; inconsistent numbers; the NAS "why only here" argument is missing; the refresh loop ("keeps proof ready") is hidden in references.

**Changes that would raise C's scores most:**
- Innovation +2: make **pre-loss fingerprinting** the signature. In Inventory mode, run `sha256sum` on every confirmed proof file (photo and receipt) and store the hash plus date in the saved inventory. In Incident mode, re-hash each original and report "unchanged since 2026-03-14" or "changed since inventory". This turns the manifest into dated, local, cloud-free evidence the NAS is uniquely placed to hold. It is the real "insurers can verify" story, and it is what Claim-Ready already has, so without it the entry is behind.
- Innovation +1: a named interaction, the **"Burglary drill"**: "If your home were emptied tonight, you could prove £X of £Y; these 3 items would be settled at reduced value; save these 2 receipts to fix it." Use it as the Inventory mode summary line and the PDF Q4 headline. It uses only data the Skill already computes (totals of matched vs all items).
- UV/trust +0.5: make every number consistent across PDF Q4, screenshot 1 and validation.md.
- NAS Fit +1: one sentence in Q5/Q7: "Proof is fingerprinted on the NAS the day it is saved, not the day you claim, which a cloud chat tool or manual inventory app cannot do with your own originals."

---

## 6. Score summary

| Criterion (equal weight) | Judge A (PM) | Judge B (Platform) | Judge C (External) | Mean |
|---|---|---|---|---|
| User Value | 7 | 7 | 7 | **7.0** |
| Innovation & Differentiation | 5 | 5 | 4 | **4.7** |
| Technical Quality | 7 | 7 | 7 | **7.0** |
| AI NAS Fit & Validation | 7 | 7 | 6 | **6.7** |
| **Total /40** | 26 | 26 | 24 | **25.3 (6.3/10)** |
| PDF first-30-seconds | 6 | 6 | 6 | **6.0** |

**Predicted tier: inside the top 30, but only borderline (roughly 40–50% as it stands). Not top 5.** Execution quality is clearly above the median entry, and the validation plan is unusually concrete. The risk is that judges pick at most one or two of the ~11 insurance-claim-pack entries for the finalists, and on present text this one is not obviously the best of them (ClaimReady and Claim-Ready visibly offer more on policy deadlines, damage proof, readiness score and inventory-time hashes). With the P0 items below, a realistic target is **~29–31/40**: a likely finalist and the strongest of its cluster.

---

## 7. Consensus: prioritized improvements

Gains are expected changes in mean panel points (out of 40), not additive certainties.

### P0: do before submitting (biggest gain per hour)

1. **Pre-loss fingerprints, re-verified at claim time** (SKILL Steps 8, 9, 13; inventory-record.md; claim-pack-layout.md; PDF Q1/Q3/Q5; Devpost). Add a `SHA-256 at inventory` column plus the inventory date for each confirmed photo and receipt (file-agent `sha256sum` on each confirmed path after Step 6, read-only, no approval). In Step 13 compare the current original hash with the inventory hash, and add `unchanged since <date>` / `changed` / `not in inventory` to the manifest. Rewrite Q5: "…fingerprints each proof file when the inventory is saved, so after a loss it shows the receipt is unchanged since that date." Fix the overclaim "so insurers can verify nothing was altered". **+2.0** (Innovation +1.5, NAS Fit +0.5).
2. **Name the CLIs and agents in the PDF, step by step** (Q6 rewrite, ~44 words): *"Steps 1–2 ug-photo (photo-agent): object albums, OCR-text search, EXIF, vision-vlm, vision-ocr. Steps 3–5 ug-filesystem, ug-document (document-agent): receipt find, extract, reconcile, policy qa. Steps 7–8 ug-filemgr, ug-photo, ug-knowledge: tag, album, save. Step 10 ug-surveillance (security-monitor-agent): cameras, event-timeline, event-evidence. Step 13 ug-filesystem: mkdir, cpmv copy, sha256sum."* **+1.0** (Technical, first impression).
3. **Remove the inaccurate "200-event timelines" catalog claim** (PDF Q7, Devpost "How we built it"). Replace it with "200-file reconcile batches (catalog maximum); event queries capped at 200 and split when full". **+0.5** (Technical; avoids a credibility hit with Judge B).
4. **Make the numbers consistent**: Q4 vs screenshot 1 vs validation.md. Use the answer-key figures (12 items, 10 receipted, lens and bike without proof, 3 over £1,500). Replace "23 items… 18 matched (£6,240)… 3 need proof" with *"12 valuables found; 10 matched to receipts (£[answer-key total]); 3 above your £1,500 single-item limit (clause 4.2); 2 need proof: camera lens, bike."* Don't invent the total; take it from the key. **+0.5** (UV, trust).
5. **Receipt discovery by OCR text, not filename** (SKILL Step 3 + edge-cases + PDF Q3). Add a photo-agent search with `search-picture --ocr-contains` ("TOTAL", "VAT", "Receipt", "Invoice", "Order") plus `search-screen --category screen`, unioned with file-agent `find --type documents`. Add a validation case: "a photographed receipt named IMG_xxxx.jpg outside Documents/Receipts is found". **+1.0** (Technical +0.5, UV +0.5).
6. **Hook plus a figure in the PDF**: a subtitle line "Burgled at 1am. Claim pack ready by breakfast." and screenshot 1 (or a compact flow diagram) on the empty half of page 2. Images and captions are outside the 500-word count, but keep captions short to be safe. **+0.5–1.0** (first impression, UV).

### P1: strong gains, moderate effort

7. **"Burglary drill" summary** (Step 6 output + Q4 + Devpost): "If your home were emptied tonight you could prove £X of £Y; N items at risk; save these receipts to fix it." **+1.0** (Innovation, UV).
8. **Damage proof for flood/fire/accidental damage** (Incident mode, new step between 10 and 11): photo-agent `search-picture` with `start-time` = incident start, the user confirms the photos, which are copied to `damage/` and hashed. Add a policy `qa` line for the **claim notification deadline**, with its clause quoted. **+0.75** (UV).
9. **Camera evidence stored, not just linked**: try `event-evidence --purpose export_request` (snapshot; clip only with user consent) with an explicit `ttl-sec`. If a NAS path comes back, copy and hash it into `camera/`; otherwise fall back as now. Update Q10 to "evidence export depends on what event-evidence returns; verified on test day". **+0.5** (NAS Fit).
10. **Bound the model workload** (Steps 1–2): VLM on primary photos only; OCR only on OCR-hit label photos; one category per delegation; state an expected run time in validation.md and add a "T10 Budget" test: Inventory mode on 20 photos/15 receipts completes in ≤ N min with ≤ M approval prompts. **+0.5** (Technical).
11. **Locale-neutral**: delete the UK offset sentence; "in the user's language"; currency as printed (already the rule). **+0.25** (Technical, A's global appeal).
12. **Small correctness fixes**: re-resolve tag-id after `tag-add`; one `tag-add-file` call with repeatable `--path`; `cameras --include-deleted true`; `mkdir --parents true` for the two leaf folders; strip person names from event summaries before saving; serial/IMEI-on-invoice as matching rule 0; save the inventory under a fixed `HomeInventory/` folder or tag it so Step 0/9 always finds it; rename "# Workflow" to "# Expert orchestration". **+0.5** combined (Technical).

### P2: polish

13. Q10: add the technical risks judges look for. Photo AI indexing must be enabled; approval count per pack; VLM throughput on device; `writing` is gateway-approved and may save an output file. **+0.25**.
14. Word-count safety: get to ≤480 answer words so that counting headings is a smaller risk (headings plus answers are 532 today). Q9 (70 words) and Q3 (57) have the most slack. The P0 rewrites of Q1/Q5/Q6 add ~14 words, so trim ~25. **Risk reduction**.
15. Declaration line: drop "(revised)". Make the AI-tools wording consistent between PDF and disclosures.md (fine as is, just align). **+0**.
16. Devpost: change the tagline "tamper-evident" to "fingerprinted before any loss" once P0-1 exists; add a "What makes it different" section (pre-loss hashes, drill, refresh diff); update screenshot 1 so all serials are masked and labelled "OCR, please confirm" (the camera serial "4718263" is shown in full and unmarked, against the Skill's own rule); add timezone to screenshot 2's "01:12–01:47"; add a `damage/` and `camera/` folder to screenshot 2 if P1-8/9 land; add `uliya-skill-kit`, `ug-photo`, `ug-surveillance` to Built With. **+0.25** (Devpost isn't formally scored in Round 1, but judges may look).
17. Promote the refresh loop ("keeps the proof ready": "not seen this run", "new purchases to photograph") into PDF Q3 in one clause. It is a genuine differentiator now hidden in references. **+0.25**.

**Expected total if P0 + P1 land: ~+7 to +9 panel points → ~32–34/40.** That would be a likely finalist, the strongest of the insurance-claim cluster, and an outside chance at top 5. It is still unlikely to win Most Creative unless the drill and pre-loss fingerprint framing lands strongly in the video.

---

## 8. Files and sources

- Report: `/workspace/work/ugreen/review/round3/judges.md` (this file).
- Scratch (mine): `/workspace/work/judges-shots/` (Devpost screenshots s149/s150/s151, thumb), `/workspace/work/draft_qa.py` (word counts for the draft rewrites).
- Read, not modified: the entry PDF, `repo/proposal/answers.py`, `repo/proposal/devpost-about.md`, `repo/skill/home-inventory-claim-pack/**`, `uliya-skill-kit/**` (catalog 2.0.0; checker re-run → static-pass 0/0/0).
- Rival benchmark: public Devpost pages listed in §1. The page snapshots were already in `/workspace/work/ugreen/review/round3/raw/` (created by another process; I read them, I did not write there). Gallery: https://ugreenhackathon.devpost.com/project-gallery (unpublished as of 2026-10-30).
- Note: the gallery filter shows tracks "Automate Your Workflow / Understand Your Life / Unleash Your Creativity / Explore Your Imagination". These differ from the rules' track names, but "Automate Your Workflow" exists in both, so the entry's track label is fine.
