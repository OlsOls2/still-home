## Inspiration
I build small web tools for a living. **If your home burned tonight, what could you prove?** The proof is usually already on your NAS, in years of photos and receipts. Nobody can find it when they need it.

## Why I care
Most of us took the proof years ago. But on the worst morning of the year, nobody has the energy to dig through thousands of photos. I wanted the NAS to do that digging ahead of time, and to say what's missing while there's still time to fix it.

## What it does
- **Tonight Check** on day one: "you could prove £12,584.92 for 10 of 12 items", plus 3 things to do this weekend.
- **Room Recall** after a fire or flood: it goes room by room through everyday photos and finds things you never listed. No inventory needed (photo AI indexing must be on).
- **Claim pack** after a burglary: 4 replies and 4 save prompts (5 if the letter draft asks).
- Checks your policy's limits now and at renewal.
- **Proof Check**: a monthly look at what changed.

For owners and renters, in the UK and US.

## How I built it
One SKILL.md plus references. A first-run Probe makes 5 read-only checks of what the NAS supports. Then the Skill delegates to five UGOS agents. Every action is checked against the catalog (0 errors, 0 warnings). Every save asks first.

## Testing
On a synthetic library: 19 of 19 perfect fixtures pass, and 19 of 19 flawed ones are caught (384 checks).

## Limits
Pending NAS validation. A file fingerprint (SHA-256) shows a file is unchanged since the inventory date. Keep a copy off the NAS so it survives a fire.

*Gallery images are mock-ups on synthetic data.*
