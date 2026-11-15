> **If your home burned tonight, what could you prove?**
> - **Tonight Check, on day one.** "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items", plus the 3 things to do this weekend that would raise it. Nothing has to go wrong first.
> - **Room Recall.** After a fire or flood, it walks you through the lost rooms one at a time, using everyday photos from the year before, and lists what was in each one, including things you never listed. No inventory is needed (only photo AI indexing), and nothing is added without your tick.
> - **Seen at home, not just bought.** Each item gets a 12-month strip of photos taken at home ("seen at home in 11 of the last 12 months"). Photo positions are compared during the run and never saved.
> - **Your policy's limits, before a loss and at renewal.** Items over a limit are quoted from your own policy, with the clause number.
> - **A claim pack in 4 replies.** After a burglary: 4 replies and 4 save prompts (5 if the letter draft asks), and every proof file is shown unchanged since the inventory date.

## Inspiration

I build small web tools for a living. When I read the UGREEN brief, I wanted a job where the NAS's local AI does something a chat window can't: work through years of your own files without them leaving the house.

Insurance asks the hardest version of that question. **If your home burned tonight, what could you prove?** After a fire or a break-in, the insurer wants two things: proof you owned it, and proof of what it cost. Most households captured that proof years ago without meaning to, in phone photos, PDF receipts, order screenshots and bank statements. Nobody can find it on the worst morning of the year. Items you can't prove get settled for less. Few people can list a room from memory, and plenty only learn about their single-item limit when a claim gets cut.

So I built a Skill that answers the question tonight, while nothing is wrong, and does the work for you when something does go wrong.

## Why I care

Most of us took the proof years ago. But on the worst morning of the year, nobody has the energy to dig through thousands of photos. I wanted the NAS to do that digging ahead of time, and to say what's missing while there's still time to fix it.

## What it does

**Still Home: Room Recall and Claim Proof on your NAS** is a Skill for the UGREEN AI NAS. It works from the photos, receipts, statements and policies already on the NAS, so there's nothing to type in.

**Day one: the Tonight Check.** It starts with one question: "What's the one thing you'd hate most to lose?" It finds that item and shows its proof before saving anything. For the laptop in Sam's synthetic home, that's 11 of 12 months seen at home, the £2,199.00 receipt, and a warning that it's over the £1,500 single-item limit (clause 4.2) and not specified. Then it offers the full sweep:

- It matches photos of your valuables to receipts, order screenshots or bank statement lines. Photographed receipts are found by their text, whatever the file is called.
- It keeps ownership proof (photos, serial label) separate from value proof (a receipt, an order, or a statement line you confirm).
- The headline result: "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items. 2 items over your single-item limit and not specified (£4,598); your wristwatch is already specified. 3 things to do this weekend": confirm a statement line (Proof Score 83% → 92%), re-photograph a watch last seen at home in January 2023, and save a receipt for the bike.

**After a fire or flood: Room Recall.** It asks "Next room?" and goes one room at a time, reading up to 6 everyday photos per room from before the loss. Then it gives a total: "Across 1 room: 3 items on your list, 2 you never listed (Soundbar, Stand mixer), 1 unsure." It needs no prior inventory. It asks once whether to use or skip photos with people; if used, they only help to date things. Holiday photos and photos taken after the loss are left out.

**After a burglary: the fast lane.** It takes 4 replies: what happened and when; confirm the items; the crime reference, or "later"; and "yes, save". There are 4 save prompts (5 if the letter draft asks). The result is a dated Quick pack:

- a first-person claim letter with a schedule of loss
- a numbered evidence index listing each file's original path and its file fingerprint (SHA-256), a check that the file hasn't changed since the inventory date
- an incident record with a serial list for the police

The insurer's claim deadline is given as a date. Room Recall, a policy check and any camera events are offered after the pack, never before it.

**Every month: Proof Check.** Ask "What changed since my last check?" and it reports only the changes: new purchases to photograph, items not photographed in 12 months, and the change in your Proof Score. If UGOS lets a Skill run on a schedule, it offers a monthly run (pending NAS validation).

**At renewal: Renewal Watch.** It compares this year's policy with last year's and re-checks your inventory against the new limits.

**For owners and renters, in the UK and US.** It uses £ or $, "excess" or "deductible", "contents" or "personal property". An optional home label (such as "Flat" or "Mum's house") keeps several inventories on one NAS.

Prices, serials and policy terms come only from your own files. Originals are never moved or changed. Every save asks first, and it sends nothing to your insurer or anyone else.

## How I built it

The Skill is pure orchestration: one SKILL.md written to the Uliya Skill Development Standard, plus Markdown references. On first run, a **Probe** makes 5 read-only checks:

- the photo-search value format
- the GPS field names in photo metadata
- scene search
- how save prompts are grouped
- receipt-text smart albums

It picks a fallback for anything the NAS does differently and records it in the inventory. You see one line: "Checked what this NAS supports (5 checks)."

It then delegates to five registered UGOS agents: photo-agent, document-agent, file-agent, knowledge-agent and a read-only security-monitor-agent. Each delegation carries the real values from the step before. Every action is checked against the official capability catalog, and the official checker reports 0 errors, 0 warnings. A run budget caps model calls, and Room Recall states its photo cap before any image check. It uses no face, identity or number-plate recognition.

It uses the NAS assistant's selected model, and a local model keeps your photos on the NAS. The Skill itself uploads nothing. If the NAS itself is lost, only a copy kept elsewhere survives. So the Skill says: keep a copy off the NAS (USB or cloud) so it survives a fire, and it reminds you after each save.

## Challenges

- **Matching honestly.** A care-plan receipt must never match the TV, and a statement line counts only once you confirm it.
- **"At home" without storing where home is.** Positions are rounded, compared once, then thrown away. All it keeps is "at home", "elsewhere" or "place not recorded".
- **A claim in 4 replies.** Each file written needs its own save prompt, so the Quick pack writes three files and copies none. The Skill says how many prompts are coming before the first one.
- **Writing for someone having their worst day.** Plain words and one question at a time. Statuses are a symbol plus a word (Matched ✓, Check ?, No value proof ✕), never colour alone.

## Testing

Everything below comes from a fully synthetic library (invented shops and products) and a local auto-scorer: 19 of 19 perfect fixtures pass, and 19 of 19 flawed fixtures are caught (384 checks). **Nothing has run on a NAS yet.**

- **Tonight Check:** 12 items, 10 with receipts (£12,584.92), Proof Score 83%. The laptop and camera (£4,598.00) are over the £1,500 limit and not specified; the wristwatch is over it too, but already specified on the policy.
- **Room Recall (fire, living room):** 4 photos checked. TV, console and guitar are on the list. A soundbar and a stand mixer are found that were never listed. Nothing is added without a tick.
- **Burglary:** 3 items, £6,458.99. The Quick pack takes 4 save prompts (5 if the letter draft asks), and its evidence index shows all 7 files unchanged since the inventory.
- **Seen at home:** the laptop was seen at home 11 of 12 months (April missing).
- **Renewal Watch:** the single-item limit drops from £2,500 to £1,500, so the laptop and camera are now over it.
- Also covered: a burglary with no inventory, a flood, an edited receipt flagged "changed since inventory", and a refresh that spots a newly bought e-reader (the basis of Proof Check).

## Limits and what's next

If selected, I'll run the full test plan on an iDX6011 Pro on testing day: two core tests (the Tonight Check and the burglary fast lane) and one edge case, a fire with no inventory, where Room Recall works from everyday photos alone. Still pending NAS validation:

- the Probe results
- OCR quality
- GPS in photo metadata
- scene search for rooms
- vision on background objects
- smart-album updates
- the two-policy comparison
- save-prompt counts
- scheduled Proof Checks

A file fingerprint shows a file is unchanged since the inventory date. It isn't proof to an insurer on its own. A move-in/move-out condition record for renters is planned but not built.

*Gallery images are illustrative mock-ups on synthetic data, not NAS screenshots. "Sam" is a synthetic persona.*
