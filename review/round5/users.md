# User panel, round 5: Home Inventory Claim Pack v2.1.0

**SIMULATED PROXIES, not real users.**

## 1. UK renter, just burgled, no inventory (SIMULATED)
- **Tries first:** "We were burgled, they took my laptop and bike." This goes to error E3, then the theft checklist.
- **Confused at:** *"If your policy is on the NAS, tell me the file name."* Then *"Lost a whole room?"*, which doesn't fit a burglary.
- **Trust:** The deadline given as a date. "Nothing is marked as stolen until you tick it."
- **Abandons:** Step 10 has no seen-at-home timeline, so the headline feature is missing when they need it. They can't tell whether the outbuildings limit covers a communal bike store.
- **One change:** Run the Possession Timeline for each item in Step 10.

## 2. US homeowner after a basement flood (SIMULATED)
- **Tries first:** "We've been flooded and the insurer wants a list."
- **Confused at:** *"turn off the water at the stopcock"*, then *"Excess"*, *"specified items"*, *"new for old"* and *"crime reference"*. The dates read "Mon 26 Oct".
- **Trust:** The damage-session picker, the before gallery and the emergency receipts.
- **Abandons:** None of the 16 policy questions asks whether flood is covered. Nothing warns them early that a NAS kept in the basement may be lost too.
- **One change:** A US wording set and two peril questions (fix 4).

## 3. Retiree, family NAS set up by their son (SIMULATED)
- **Tries first:** "Make a list of my valuables for insurance."
- **Confused at:** *"If you can't send the file, email yourself this code instead: [64 characters]."* The line above it is still a placeholder: *"[How to share a file from the UGREEN app: path checked on test day]"*. *"Proof Score: 83%"* reads like the chance of being paid.
- **Trust:** "I won't change, move or rename your files". The "all ok" reply.
- **Abandons:** *"photo search is still indexing"* (E1), photos sitting in the son's account, or 6 approval prompts mentioning a "tag".
- **One change:** Real email steps, plus a printable one-page summary.

## 4. Privacy-conscious parent sharing the NAS (SIMULATED)
- **Confused at:** *"Is that your home? … I'd rather not use places"*: why is it using locations? Then *"shows a person: used only to date what's in the room"*. The photo of their child was still sent to the vision model.
- **Trust:** No face or plate recognition, locations discarded, household camera events never saved.
- **Abandons:** The "Home Inventory" album and "insured-item" tag get created with no word on who can see them. Album visibility is "not documented". If a cloud model is in use, the family photos go to that provider.
- **One change:** A who-can-see line, plus an option to skip photos with people.

## 5. Screen-reader user (SIMULATED)
- **Tries first:** "Update my home inventory."
- **Confused at:** The timeline *"■ ■ ■ – ■ ■ ■ ■ ■ ○ ○ ?"* is read as 12 symbol announcements before any words. Statuses put the symbol first (*"✓ Matched"*, *"! 2 items"*, *"☐ 1. TV"*). Fingerprints are read out one character at a time.
- **Trust:** Statuses never rely on colour alone. Replies are numbers plus a word.
- **Abandons:** 12 or more NAS approval dialogs with no promise they work with a screen reader. The gallery has no alt text.
- **One change:** Words first. The strip only when asked for.

## Top 5 cross-cutting fixes (ranked)

1. **Words before symbols** (conversation.md, Voice rules).
   - New rule: *"Status is a word, then a symbol: **Matched ✓**, **Check ?**, **No value proof ✕**. Policy lines start **Limit:**."*
   - Possession Timeline: *"Seen at home in [k] of the last 12 months · last at home [date]"* comes first. The strip appears only on "show strip".
   - Burglary result: *"1. TV (tick?)"* replaces ☐.
2. **Finish the off-NAS copy step** (Inventory saved).
   - Replace the placeholder with the real UGREEN steps.
   - Replace the code fallback with: *"Can't email it? I can save a one-page summary to print and keep with your policy papers."*
3. **Who can see it, and skipping people photos** (Before saving; Room Recall offer).
   - Add before saving: *"The album and tag may be visible to others who can open your photos. Say 'file only' to keep just the inventory file in your home folder."*
   - Add to the Room Recall offer: *"Photos with people in them: use them to date things, or skip them? use / skip"*.
4. **US wording set and peril questions** (conversation.md line 3; policy-check.md).
   - Change *"the wording below is British English"* to add *"; for US users use the US terms table"*. It covers deductible, scheduled property, shutoff valve, police report, ACV, and US date order.
   - Add Q17 *"Is [incident peril] covered or excluded? Quote it."* and Q18 *"Deadline for a signed proof of loss."*
5. **Find the policy, never ask for a file name** (First hours).
   - Replace with: *"I'll look for your policy while I search. If it only came by email, save the PDF anywhere on the NAS and say 'policy'."*
   - Add under the Proof Score: *"This shows how much proof was found, not what your insurer will pay."*

**Also:** In gallery-2, the £3,950 watch is the burglary pack's top item, and its last photo is dated 2023-01-03. That undercuts "still at home".
