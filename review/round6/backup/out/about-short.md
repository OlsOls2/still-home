## Inspiration
I build small web tools for a living. After a break-in, insurers ask: can you prove you owned it, and what did it cost? The proof is usually already on your NAS, in years of photos and receipts. Nobody can find it that morning.

## What it does
- Builds a home inventory from photos and receipts you already have, with a Proof Score.
- Shows each item was still at home: a 12-month seen-at-home timeline.
- Room Recall: after a fire or flood, lists a lost room's contents from everyday photos, for you to tick.
- Checks your policy's limits before a loss, and again at renewal.
- After a loss, builds an insurer-ready claim pack, re-checked against fingerprints taken on inventory day.

## How I built it
One SKILL.md plus twelve references, delegating to five UGOS agents. Every action is checked against the official catalog; the checker gives 0 errors, 0 warnings. Writes are copy-only and approved.

## Testing
Synthetic library and scorer: 11 perfect fixtures pass (114 checks); 11 flawed ones are caught. NAS behaviour is pending test day.

*Gallery images are mock-ups on synthetic data.*
