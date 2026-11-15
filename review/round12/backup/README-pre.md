# Still Home: Home Inventory Claim Pack

**Burgled or flooded? Prove what you owned, what it cost and that it was still at home.**

A Uliya Skill for UGREEN AI NAS (Skill name `home-inventory-claim-pack`), entered in the UGREEN Hackathon 2026 on AI NAS (track: Automate Your Workflow) by Olly McBride. Devpost: https://devpost.com/software/home-inventory-claim-pack

## Who it is for

Anyone whose phone photos, receipts and camera footage already back up to a UGREEN NAS. After a break-in, flood or fire, your insurer asks you to prove what you owned and what it cost. The proof is usually on the NAS already, spread across thousands of photos and files. This Skill finds it, keeps it ready, and packs it for your insurer when you need it.

## What it does

**Before anything happens** ("make a list of my valuables for insurance"):

- Finds photos of your valuables and the receipts, order screenshots and bank statement lines that go with them. Photographed receipts are found by their text, whatever the file is called.
- Shows two kinds of proof for each item: **ownership** (photos at home, serial label) and **value** (receipt, order, or a statement line you confirm).
- Fingerprints every proof file on the day you save the inventory, and asks you to email the saved inventory to yourself. If you ever claim, each file is checked against the fingerprint taken that day.
- Gives you a **Proof Score** and the three quickest ways to raise it, for example "If your home were emptied tonight, you could prove £12,584.92 for 10 of 12 items."
- Builds a **Possession Timeline** for each item: the months in the last year it was photographed **at home** (for example "seen at home in 11 of the last 12 months"). It uses the photo's place where the camera recorded one, asks you once which place is home, and stores only "at home", "elsewhere" or "place not recorded", never a location. Items not photographed at home for over a year go on a re-photograph list.
- **Renewal Watch** compares this year's policy with last year's and tells you what the changes mean for the things you own, for example "your single-item limit fell from £2,500 to £1,500; your laptop and camera are now over it".
- If you give it your policy, quotes its limits back to you: items above the single-item limit that aren't specified, valuables above the valuables limit, outbuilding and away-from-home limits, the excess, the claim deadline, the documents your insurer asks for, and how your receipted total compares with your sum insured. It quotes; it doesn't advise. It can draft a list asking your insurer to add high-value items as specified items, for you to send.

**After a loss** ("we were burgled last night" or "we've been flooded"):

- Works even if you never saved an inventory. It searches for just the items you name.
- **Room Recall**: lost a whole room? It reads the last year of ordinary photos of that room (a birthday on the sofa, the dog by the TV) and lists what it can see, marking each thing as on your inventory, seen in your photos but not on your inventory, or unsure. Nothing is added until you tick it. After a burglary it compares before and after photos and asks you to tick what was taken.
- Theft: confirms the time window, lists cameras for every status the NAS reports (including offline and deleted ones), builds a timeline without identifying anyone, asks for the crime reference, and makes a serial list for the police.
- Flood or fire: finds the damage photos you took by date, "before" photos, and receipts for emergency costs such as drying or a hotel. No camera section.
- Builds a dated Claim folder: a claim letter with a summary box and a schedule of loss, item blocks you can paste into an online claim form, a numbered evidence index, and copies of the evidence, each checked against its original.

It never invents a price, a serial or a policy term, never moves or changes your originals, and asks before every change. The Skill itself uploads nothing; if your NAS assistant is set to use a cloud model, the content it reads goes to that provider (see `references/disclosures.md`).

## How to use it

1. Install the Skill ZIP from `dist/` through the UGOS Skill tools.
2. Make sure photo AI indexing is on and has finished.
3. Say "make a list of my valuables for insurance". Answer the opening question, confirm which place is home, check the draft ("all ok"), and approve the save. Email the saved inventory file to yourself, so a dated copy survives if the NAS itself is stolen or burnt.
4. Ask "update my home inventory" every few months, and the week before your policy renews. Say "compare my new policy with last year's" when renewal documents arrive.
5. If something happens, say "we were burgled last night" or "we've been flooded" and follow the prompts.

## Repository contents

| Path | What it is |
|---|---|
| `skill/home-inventory-claim-pack/` | Skill source: `SKILL.md` (v2.3.0) and 12 references |
| `dist/home-inventory-claim-pack.zip` | Upload-ready Skill package (official checker: static-pass, 0 errors, 0 warnings, 0 info) |
| `round2/test-plan.md` | Test plan: two core tests and one edge case for the proposal, plus the full list T1–T22 |
| `round2/synthetic-library/generate.py` | Synthetic receipts, bank statement, this year's and last year's sample policies, extra-cost receipts, an edited receipt, and the answer key |
| `round2/synthetic-library/make_photos.py` | 20 item photos (near-duplicates, serial labels, EXIF dates, a stand-in home position), 10 everyday photos of the laptop at home (11 of 12 months, none in April 2026), 3 flood damage photos, 8 Room Recall scenes (the T14 study before and after the T9 burglary: laptop and console gone, TV still there) and the 54-photo Timeline folder, from `photos-base/` |
| `round2/synthetic-library/make_fixtures.py` | Perfect and flawed outputs with real fingerprints (inventories, specified-items list, claim packs, Room Recall, timeline, renewal), and `headline-numbers.json` |
| `round2/synthetic-library/score.py` | Scores every output type against the answer key (`score.py all` runs every fixture) |
| `round2/synthetic-library/headline-numbers.json` | The one set of numbers used in the proposal, images and video |
| `round2/synthetic-library/score-results.txt` | Latest scorer run on all fixtures |
| `round2/test-day/run-sheet.md` | Hour-by-hour testing-day plan |
| `round2/demo-video-script.md` | Demo video script |
| `proposal/`, `images/` | Round 1 proposal PDF and Devpost images |
| `proposal/answers_v2.py`, `proposal/mkpdf_v2.py`, `images/mkimg_v3.py` | Scripts that built the PDF (`answers-v2.txt` is its text and word count) and the images. Older build scripts were removed. |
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
