> **What only this Skill does**
> - **Shows it was still at home, not just bought.** Each item gets a 12-month strip of photos taken at home ("seen at home in 11 of the last 12 months"). Photo positions are compared during the run and never saved.
> - **Room Recall.** After a fire, flood or burglary, it reads up to 6 everyday photos of that room from the year before and lists what was in it, including things you never listed. Nothing is added without your tick.
> - **Your policy's limits, before a loss.** Items over the single-item limit and not specified, valuables over the valuables limit, outbuilding and away-from-home limits, all quoted from your own policy with their clause.
> - **Renewal Watch.** It compares this year's policy with last year's and re-checks your inventory against the new limits.
> - **Proof dated before the loss.** Every proof file is fingerprinted when the inventory is saved, so the claim pack can say "unchanged since" that date.

## Inspiration

I build small web tools for a living. When I read the UGREEN brief, I wanted a job where the NAS's local AI does something a chat window can't: work through years of your own files without them leaving the house.

Insurance claims fit. After a break-in, the insurer asks two questions: can you prove you owned it, and what did it cost? Most households took that proof years ago, in phone photos, PDF receipts, order screenshots and bank statements. Nobody can find it that morning, items you can't prove get settled for less, and plenty of people only learn about their single-item limit when a claim gets cut.

So I built a Skill that sorts, dates and checks that proof before anything goes wrong, and packs it for the insurer when something does.

## What it does

**Still Home: Home Inventory Claim Pack** is a Skill for UGREEN AI NAS with two modes, built from photos, receipts, statements and policies already on the NAS. Nothing to type in.

**Before a loss** ("make a list of my valuables for insurance"):

- Matches photos of your valuables to receipts, order screenshots or bank statement lines. Photographed receipts are found by their text, whatever the file is called.
- Keeps **ownership proof** (photos, serial label) and **value proof** (receipt, order, or a statement line you confirm) apart, and gives a Proof Score: "If your home were emptied tonight, you could prove £12,584.92 for 10 of 12 items."
- Lists anything not photographed at home for over a year, so you can re-photograph it now.
- With your policy, flags what is over its limits, quoting the clause and never giving advice. On your yes, it drafts a specified-items list for you to send.
- Optionally leaves a "Receipts to file" smart album that should keep collecting till receipts (pending NAS validation).

**After a loss** ("we were burgled last night", "we've been flooded", "the fire took the living room"):

- Works with or without a saved inventory, and offers Room Recall for a lost room.
- **Theft:** confirms the time window, builds a camera timeline without identifying anyone, and makes a serial list for the police. **Flood or fire:** damage photos by session, "before" photos and emergency-cost receipts.
- Builds a dated Claim folder: a first-person claim letter with a schedule of loss, item blocks you can paste into an online claim form, a numbered evidence index (E01, E02…) and copies of the evidence, each re-checked against the inventory fingerprints. The insurer's claim deadline is given as a date.

Prices, serials and policy terms come only from your own files. Originals are copied, never moved or changed. Before each write it tells you how many approvals to expect, and nothing is written until you approve. It sends nothing to your insurer or anyone else.

## How I built it

The Skill is pure orchestration: one SKILL.md written to the Uliya Skill Development Standard, plus twelve Markdown references. It delegates to five registered experts (photo-agent, document-agent, file-agent, knowledge-agent and a read-only security-monitor-agent) using 33 actions across seven UGOS CLIs, each checked against the official capability catalog. Each delegation carries the real values from the step before. A run budget caps model calls, and Room Recall states its photo cap before any image check. Where the catalog doesn't document a behaviour (GPS field names, whether a smart album updates itself, snapshot files), the Skill has a stated fallback rather than an assumption. No face, identity or number-plate recognition is used.

The Skill uploads nothing. With the on-device model nothing leaves the NAS; with a cloud model, the images and documents it reads go to that provider, and the Skill says so. If the NAS itself is lost, only a copy kept elsewhere survives, so it asks you to email the inventory file to yourself.

## Challenges

- **Matching honestly.** A care-plan receipt must never match the TV, and a statement line counts only once you confirm it.
- **"At home" without storing where home is.** Positions are rounded, compared once, then discarded. Only "at home", "elsewhere" or "place not recorded" is kept.
- **Bearable approvals.** Each copy is its own platform approval, so the Skill announces the count first (12 for a slim burglary pack of 7 files) and keeps a running tally.
- **Writing for someone who has just been burgled.** Plain words, one question at a time, statuses shown as a symbol and a word (✓ Matched, ? Check, ✕ No value proof), never colour alone.

## Testing

Everything below comes from a fully synthetic library (invented shops and products) and a local auto-scorer. **Nothing has run on a NAS yet.**

- **Inventory:** 12 items, 10 matched to receipts (£12,584.92), Proof Score 83%. The laptop and camera (£4,598.00) are over the £1,500 single-item limit and not specified. 30 proof files fingerprinted.
- **Burglary:** 3 items, £6,458.99. Slim pack of 7 files with 12 approvals; all 7 files unchanged since the inventory.
- **Room Recall (fire, living room):** 4 photos checked. TV, console and guitar matched to the inventory; a soundbar and a stand mixer found that were never listed; nothing added without a tick.
- **Seen at home (timeline test library):** red bike 11 of 12 months; grey bike 0 of 12, so it goes on the re-photograph list.
- **Renewal Watch:** single-item limit £2,500 → £1,500, so the laptop and camera are now over it.
- Also covered: no-inventory burglary, flood, and an edited receipt flagged "changed since inventory".

All 11 perfect fixtures pass all 114 checks, and all 11 deliberately flawed fixtures are caught. The official checker returns static-pass with 0 errors and 0 warnings.

## What's next

If selected, I'll run the test plan (T1–T22) on an iDX6011 Pro on testing day. Pending NAS validation: OCR quality, GPS in photo metadata, scene search for rooms, vision on background objects, smart-album updates, the two-policy comparison, approval counts and snapshot export.

*Gallery images are illustrative mock-ups on synthetic data, not NAS screenshots.*
