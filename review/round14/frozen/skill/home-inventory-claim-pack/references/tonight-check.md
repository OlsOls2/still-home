# First proof, Tonight Check and Proof Check

Still Home is useful on day one, with no disaster: it answers **"If your home burned tonight, what could you prove?"** This file holds the three non-incident moments, in the order a user meets them:

1. **First proof**: one item, before any save.
2. **Tonight Check**: the headline result of the full sweep (formerly the "burglary drill").
3. **Proof Check**: the monthly "what changed since my last check?".

All three are reads until the user approves a save. Timing and scheduling are **pending NAS validation**. The examples use the synthetic "Sam" library and its numbers from `round2/synthetic-library/headline-numbers.json`; none comes from a real NAS. UK wording and £ are shown; US users get $ and the US wording set in [conversation.md](conversation.md) (for example "deductible" for "excess", "scheduled items" for "specified items").

## 1. First proof (before any save)

After the probe line ([probe.md](probe.md)) and the start message, the first question is:

> What's the one thing you'd hate most to lose?

The Skill then runs, for that one item only, the same reads as the targeted proof search (photos by object word, `meta`, one vision check on the newest photo, the Step 2b seen-at-home search over the last 12 months with its own vision checks, at most 4, receipts by their text and by file name, then `extract`), and, if a document named like a policy was found and the user says yes to it, the policy questions on the single-item limit and specified items only ([policy-check.md](policy-check.md)). No other vision call, no fingerprint, no write.

It shows three things:

1. **Seen at home**: the month strip and its words ([possession-timeline.md](possession-timeline.md)).
2. **The receipt**: amount exactly as printed, file name, purchase date.
3. **The limit check**: only when a policy was read; quote-only, with the clause.

Then it offers the full sweep.

Fixture (Sam's 14-inch laptop, synthetic clock 2026-10-23, window 2025-11 to 2026-10):

> **14-inch laptop**
> Seen at home in 11 of the last 12 months. No photo in April 2026. Last at home 2026-10-18.
> Receipt: £2,199.00 ([receipt file name], [purchase date]).
> Above your £1,500 single-item limit (clause 4.2) and not named as specified.
>
> That's one item. Want me to do the same for everything? I'll show you the result before anything is saved.

Rules:

- Docs and copy say **"first proof before any save"**. "In about 60 seconds" is a design target only and is never promised to the user (pending NAS validation).
- The item is not found: say so plainly, ask for a folder or another word for it once, then offer the sweep anyway. Never stop.
- No receipt found: "Receipt: none found on your NAS yet" and one alternative from the list in [policy-check.md](policy-check.md). Never a price estimate.
- No policy, or the user says "not now": the limit line is left out, not guessed. A limit or clause the policy does not state is "not stated".
- Within the limit: no limit line at all (never "within limit").
- The item found here is carried into the sweep, so the user is not asked about it again.

## 2. Tonight Check (headline result of the sweep)

Shown at the top of the draft (Step 6), before the exceptions, and saved in the inventory Summary. It replaces the "burglary drill" line.

Template:

> **If your home burned tonight, you could prove [provable value] for [a] of [n] items.**
> [o] items over your single-item limit and not specified ([value])[; your [item] is already specified, for each item over the limit that the schedule names].
> 3 things to do this weekend:
> 1. [action 1, with how it changes the Proof Score]
> 2. [action 2]
> 3. [action 3]
>
> Proof Score [p]%. This is how much proof you have, not a payout estimate.

Fixture (Sam, inventory 2026-10-23, after the policy check):

> **If your home burned tonight, you could prove £12,584.92 for 10 of 12 items.**
> 2 items over your single-item limit and not specified (£4,598); your wristwatch is already specified.
> 3 things to do this weekend:
> 1. Confirm the statement line for the 50mm f/1.8 prime lens (Proof Score 83% → 92%)
> 2. Re-photograph the Diver's automatic wristwatch (last photo at home 2023-01-03)
> 3. Save a receipt or statement for the Hybrid bike
>
> Proof Score 83%. This is how much proof you have, not a payout estimate.

Where the numbers come from ([inventory-record.md](inventory-record.md), [policy-check.md](policy-check.md)):

| Line | Rule | Fixture |
| --- | --- | --- |
| Provable value | sum of confirmed purchase prices, per currency | £12,584.92 |
| a of n | items with confirmed value proof, of all items | 10 of 12 |
| Over the limit, not specified | items whose receipt price is above the quoted single-item limit and that the policy schedule does not name, and the sum of their prices | 2 (14-inch laptop, Full-frame mirrorless camera), £4,598; the Diver's automatic wristwatch (£3,950.00) is over the limit too but named in the schedule (4.3), so it is not counted and the line says it is already specified |
| Actions | top three actions, cheapest first: confirm, photograph, save a document | as above |
| Proof Score | items with both proofs ÷ all items | 83%; 92% after confirming the lens statement line |

Rules:

- The headline wording is "burned"; the numbers are the same for any loss. Several currencies: one value per currency, never converted.
- **Policy line**: only after a policy check. Before one, the line is left out and the policy offer follows the draft; once the user gives the policy, the Tonight Check is shown again with the line. No over-limit unspecified items: the line is left out.
- **Fewer than 3 actions**: list what there is ("2 things to do this weekend"). None: "Nothing to fix this weekend."
- **No value proof at all**: "you could prove £0.00 for 0 of [n] items" is never shown; instead "You can show you own [n] items, but none has value proof yet" and the actions.
- Items without value proof are still listed in the draft with their ownership photos.
- **Off-NAS copy** after the save, every time: "Keep a copy off the NAS (USB or cloud) so it survives a fire." ([disclosures.md](disclosures.md)).
- Saved in the Summary as "Tonight Check: [first line]" plus the over-limit line and the three actions.

## 3. Proof Check (come back monthly)

Trigger: "What changed since my last check?", "update my home inventory" or the monthly run where scheduling exists. It is a refresh run ([inventory-record.md](inventory-record.md), Refresh runs) that **reports only the deltas**:

- **New purchases to photograph**: in-category receipt lines since the last check with no item photo.
- **Gone 12 months without a photo at home**: items whose last photo at home has passed 12 months since the last check. Items already on the re-photograph list last time are not repeated.
- **Proof Score change**: "[p0]% → [p1]%".

Template:

> Since your last check on [previous date]:
> New purchase to photograph: [item] ([price]). A quick photo adds it.
> Now 12 months without a photo at home: [item] (last at home [date]).
> Proof Score [p0]% → [p1]%.

Each line appears only when it has something in it. Nothing changed: "Nothing new since [previous date]. Proof Score [p]%."

Fixture (refresh 2026-10-25 after the inventory of 2026-10-23; the e-reader receipt uploaded, no photo):

> Since your last check on 2026-10-23:
> New purchase to photograph: 6-inch e-reader 16GB, frontlit (£159.99). A quick photo adds it.
> Proof Score 83% → 83%.

All 12 items are kept. The full "Since last inventory" line ([inventory-record.md](inventory-record.md)) still goes into the saved file; the chat shows only the deltas. Saving the refreshed inventory is offered afterwards (2 or 3 save prompts, announced as usual).

### Scheduling

- **If UGOS can schedule a Skill** (no catalog action does this; pending NAS validation): after the first saved inventory, offer once: "Want me to run a Proof Check once a month? You'll get the changes only." On a yes, the scheduled run is a read; any save still waits for the user.
- **Otherwise (the default with catalog 2.0.0)**: the Skill schedules nothing and never says it will. After each save it ends with: "Next month, ask me 'What changed since my last check?'" The suggested date is saved in the Summary as "Next Proof Check from [save date + 1 month]".
- Renewal: the Summary also gives "refresh suggested from" a week before the policy renews ([policy-check.md](policy-check.md)).
