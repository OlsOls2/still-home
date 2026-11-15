## Inspiration

The morning after a break-in, the insurer asks two questions: can you prove you owned it, and what did it cost? Most households can answer both. The proof is on the NAS already: years of phone photos, receipts saved as PDFs, an order screenshot, a bank statement. Nobody can find it that morning, and items you can't prove get settled for less. Plenty of people also learn about their policy's single-item limit only when a claim is cut.

I wanted the NAS to have that proof sorted, dated and checked before anything goes wrong, and to pack it for the insurer when something does.

## What it does

**Home Inventory Claim Pack** is a Skill for UGREEN AI NAS with two modes.

**Before a loss** ("make a list of my valuables for insurance"):

- Finds photos of your valuables and matches each one to a receipt, an order screenshot or a bank statement line. Photographed receipts are found by their text, whatever the file is called.
- Lists two kinds of proof per item: **ownership** (photos at home, serial label) and **value** (receipt, order, or a statement line you confirm).
- Fingerprints every proof file on the day you save the inventory. That is the **proof baseline**. If you claim later, each file can be shown to be unchanged since that date.
- Gives a **Proof Score** and the three cheapest ways to raise it, plus a **burglary drill**: "If your home were emptied tonight, you could prove GBP 12,584.92 for 10 of 12 items."
- Lists items you haven't photographed for over a year, because a recent photo shows the item was still at home.
- With your policy, quotes its limits back to you: items over the single-item limit that aren't specified, valuables over the valuables limit, and your receipted total against the sum insured. It quotes the clause. It never gives advice.

**After a loss** ("we were burgled last night", "we've been flooded"):

- Works even if you never made an inventory. It searches for just the items you name.
- **Theft path:** confirms the time window, lists every camera including unplugged ones, builds a timeline without identifying anyone, asks once for the crime reference, and makes a serial list for the police.
- **Flood or fire path:** finds the damage photos you took by date, "before" photos, and receipts for emergency costs such as drying or a hotel. No camera section.
- Builds a dated Claim folder: a claim letter with a summary box, item blocks you can paste into an online claim form, a numbered evidence index (E01, E02…) and copies of the evidence. Each copy is checked against its original and against the baseline, so the index can say "unchanged since" the inventory date. Together that is a **verifiable integrity record** anyone can re-check with a standard tool.

It never invents a price, a serial or a policy term. It never moves or changes your originals. It tells you how many approvals a step needs before it starts, and nothing is written until you approve.

## What makes it different

- **Proof made before the loss, checked after it.** Hashing files on claim day only shows a copy matches its original. Fingerprinting at inventory time shows the receipt hasn't changed since that date.
- **A limits check before you need it.** Over-limit items that aren't specified show up while you can still fix them.
- **Ownership and value kept apart.** Three photos of a lens are proof you owned it, even with no receipt. The Proof Score counts that honestly.
- **Starts from what you have.** No rooms to walk, nothing to type in, nothing uploaded, and no inventory needed in an emergency.

## How I built it

The Skill is pure orchestration: one SKILL.md written to the Uliya Skill Development Standard, plus ten Markdown references, each linked from SKILL.md. It delegates to five registered experts: photo-agent (photo search, text search in photos, vision, labels, album), file-agent (find, fingerprints, folders, copies, tags), document-agent (receipt extraction, reconciliation, policy questions, the letter), knowledge-agent (saving the inventory and pack files) and security-monitor-agent (cameras, event timeline, snapshots, read-only).

Each delegation carries the real values from the step before, so no expert needs shared context. A run budget caps model calls, drafts can resume, and every action and parameter I use was checked against the official capability catalog. Where the catalog doesn't document a behaviour, such as whether a camera snapshot is saved as a file, the Skill has a stated fallback rather than an assumption. No face or number-plate recognition is used.

The Skill uploads nothing. With the NAS's on-device model, nothing leaves the NAS. If the assistant is set to a cloud model, the images and documents it reads go to that provider, and the Skill says so.

## Challenges

- Matching receipts honestly. A care-plan receipt for the same TV must never match the TV, and a bank statement line only counts once you confirm it.
- Keeping approvals bearable. Each copy is its own platform approval, so the Skill announces the exact count first (12 for a slim burglary pack of 7 files), keeps a running tally and offers a slim pack.
- Writing for someone who has just been burgled. Plain words, one question at a time, status shown as a symbol and a word (✓ Matched, ? Check, ✕ No proof), never colour alone.

## Testing

I built a fully synthetic test library: invented shops and products, no people in any photo. It holds 20 item photos, one photographed receipt with a meaningless file name, 14 receipt files including decoys and a duplicate, a bank statement and a sample policy. An auto-scorer checks the saved inventory and each claim pack.

- Inventory: 12 items found, 10 matched to receipts (£12,584.92), Proof Score 83% (92% once the lens statement line is confirmed). 3 items sit above the £1,500 single-item limit; 2 of them, the laptop and camera (£4,598.00), aren't specified. 30 evidence files fingerprinted.
- Burglary with an inventory: laptop, wristwatch and games console, £6,458.99. Slim pack of 7 files and 12 approvals; all 7 unchanged since the inventory.
- Burglary with no inventory: laptop, console and bike found, £2,508.99, with the bike's value left blank rather than guessed.
- Flood with no cameras: TV and guitar, £1,648.00, 3 damage photos and £265.00 of extra costs.
- Re-verify: an edited vacuum receipt (£599.99 changed to £699.99) is flagged "changed since inventory".

Every perfect fixture passes, and every deliberately flawed one fails at least one check. The official checker returns static-pass with 0 errors, 0 warnings and 0 info.

## What's next

If selected, I'll run the full test plan on an iDX6011 Pro on testing day: two core tests (inventory, burglary claim) and the no-inventory edge case first, then the flood, re-verify and approval-count tests. On-device recognition, OCR quality and snapshot export still need that real run.

*Gallery images are illustrative mock-ups on synthetic data, not NAS screenshots.*
