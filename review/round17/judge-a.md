# Judge A, council round 17: Still Home v3.2.0

Read: the rules extract, snapshot skill/ (17 files), round2-docs/, the Round 1 PDF. Nothing has run on a NAS, so this judges the design and the plan.

## Gates
- **Uliya package: pass (checked).** The ZIP matches skill/ (sha256 158e5f5f…1457). It holds 17 .md files, about 250 KB unzipped, largest 33.6 KB. The name is valid, the description is 962 of 1,024 characters, and all 16 references are linked. There are no scripts, manifests or credentials. Disclosures are present.
- **Round 1 delivery: one visible change.** The proposal promised a burglary pack in "4 replies + 4 save prompts (5 with letter)". v3.2.0 shows **11 save prompts** (7 are evidence copies), or 4 with "links only". The first save is 6 prompts. If nothing explains this, a judge will read it as a regression.
- **Credibility risk: high.** Every action and argument form and every prompt count is "pending NAS validation": search-picture ai-object-name, meta positions, vision-vlm/ocr, extract schema receipt, reconcile, content-ref. The probe and fallbacks are honest about this, but the design rests entirely on them.
- **Stale docs.** The video script says the test day falls "between 22 and 28 Nov", but the rules say 28 Nov to 4 Dec. The example D is 24 Nov. Re-verify the --as-of counts for a December D. Internal review paths must not reach judges.
- **Overclaims: essentially none.** This is a strength:
  - the on-device privacy line is conditional
  - SHA-256 is "unchanged since", never proof
  - policy terms are quoted, never advised on
  - no face or plate recognition
  - GPS stays inside the photo expert

  The one soft word is "send-ready". Say "ready for you to send".

## Scores
| Criterion | Score | Confidence |
|---|---|---|
| User Value | **8** | Medium-high |
| Innovation & Differentiation | **7** | Medium |
| Technical Quality | **6** | Low |
| AI NAS Fit & Validation | **8** | Medium |

**User Value 8.** "If your home burned tonight, what could you prove?" is a sharp, emotional problem. The result is concrete: a provable £ value, items over the limit, three weekend jobs, and a claim pack. The first proof before any save delivers value in one item. Real libraries have stripped or shared GPS and few PDF receipts. The thin-library tests (T40–T42) address this, but they are optional on the day.

**Innovation 7.** Home inventory is a crowded category. The new part is that nothing is typed. "Seen at home 11 of 12 months", from GPS cells plus vision same-object checks, is a possession timeline I haven't seen elsewhere. Room Recall surfacing "2 you never listed" is the creative hook. Most Creative needs those two shown as real results, not as narration.

**Technical Quality 6.** The engineering discipline is unusual: caps, partial results instead of estimates, save checks, injection handling (T31), no dead end at E1. That discipline is also the risk. The orchestrator gets about 43 KB of dense instructions per run, with bracket filling and `'"'"'` escaping. A full sweep allows 30 delegations and 60 vision calls, plausibly 20–40 minutes on a local model, and no timing is stated anywhere. Without NAS evidence I can't go higher.

**AI NAS Fit 8.** It uses the photos, documents and camera events already on the box. It adds local vision and indexing, fingerprints on the originals, approved writes, and a genuine privacy case for the on-device model. Five experts are each used where they fit. The irony that the NAS burns too is answered only by an off-NAS copy reminder.

## Top 3 or Most Creative if
- The first proof lands within minutes on camera, with timestamps labelled honestly. The sequence is System Info for the iDX6011 Pro, then the laptop strip, then the receipt and limit line, then the Tonight Check.
- The burglary pack is opened in File Manager, showing "7 of 7 unchanged since".
- The Room Recall hook appears as a real result.
- Every on-screen number matches what a judge reproduces with the quick-start prompts.

## Dismissed if
- The probe or the first photo search fails.
- There are 11+ save prompts with no stated reason.
- The sweep stalls past about 15 minutes.
- The video numbers can't be reproduced, or any frame looks staged.
- Three acts and 312 words get crammed into 2:45, so no result holds long enough to believe.

## Single highest-upside change
**Treat the testing day as validation, and ship v3.2.1 before the 6 Dec deadline.**
1. Log the real probe results, the working action forms, the timings and the save-prompt pattern in the first hour.
2. Make the confirmed forms the defaults in SKILL.md and capability-map.md, and cut what failed.
3. Replace "pending NAS validation" with measured lines in validation.md, quick-start.md and the video, for example "first proof: N delegations, M min, iDX6011 Pro, local model".

Nothing else turns Technical Quality from a promise into evidence.

Runner-up: restore the Round 1 promise of 4 burglary save prompts. Make the evidence copies opt-in, or use one claim tag, so the judge's tap count matches the proposal.
