## Inspiration
I build small web tools for a living. After a break-in, insurers ask: can you prove you owned it, and what did it cost? The proof is usually already on your NAS, in years of photos and receipts. Nobody can find it that morning.

## What it does
- Builds a home inventory from your photos and receipts, with a Proof Score.
- Seen-at-home timeline: dated photos of each item at home, month by month for 12 months.
- Room Recall: after a fire or flood, lists a lost room's contents from everyday photos, for you to tick.
- Checks your policy's limits before a loss, and again at renewal.
- After a loss, builds a Quick pack: claim letter, evidence index and incident record, checked against inventory-day fingerprints.

## How I built it
One SKILL.md plus twelve references, delegating to five UGOS agents. Every action is checked against the official catalog (0 errors, 0 warnings). Nothing is written unapproved: a burglary pack takes 4 approvals.

## Testing
Synthetic library and scorer: 12 of 12 perfect fixtures pass and 12 of 12 flawed fixtures are caught (274 checks). NAS behaviour is pending test day.

*Gallery images are mock-ups on synthetic data.*
