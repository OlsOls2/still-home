# Round 3 fix log: rejudge.md fixes applied to v2 (30 Oct 2026)

Source: `review/round3/rejudge.md`. Devpost not touched. Backups of the pre-fix files are in `review/round3/backup/` (skill-before-fixes/, mkimg_v2.before.py, about.before.md, tagline.before.txt).

## Results
- Ten answers: **490 words** (entry counter, recounted from the rendered PDF as well as from the source; target ≤495). Strict counter, which splits hyphens and slashes: 530. Q6's CLI and agent identifiers make up most of the gap.
- PDF: 2 pages, A4. Footer note now reads "Word count of the ten substantive responses: 490 (limit 500)".
- Checker: `static-pass`, 0 errors / 0 warnings / 0 info. Run on `repo/skill/home-inventory-claim-pack` and on the unzipped ZIP.
- ZIPs: `home-inventory-claim-pack.zip`, `repo/dist/` and `out/` are identical (md5 118efcba…f5ac) and keep the same layout: `home-inventory-claim-pack/SKILL.md` plus 10 references, 13 entries. The mirror `home-inventory-claim-pack/` is identical to the repo copy (`diff -r` is clean).
- Scorer (`score.py all`): unchanged. Every perfect fixture passes and every flawed one fails. The Skill changes don't alter any saved-file output, so no fixtures were rebuilt.
- Numbers check: every £, GBP and % value in the PDF, About, tagline, image generator, README, video script and Skill appears in headline-numbers.json or expected.json, so none fall outside the key. There are no dates outside 22–30 Oct in the PDF, About or images, and no "unplug", "Your proof is already", "BST", "495 (limit" or "Round 1 submission" left anywhere.

## P0
- P0-1: changelog 1.0.0 now reads "First working draft, October 2026, written during the Hackathon."
- P0-2: Q6 rows changed:
  - 3–5 now reads `ug-photo → photo-agent; ug-document → document-agent | search-picture (ocr-contains), extract, reconcile, qa`
  - 8 adds `→ file-agent` and `→ knowledge-agent`
  - 14–15 adds `→ file-agent`

## P1
- P1-1: Q5 replaced with the rejudge text. It now leads with the last-photographed date and the policy-limits check, with fingerprints as supporting proof.
- P1-2: Q10 replaced with the rejudge text, which adds camera status values and the NAS stolen or burnt line. I dropped "One approval per copied file." for word budget, as the rejudge allowed.
- P1-3: Q8 now has three lines: ✓ Implemented (21 of 21 checks), ✕ Not yet implemented: nothing in this proposal, and ○ Pending NAS validation.
- P1-4: the "495 (limit 500)" total note is removed. The build's word-count guard now checks the ten answers only.
- P1-5: About's fingerprint wording is fixed, and the off-NAS email advice is added. The Skill implements the fingerprint as follows:
  - Step 8 runs `sha256sum` on the saved inventory file. It's read-only, so it adds no prompt.
  - The "Inventory saved" template shows the full inventory fingerprint and asks the user to email it to themselves and keep a printed or USB copy away from home. The template says the Skill can't send email or write off the NAS, because no catalog action does either.
  - Step 9 returns the inventory's SHA-256 and asks once (optional) for the code the user kept. The cover summary gains an "Inventory:" line. Edge cases, the capability map (new fallback row; sha256sum now listed under Steps 8 and 9), validation T6 and the changelog are updated to match.
- P1-6: gallery dates:
  - inventory 2026-10-23
  - claim folder and prepared date 2026-10-29
  - "unchanged since 2026-10-23"
  - incident 18:00–08:00 GMT
- P1-7: the Step 1 fallback now uses the rejudge sentence plus two delegates: file-agent `find type image` (limit 300), then photo-agent `meta` on those paths only. The edge-cases line and a capability-map row match it.
- P1-8: the unplugged-cameras claim is softened in About, README, SKILL Step 12a, edge-cases and incident-paths.

## P2
1. Gallery-3 picker now reads "Reply “2, 4, 7”".
2. Gallery-1 status reads "✕ No proof".
3. £12,584.92 is used in About and in the gallery-1 drill.
4. Gallery-2 cover summary reads "Burglary · 18:00–08:00 GMT".
5. Gallery-2 exhibits are renumbered in block order: watch E01–E02, laptop E03–E05, console E06–E07. The fingerprint label is now E05, still the real r01 SHA-256. The fixture's own numbering (laptop first) is unchanged.
6. PDF tiles:
   - "above the single-item limit, not specified"
   - the checker tile is swapped for "1 item, last photographed over a year ago"
   - the checker result stays in Q8
   - Figure 1's Inventory box now reads "match, last photo, limits"
7. The AI disclosure now names the "synthetic test photos" and the Pillow script that draws the mock-ups.
8. The licence line gives sources: reportlab.com, python-pillow.org and dejavu-fonts.github.io.
9. Step 14 announces "Your NAS may ask once to save a draft of the letter."
10. The two incident templates now say "I won't send anything to your insurer or anyone else". The SKILL finish line is updated to match.
11. The person-visible note is added to the Step 2 and Step 10 VLM prompts. Step 13 and claim-pack-layout leave those photos out unless the user adds them. The disclosures and scope lines now say "no face, identity or number-plate recognition".
12. built-with.txt no longer lists python, reportlab or pillow.
13. Voice:
   - New tagline, PDF header line and thumbnail line: "Prove what you owned, what it cost and that it was still at home." SKILL Goal no longer opens with the old line.
   - About: the aphorism and the "It never…" triplet are removed, and the bold coined terms are cut to Proof Score and proof baseline. Its "What makes it different" section now leads with the rare ideas and adds the NAS-loss answer.
   - **Not done: the personal Inspiration sentence.** Only Olly can write it.
14. Q7 now reads "No face recognition; with a cloud model, images go to that provider." This replaces the inaccurate "on-device, nothing leaves the NAS".
15. Visual:
   - gallery-3: the "Approve" heading is smaller, with clearance from the border. Quote text is centred vertically in uniform boxes.
   - thumbnail: a 5th row "Still at home" fills the card's dead space.
   - PDF page 1: the space at the bottom is filled by the longer Q5.

## Also synced
- `repo/README.md` (tagline, fingerprint, cameras, keep-off-NAS step) and `repo/round2/demo-video-script.md` (closing-card tagline)
- `out/` PDF and ZIP, `repo/images/` PNGs and mkimg_v2.py, `repo/proposal/devpost-about.md` = `out/about.md`
- `home-inventory-claim-pack-repo.zip` rebuilt with the same file list as before
