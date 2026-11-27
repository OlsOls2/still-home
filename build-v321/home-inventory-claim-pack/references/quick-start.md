# Quick start (for people trying Still Home)

Nothing is saved until you allow each save prompt, and Still Home never contacts anyone.

## Judge script (3 lines)

| # | Type exactly | Expect |
| --- | --- | --- |
| 1 | "If my home burned tonight, what could I prove?" then "the laptop", then "yes" when it asks if a photo was taken at home | A one-line probe note, the question "What's the one thing you'd hate most to lose?", the home-place question, then **First proof: your laptop**: "Seen at home: [k] of 12 months", the receipt line (£2,199.00 on the synthetic library) and "Nothing has been saved." |
| 2 | "yes" (to the full sweep), then "more" | Progress lines, then **the Tonight Check for the first 4 items** with no question before it and "Say "more" to check the other 8."; after "more", the full Tonight Check: "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items." and "Proof Score 83%" (synthetic library). No save prompt appears. |
| 3 | "What's in my living room that I never listed?" | Room Recall for the living room from photos taken at home in the last 12 months: "On your inventory ✓", "Seen in your photos, not on your inventory +" (the soundbar and the stand mixer on the synthetic library) and "Unsure ?". Nothing is added without your tick, and nothing is saved until you say save. |

Numbers on your own photos will differ. The months seen at home count back 12 months from today, so [k] depends on the test day.

## Data that helps

Phone photos of your valuables (with location on, so "seen at home" works), plus receipts or order emails saved as PDFs and your home insurance policy PDF. Photos alone still give a Tonight Check; receipts add value proof, a policy adds limit checks. Documents are searched in your own NAS folder; if your receipts are in a shared folder, Still Home asks for its name (or say "no receipts").

## See the 12-month strip

After you say "yes, save" to the inventory, open HomeInventory in File Manager and then **home-inventory-[date]-part2**. Its "Seen at home" section has one row of 12 marks per item: ■ at home, ○ elsewhere only, ? place not recorded, – no photo that month. The saved file always carries the strip, whatever the chat window shows.

## Other things to try

- **Burglary drill**: "We were burgled last night. The laptop, the wristwatch and the games console were taken." Four replies to a Quick pack: what happened, "yes" to the items, "later" for the crime reference, "yes, save". It shows 4 save prompts (links only; 5 if the NAS asks to save the letter draft). Say "yes, save, with copies" to copy the proof files into the pack too (11 on the synthetic library). The letter is drafted only after "yes, save".
- **Fire walk-through**: "The fire took the living room, what was in it?"

## Remove what Still Home saved

Deleting the Skill leaves your saved files in place. To remove them as well (menu names pending NAS validation):

1. In File Manager, delete the **HomeInventory** folder in your home folder (or **Still Home/[label]** for another home). It holds every inventory and every Claims pack.
2. In File Manager, remove the **insured-item** tag, and any **claim-YYYY-MM-DD** tag. The tagged files stay.
3. In Photos, delete the **Home Inventory** album and, if you made it, **Receipts to file**. The photos stay.

Your original photos and documents are never deleted, moved or changed by Still Home.

## Measured on the NAS (filled in on test day)

| Step | Delegations | Minutes | NAS model and setting | Date |
| --- | --- | --- | --- | --- |
| Probe and opening | pending NAS validation | | | |
| First proof (one item) | pending NAS validation | | | |
| Tonight Check for the first 4 | pending NAS validation | | | |
| Full Tonight Check (12 items) | pending NAS validation | | | |
| Inventory save (save prompts) | pending NAS validation | | | |
| Room Recall, one room | pending NAS validation | | | |
| Burglary Quick pack (4 replies) | pending NAS validation | | | |
