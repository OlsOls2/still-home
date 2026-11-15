# Still Home: Room Recall and Claim Proof on your NAS

**If your home burned tonight, what could you prove?**

Still Home answers from the photos and receipts already on your NAS, recalls what was in each room, and builds the claim pack.

A Uliya Skill for UGREEN AI NAS (Skill folder and name `home-inventory-claim-pack`, display name "Still Home", v3.0.0), entered in the UGREEN Hackathon 2026 on AI NAS by Olly McBride. Devpost: https://devpost.com/software/home-inventory-claim-pack

Nothing here has run on a NAS yet. Everything that runs on a NAS is **pending NAS validation**; the numbers below come from a fully synthetic library and a local scorer.

## Who it is for

Owners and renters, in the UK and the US (£ or $, "excess" or "deductible", "contents" or "personal property"), whose phone photos, receipts and camera footage already back up to a UGREEN NAS. The examples use the synthetic household of "Sam".

## What it does, in order of value

1. **Tonight Check** (day one, nothing has to go wrong). The first question is "What's the one thing you'd hate most to lose?". Still Home finds it and shows a first proof before any save: for Sam's laptop, seen at home 11 of 12 months (no April photo, last at home 2026-10-18), receipt £2,199.00, over the £1,500 single-item limit (clause 4.2) and not specified. Then the full sweep: "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items.", 2 items over the single-item limit and not specified (£4,598; the wristwatch is already specified), 3 things to do this weekend, and a Proof Score (83%).
2. **Room Recall** (after a fire, flood or burglary; no inventory needed, though photo AI indexing must be on). Still Home walks through the lost rooms one at a time using everyday photos and ends with a total: "Across 1 room: 3 items on your list, 2 you never listed (Soundbar, Stand mixer), 1 unsure." Nothing is added without your tick. It works with no saved inventory.
3. **Claim pack** (the safety net). The burglary fast lane takes 4 replies (what happened and when; confirm the items; crime reference or "later"; "yes, save") and 4 save prompts (5 if the NAS also asks to save the letter draft) to a Quick pack: a claim letter, an evidence index and an incident record. Room Recall, the policy check and camera events are offered after the pack.

Supporting features: policy limits quoted with clauses (never advice), **Renewal Watch** (this year's policy against last year's), **Proof Check** ("What changed since my last check?", deltas only), and optional home labels so one NAS can hold several homes. A renter's move-in and move-out condition record is planned and not built.

It never invents a price, a serial or a policy term, never moves or changes your originals, and shows a save prompt before every change. A file fingerprint (SHA-256) shows that a file hasn't changed since the inventory date; it is not proof to an insurer on its own. Keep a copy off the NAS (USB or cloud) so it survives a fire; Still Home reminds you after each save. It uses the NAS assistant's selected model; a local model keeps photos on the NAS. The Skill itself uploads nothing (see `references/disclosures.md`).

## How it works

`SKILL.md` (under 3,000 words) orchestrates five registered UGOS agents: photo-agent, document-agent, file-agent, knowledge-agent and a read-only security-monitor-agent. On the first run a **Probe** makes five read-only checks of what the NAS supports (photo-search value format, GPS field names, scene search, save-prompt granularity, receipt text search) and records a fallback for each in the inventory's `capabilities` section; the user sees one line, "Checked what this NAS supports (5 checks)." Every action is checked against the official capability catalog (2.0.0; 33 actions in 7 CLIs, no new action in v3.0.0), and the official checker reports static-pass, 0 errors, 0 warnings, 0 info.

Folders: an unlabelled home keeps its inventories in `[home folder]/HomeInventory` and its claims in `HomeInventory/Claims/Claim-YYYY-MM-DD` (named by the incident start). A labelled home uses `Still Home/[label]/` and `Still Home/[label]/Claims`.

## How to use it

1. Install the Skill ZIP from `dist/` through the UGOS Skill tools.
2. Make sure photo AI indexing is on and has finished.
3. Say "What can Still Home do?" or "if my home burned tonight, what could I prove?". Name the one thing you'd hate most to lose, then let it check everything else. Say "skip policy" if you don't want your policy quoted.
4. Come back with "What changed since my last check?", and "compare my new policy with last year's" at renewal.
5. If something happens, say "we were burgled last night", "we've been flooded" or "the fire took the living room, what was in it".

## Testing

On the synthetic library, `score.py all` scores 38 fixtures: 19 of 19 perfect fixtures pass and 19 of 19 flawed fixtures are caught (384 checks, 192 on perfect fixtures). The 14 v3.0.0 fixtures are chat transcripts (Tonight Check, first proof, Room Recall walk-through, burglary fast lane with and without the letter-draft prompt, Proof Check, probe); a real test-day chat pasted in the same tagged format can be scored with `score.py transcript`. The testing-day plan is T1 to T30 in `references/validation.md` and `round2/test-plan.md`; the proposal's two core tests and one edge case are Core 1 Tonight Check (T23–T25), Core 2 burglary fast lane (T9, T27) and Edge, fire with no inventory (T30).

## Repository contents

| Path | What it is |
|---|---|
| `skill/home-inventory-claim-pack/` | Skill source: `SKILL.md` (v3.0.0) and 15 references |
| `dist/home-inventory-claim-pack.zip` | Upload-ready Skill package (official checker: static-pass, 0 errors, 0 warnings, 0 info) |
| `round2/test-plan.md` | Test plan: the three core tests in the proposal (Tonight Check, Room Recall walk-through, burglary fast lane), plus the full list |
| `round2/synthetic-library/generate.py` | Synthetic receipts, bank statement, this year's and last year's sample policies, extra-cost receipts, an edited receipt, and the answer key |
| `round2/synthetic-library/make_photos.py` | Item photos, everyday photos of the laptop at home, flood damage photos, Room Recall scenes and the 54-photo Timeline folder, from `photos-base/` |
| `round2/synthetic-library/make_fixtures.py` | Perfect and flawed outputs with real fingerprints (inventories, claim packs, Room Recall, timeline, renewal, v3.0.0 chat transcripts) and `headline-numbers.json` |
| `round2/synthetic-library/score.py` | Scores every output type against the answer key (`score.py all` runs every fixture) |
| `round2/synthetic-library/headline-numbers.json` | The one set of numbers used in the proposal, images and video |
| `round2/synthetic-library/score-results.txt` | Latest scorer run on all fixtures |
| `round2/test-day/run-sheet.md` | Hour-by-hour testing-day plan |
| `round2/demo-video-script.md` | Demo video script |
| `proposal/` | Round 1 proposal PDF, its generator (`answers_v2.py`, `mkpdf_v2.py`, `wc_v2.py`; `answers-v2.txt` is its text and word count) and the Devpost About text |
| `images/` | Devpost thumbnail and gallery (`gallery-1-tonight-check.png`, `gallery-2-room-recall.png`, `gallery-3-burglary-fast-lane.png`, `gallery-4-seen-at-home-renewal.png`) with `captions.txt`. Illustrative mock-ups on synthetic data, rendered from HTML (renderer not included). |
| `LICENSE` | MIT licence |

## Rebuild

Run the three generators before `score.py`; it reads `out/` files they create, so `score.py all` on a fresh copy fails on its own.

```text
cd round2/synthetic-library
python3 generate.py && python3 make_photos.py && python3 make_fixtures.py   # needs reportlab and pillow
python3 score.py all

cd ../../skill && zip -r -X ../dist/home-inventory-claim-pack.zip home-inventory-claim-pack
```

The official checker is run from the folder that holds both the Uliya Skill kit and this repo: `node uliya-skill-kit/scripts/check-skill.mjs repo/skill/home-inventory-claim-pack`. The kit is not redistributed here. The Skill package contains only `SKILL.md` and `references/`, as the checker requires; this README stays outside it.

All test data is synthetic: invented shops and products, no real people (one generated room scene shows an adult from behind, to test that photos with people stay out of the pack), no real receipts. Photo positions use two public places as stand-ins. Built with help from Hark (an AI assistant) under the entrant's direction; see the Skill's disclosures.

Licence: MIT (see `LICENSE`).
