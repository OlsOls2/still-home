# First proof, Tonight Check and Proof Check

Still Home is useful on day one, with no disaster: it answers **"If your home burned tonight, what could you prove?"** This file holds the rules for the three non-incident moments, in the order a user meets them. Their wording is in [conversation.md](conversation.md) and nowhere else; expected outputs on the synthetic library are in [validation.md](validation.md), which is not read during a run.

1. **First proof**: one item, before any save.
2. **Tonight Check**: the headline result of the full sweep.
3. **Proof Check**: the monthly "what changed since my last check?".

All three are reads until the user approves a save. Timing and scheduling are **pending NAS validation**.

## 1. First proof (before any save)

After the probe line ([probe.md](probe.md)) and the opening, the first question is "What's the one thing you'd hate most to lose?" An answer that cannot be priced (photos, a pet, a person) gets the sentimental template, which asks for the item that would cost most to replace; an heirloom with no receipt is still an item.

Then, for that one item only:

1. **Step H** (home place), unless a home place is saved or photos carry no position ([possession-timeline.md](possession-timeline.md)). One short reply ("yes").
2. The Step 2 item check for the item (one delegation): description, months seen at home over the last 12, with its vision checks (per item at most 7 vision calls: 4 same-object checks, 1 description and up to 2 label reads; the run cap of 60 vision calls still applies).
3. Receipts by file name (one `find`), then `extract`; and, if a document named like a policy was found and the user did not say "skip policy", the single-item limit and specified-items questions only ([policy-check.md](policy-check.md)).

No other vision call, no fingerprint, no write. It shows three things: seen at home (words; the strip only where the platform keeps a fixed-width line), the receipt, and the limit check (only after a policy read, only when over the limit). Then it offers the full sweep.

Rules:

- Docs and copy say **"first proof before any save"**, never a time or speed.
- The item is not found: say so, ask once for a folder or another word, then offer the sweep anyway. Never stop.
- No receipt: "Receipt: none found on your NAS yet" and one alternative from [policy-check.md](policy-check.md). Never a price estimate.
- No policy, or "skip policy": no limit line. A limit or clause the policy does not state is "not stated". Within the limit: no limit line (never "within limit").
- No positions at all: "Photographed in [k] of 12 months (place not recorded)", never "seen at home".
- The item found here is carried into the sweep, so the user is not asked about it again.

## 2. Tonight Check (headline result of the sweep)

Shown at the top of the draft (Step 6), before the exceptions, and saved in the inventory Summary. The default sweep covers **at most 12 items** (the first-proof item first, then the order Step 1 finds them), checked **4 at a time**. v3.2.1: after the first 4 the Tonight Check for those 4 is shown straight away, with "Say "more" to check the other [n − 4]." and the Room Recall line; on "more" the rest run with a progress line after each later batch and "stop here" allowed, then the full Tonight Check. When the user stops or more were found than the cap, "more" checks the rest in a later run and the Tonight Check adds "[n] items checked so far; say "more" for the rest".

| Line | Rule |
| --- | --- |
| Provable value | sum of confirmed purchase prices, per currency, never converted |
| a of n | items with confirmed value proof, of all items |
| Over the limit, not specified | items whose receipt price is above the quoted single-item limit and that the schedule does not name, with the sum of their prices; an over-limit item the schedule names is not counted and is named as "already specified" |
| Valuables total | the sum of confirmed prices of unspecified items in the policy's quoted valuables categories, shown only when it is above the quoted valuables limit, with its clause |
| Actions | top three, cheapest first: confirm, photograph, save a document ([inventory-record.md](inventory-record.md)) |
| Proof Score | items with both proofs ÷ all items, whole percent; each action says the score it reaches |

Rules:

- The headline wording is "burned"; the numbers are the same for any loss.
- **Both limit lines** come only after a policy check, and each only when it has something in it. Before one, the policy offer follows the draft; once the user gives the policy, the Tonight Check is shown again with the lines.
- **Fewer than 3 actions**: "2 things to do this weekend". None: "Nothing to fix this weekend."
- **No value proof at all**: never "£0.00 for 0 of [n]"; the photos-only Tonight Check in [default-path.md](default-path.md) shows what is proven and what to save. **Receipts but no item photos**: the receipts variant there.
- Items without value proof are still listed in the draft with their ownership photos.
- **Totals re-read**: after the save, document-agent re-reads the saved Items table (capability map, totals re-read). The inventory-saved message uses the re-read figures; if they differ from the draft, it names the rows that differ and the saved file counts.
- Saved in the Summary as "Tonight Check: [first line]" plus the limit lines and the three actions.
- **Off-NAS copy** after every save ([disclosures.md](disclosures.md)).

## 3. Proof Check (come back monthly)

Trigger: "What changed since my last check?", "update my home inventory" or the monthly run where scheduling exists. It is a refresh run ([inventory-record.md](inventory-record.md), Refresh runs) that **reports only the deltas** in chat:

- **New purchases to photograph**: in-category receipt lines since the last check with no item photo.
- **Now 12 months without a photo at home**: items whose last photo at home has newly passed 12 months. Items already on the re-photograph list last time are not repeated.
- **Proof Score change**: "[p0]% → [p1]%", where [p0] is re-read from the previous saved inventory.

Each line appears only when it has something in it; the Proof Score line always does. The full "Since last inventory" line still goes into the saved file. Saving the refreshed inventory is offered afterwards (2 or 3 save prompts, +1 when the inventory is saved in two parts, announced as usual).

### Scheduling

- **If UGOS can schedule a Skill** (no catalog action does this; pending NAS validation): after the first saved inventory, offer once a monthly read-only Proof Check; any save still waits for the user.
- **Otherwise (the default with catalog 2.0.0)**: the Skill schedules nothing and never says it will. After each save: "Next month, ask me "What changed since my last check?"" The Summary records "Next Proof Check from [save date + 1 month]".
- Renewal: the Summary also gives "refresh suggested from" a week before the policy renews ([policy-check.md](policy-check.md)).
