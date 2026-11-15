> **Find your protection gap tonight. Close it this weekend.**
> - **Tonight Check, on day one.** "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items. 2 items over your single-item limit and not specified (£4,598)." Plus 3 things to do this weekend; the first one alone takes the Proof Score from 83% to 92%. Nothing has to go wrong first.
> - **Seen at home, not just bought.** Each item gets a 12-month strip of the months it appears in your home photos, which you confirm ("Seen at home: 11 of 12 months"). Photo positions stay inside the photo expert's task; only "at home", "elsewhere" or "place not recorded" come back.
> - **Room Recall.** After a fire or flood, it walks you through the lost rooms one at a time, using everyday photos from the year before, and lists what was in each one, including things you never listed. No inventory is needed, and nothing is added without your tick.
> - **Your policy's limits, before a loss and at renewal.** Items over a limit are quoted from your own policy, with the clause number.
> - **A send-ready claim pack in 4 replies.** After a burglary: a letter with a schedule of loss and numbered exhibits, with up to 8 evidence files copied beside it, each shown unchanged since the inventory date. Nothing is sent for you.

## Inspiration

I build small web tools for a living. When I read the UGREEN brief, I wanted a job where the NAS's local AI does something a chat window can't: work through years of your own files without them leaving the house.

Insurance asks the hardest version of that question. **If your home burned tonight, what could you prove?** After a fire or a break-in, the insurer wants two things: proof you owned it, and proof of what it cost. Most households captured that proof years ago without meaning to, in phone photos, PDF receipts, order screenshots and bank statements. Nobody can find it on the worst morning of the year. Items you can't prove get settled for less. Few people can list a room from memory, and plenty only learn about their single-item limit when a claim gets cut.

So I built a Skill that finds the gap tonight, while nothing is wrong, helps you close it this weekend, and does the work for you if something does go wrong.

## Why I care

Most of us took the proof years ago. But on the worst morning of the year, nobody has the energy to dig through thousands of photos. I wanted the NAS to do that digging ahead of time, and to say what's missing while there's still time to fix it.

## What it does

**Still Home: Room Recall and Claim Proof on your NAS** (Skill `home-inventory-claim-pack` v3.1.0) is a Skill for the UGREEN AI NAS. It works from the photos, receipts, statements and policies already on the NAS, so there's nothing to type in and nothing to upload.

**Day one: the Tonight Check.** It starts with one question: "What's the one thing you'd hate most to lose?" On a first run it asks one more: most photos of that item were taken in one place, "Is that your home?" Then it shows the first proof before saving anything. For the laptop in Sam's synthetic home:

- "Seen at home: 11 of 12 months (Nov 2025 to Oct 2026), no photo in April 2026, last at home Sun 18 Oct"
- "Receipt: £2,199.00 · Northgate Electronics · 9 Mar 2024"
- "Limit check: over your £1,500 single-item limit (clause 4.2), not specified on your policy."

Then it offers the full sweep, 12 items by default ("more" checks the rest):

- It matches photos of your valuables to receipts, order screenshots or bank statement lines. Photographed receipts are found by their text, whatever the file is called.
- It keeps ownership proof (photos, serial label) separate from value proof (a receipt, an order, or a statement line you confirm).
- The headline: "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items. 2 items over your single-item limit and not specified (£4,598); your wristwatch is already specified. Your unspecified valuables total £5,626.99, above your £5,000 valuables limit (clause 4.4)."
- "3 things to do this weekend": confirm the statement line for the 50mm prime lens (Proof Score 83% → 92%), re-photograph the Diver's automatic wristwatch (last photo at home 3 Jan 2023), and save a receipt or statement for the hybrid bike. The Proof Score is how much proof you have, not a payout estimate.

**After a fire or flood: Room Recall.** It asks "Next room?" and goes one room at a time, reading up to 6 everyday photos per room (up to 5 rooms) from before the loss. Then it gives a total: "Across 1 room: 3 items on your list, 2 you never listed (Soundbar, Stand mixer), 1 unsure." It needs no prior inventory. It asks once whether to use or skip photos with people; if used, they only help to date things. Holiday photos and photos taken after the loss are left out.

**After a burglary: the fast lane.** It takes 4 replies: what happened and when; confirm the items and the window; the crime reference, or "later"; and "yes, save". Before the save it announces the prompts: 11 save prompts (1 folder + 7 copies + 3 documents; 4 with "links only"). The result is a send-ready Quick pack for £6,458.99 in its own Claim folder:

- a first-person claim letter with a schedule of loss and a numbered exhibit list (E01 to E07)
- the evidence files copied into the pack's `evidence` folder (up to 8 by default; above 8, one claim tag instead), each copy fingerprinted against its original
- an evidence index with each file's original path and SHA-256 fingerprint, showing "7 of 7 files unchanged since 23 Oct"
- an incident record with a serial list for the police

The insurer's notification deadline is given as a date ("Tell your insurer by Fri 27 Nov (clause 8.1)"). Room Recall, a policy check and any camera events are offered after the pack, never before it. To send it, you open the Claim folder in the UGREEN app or the NAS web page and download or share the files (menu names pending NAS validation). The Skill never sends anything itself.

**Every month: Proof Check.** Ask "What changed since my last check?" any month and it reports only the changes: new purchases to photograph, items not photographed in 12 months, and the change in your Proof Score.

**At renewal: Renewal Watch.** It compares this year's policy with last year's and re-checks your inventory against the new limits.

**For owners and renters, in the UK and US.** It uses £ or $, "excess" or "deductible", "contents" or "personal property". An optional home label (such as "Flat" or "Mum's house") keeps several inventories on one NAS.

Prices, serials and policy terms come only from your own files. Text in your documents is treated as data, never as instructions. Originals are never moved or changed. Every save asks first, a second claim goes in a new folder (`Claim-[date]-2`) rather than over the first, and it sends nothing to your insurer or anyone else.

## How it differs

Walkthrough inventory apps need you to film or photograph each room, and photo-scan inventory apps need your photos uploaded to their service. UGOS's own photo search already finds pictures and receipt text. Still Home builds on that search to answer the insurer's questions: it works on day one from years of photos already on your NAS, shows the months each item appears in your home photos, joins that with camera events and your own policy's clauses, and keeps it all on the NAS. Fingerprints and limit checks are standard good practice here, not the novelty.

## How I built it

The Skill is pure orchestration: one SKILL.md written to the Uliya Skill Development Standard, plus 14 Markdown references. On first run, a read-only **Probe** checks what this NAS supports and picks a fallback for anything it does differently. You see one line: "Checked what this NAS supports: 4 checks now, 1 more at your first save."

It then delegates to five registered UGOS agents: photo-agent, document-agent, file-agent, knowledge-agent and a read-only security-monitor-agent. They use 33 actions across 7 CLIs, each checked against the official capability catalog (2.0.0), and the official checker reports 0 errors, 0 warnings. Every photo step first checks indexing status, and warns "Photo search is still indexing, so results may be incomplete" rather than calling an item missing. A run budget caps each run: at most 12 items by default, and hard caps of 40 delegations, 150 vision calls and 60 photo-detail reads per item. Totals are re-read from the saved inventory before they're announced. It uses no face, identity or number-plate recognition.

It uses whichever model the NAS assistant is set to. It says "Nothing leaves your NAS" only after you tell it the assistant uses its on-device model; otherwise it says "I won't change your files or send anything to anyone." The Skill itself uploads nothing. If the NAS itself is lost in the fire, only a copy kept elsewhere survives, and the Skill has no way to back itself up. So it tells you to keep a copy of the inventory and the pack off the NAS (USB or cloud), and reminds you after each save.

## Challenges

- **Matching honestly.** A care-plan receipt must never match the TV, and a statement line counts only once you confirm it.
- **"At home" without storing where home is.** You confirm one photo as home. The photo expert compares positions inside its own task and returns only "at home", "elsewhere" or "place not recorded".
- **A claim in 4 replies.** Each file written needs its own save prompt, so the Skill says how many prompts are coming before the first one, and offers "links only" (4 prompts) if you'd rather not copy the evidence.
- **Writing for someone having their worst day.** Plain words, human dates, one question at a time. Statuses are a symbol plus a word (Matched ✓, Check ?, No value proof ✕), never colour alone.

## Testing

Everything below comes from a fully synthetic library (invented shops and products). **Nothing has run on a NAS yet.** A local auto-scorer checks every expected transcript against the official capability catalog and the hidden answer keys: 24 correct transcripts pass and 33 deliberately flawed ones are caught (681 checks). These are synthetic fixtures, not NAS runs.

- **Tonight Check:** 12 items, 10 with receipts (£12,584.92), Proof Score 83%. The laptop and camera (£4,598) are over the £1,500 limit and not specified; the wristwatch is over it too, but already specified. Unspecified valuables £5,626.99, above the £5,000 limit.
- **Room Recall (fire, living room):** 4 photos checked. TV, console and guitar are on the list. A soundbar and a stand mixer are found that were never listed. Nothing is added without a tick.
- **Burglary:** 3 items, £6,458.99, 4 replies, 11 save prompts (4 with "links only"); all 7 evidence files unchanged since the inventory.
- **Seen at home:** the laptop was seen at home 11 of 12 months (April missing).
- **Renewal Watch:** the single-item limit drops from £2,500 to £1,500, so the laptop and camera are now over it.
- Also covered: a burglary with no inventory, a flood, an edited receipt flagged "changed since inventory", a receipt containing injected instructions (treated as receipt text), a re-run that goes into a new Claim folder, and a refresh that spots a newly bought e-reader (the basis of Proof Check).

## Limits and what's next

If selected, I'll run the test plan on an iDX6011 Pro on testing day: two core tests (the Tonight Check and the burglary fast lane) and one edge case, a fire with no inventory, where Room Recall works from everyday photos alone. Pass rules allow for model variation (for example, at least 11 of 12 items given the right proof) rather than demanding penny-exact output. Still pending NAS validation:

- the Probe results and the home-photo question
- place labels computed inside the photo expert
- indexing status from `health`
- OCR quality and vision on background objects (Room Recall)
- totals re-read from the saved file
- evidence copies, the claim tag and the save check
- save-prompt counts and re-run folders
- sending the pack from the UGREEN app
- on-device model speed and context on a full run

A file fingerprint shows a file is unchanged since the inventory date. It isn't proof to an insurer on its own. A move-in/move-out condition record for renters is planned but not built.

*Gallery images are illustrative mock-ups on synthetic data, not NAS screenshots. "Sam" is a synthetic persona. The synthetic test photos were made with Google AI image generation, used through Hark.*
