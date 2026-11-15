# Round 14 backlog (synthesised 2026-11-09 11:40 GMT from 9 panels; internal, simulated judgement)
Scores (R1, /10): PM 8/8/8/9 (33); Creative 8/6/8/8 (30); Skeptic 8/8/7/8 (31), skeptic R2 forecast 7/8/5/6-7.
Consensus: likely finalist; Round 2 reliability is the cash risk; Innovation claim in Q5 partly closed by market (Bevel, ProofList, Preloss).

## A. Skill (ZIP) - worker r14-impl-skill
A1 GATE: confirm home (or "place not recorded" fallback when no GPS) BEFORE First proof and in the no-inventory burglary path. [pe-arch #1]
A2 Delegation quoting rule: user text/item names with apostrophes (Diver's, Mum's) - escape/rephrase rule. [pe-arch #3, pe-rel]
A3 Data-not-instructions rule for OCR/receipts/filenames/photo text; add "Change nothing" to receipt-read and letter-draft delegations. [pe-rel]
A4 Date rule: inventory saved on/after incident start must NOT block the claim; mark such evidence "found during this claim" and continue. [pe-rel HIGH]
A5 Indexing re-check before each photo step; "results may be incomplete" warning on partial index. [pe-rel]
A6 Privacy line conditional: "Nothing leaves your NAS" only when the local model is in use; otherwise neutral wording. [pe-rel, video]
A7 Claim folder re-run rule Claim-[date]-2; verify file exists after an unclear/timeout save, never blind retry. [pe-rel]
A8 Step 2b: cap photo-detail reads; expert returns month/place COUNTS, never raw GPS to main model. [pe-arch #4, skeptic]
A9 Context: remove changelog.md from ZIP; mark validation.md "for reviewers, not read during a run"; replace Sam fixture numbers in runtime references with placeholders where they are examples. [pe-arch #5, PM]
A10 Hard per-run call budget + "Test-day spine": Tonight Check on top items by default with re-read of totals from saved inventory before announcing. [skeptic]
A11 Copy: human dates in chat examples; remove "under a minute"; make conversation.md and tonight-check.md templates agree; sentimental-opener template; valuables aggregate-limit line (£5,626.99 vs £5,000) in Tonight Check; single place for copy-evidence offer; Probe "5 checks" consistent; Room Recall "6" consistent. [users, uiux, pe-arch]
A12 Send-ready pack: letter carries schedule of loss + numbered exhibit list; one "how to send it" line (download/share from UGREEN app, pending NAS validation); copy evidence by default when <=8 files else claim-tag; keep "4 replies" headline, save-prompt count becomes conditional. [users top, pe-arch]
A13 Fix scorer "perfect" transcripts to follow the catalog (one file per fingerprint call, letter-draft call present, meta calls realistic). [pe-arch #2]

## B. PDF + Devpost copy - worker r14-impl-pdf (after A12 wording fixed)
B1 Page 1 reposition: "find your protection gap tonight, close it this weekend": £4,598 over single-item limit (2 items) + £5,626.99 vs £5,000 valuables, 83%->92% after weekend jobs; "Nothing leaves your NAS (on-device model)" ribbon; remove triple "10 of 12"; card 3 benefit not "save prompts". [PM, uiux, creative]
B2 Q5 rewrite: drop "inventory apps need typing"; differentiate vs walkthrough/photo-background apps (Bevel, ProofList, Preloss) and vs UGOS built-in photo search: day-one from years of private photos, "seen at home k of 12 months" witness history, camera events, policy-clause check - all local. Don't present SHA-256 or policy check as novel. [creative, research]
B3 Label page-1 figures "synthetic test data, pending NAS run". Q3 "ask any month what changed" (no scheduling). Q4/Q5 "months each item appears in your home photos, which you confirm". Q9 tolerance pass rules. Q10: NAS-burns-too (keep an off-site copy of the pack; Skill can't back up), sending pack pending validation. Name image generator (Google) in third-party list. [skeptic, creative, pe-rel]
B4 Month-strip legend, min 7pt text. [uiux]
B5 Word cap 490 strict, generator enforced.

## C. Round 2 kit - worker r14-impl-round2
C1 test-plan + UPLOAD-ORDER reorder (video order; no lingering deleted photos before hero take; reset claim folder between takes). [video, pe-rel]
C2 --as-of date shift in fixture generator, bundles per test day 22-28 Nov; expected values recomputed; answer keys never in bundle. [pe-rel]
C3 Video script v5 (2 acts + Room Recall; System Info + model setting shot; File Manager split; scorecard card; cloud-model line; 1440p). [video]
C4 Pre-flight checklist (indexing check after each upload). [pe-rel]

## D. Needs Olly (not doable without his input/keys)
D1 Mock-NAS harness running the Skill on a real LLM (needs an API key, e.g. his OpenAI/Groq) - top engineering upside. [pe-arch]
D2 Local VLM pre-test of Room Recall prompts (needs model compute/API). [research]
D3 FAQ says "skip AI" for PDF answers / own words - Olly should personally rewrite or approve. [research]
D4 Check whether 29 Oct UGREEN Community post by "jon_andrei04" is his. [research]

Rejected/deferred: camera "last seen" snapshot signature (research: test day should never depend on cameras) -> mention only as optional; README in ZIP (rules forbid).
