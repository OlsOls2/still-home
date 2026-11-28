# Policy check, Renewal Watch and the specified-items list (quote-only)

The policy check reads the user's own policy document with document-agent and compares quoted figures with the inventory. It never gives advice, never says the user is or is not covered, and never fills a term that is not stated.

## The 18 policy questions

Written out in full into the Step 5 `qa` delegation (answer-mode list) and the Step 5b `reconcile` query. Each answer is quoted word for word with its clause or page, or "not stated":

1. Period of insurance (start and end dates).
2. Contents sum insured.
3. Single article or single item limit.
4. Total limit for valuables or high-risk items, and what the policy counts as valuables.
5. The rule for specified items, and every specified item named in the schedule with its amount.
6. Bicycle limit.
7. Limit for contents in outbuildings, sheds or garages.
8. Limit for contents temporarily away from the home.
9. Basis of settlement (new for old, or indemnity).
10. Underinsurance or average condition.
11. Contents excess.
12. Time limit for notifying a claim.
13. Theft conditions (crime reference number, forced entry, unoccupancy).
14. Proof of ownership requirements.
15. The documents the insurer asks for with a claim.
16. Any exclusion for business or professional equipment.
17. Whether loss or damage by [the incident peril, or flood, fire, escape of water and theft in Inventory mode] is covered or excluded, quoted.
18. Any deadline for a signed proof of loss or claim form.

## Comparisons (arithmetic on quoted figures only)

Use confirmed purchase prices. Compare only in the same currency.

| Check | When it shows | Wording |
| --- | --- | --- |
| Single-item limit | price above the quoted limit | "Above your policy's [limit] single-item limit (clause [x])." |
| Specified items | item above the limit and not named in the schedule | add "Not named as a specified item (clause [y]). Check with your insurer." |
| Specified, covered by name | item above the limit and named in the schedule | add "Named in your schedule as a specified item." |
| Valuables limit | sum of confirmed prices of items in the quoted valuables categories (excluding specified items when the clause says so) above the quoted total | "Your receipted valuables total [amount], above the [limit] quoted in clause [z]." |
| Sum insured | always, when quoted | "Your receipted total is [amount], [p]% of your [sum insured] contents cover (clause [w]). This list covers only items found on the NAS, not everything you own." |
| Bicycle limit | a bike priced above a quoted bicycle limit | "Above the quoted [limit] bicycle limit (clause [b])." |
| Outbuildings | quoted; in Incident mode, an item the user says was in a shed or garage | Inventory: a summary line quoting the limit. Incident: "Kept in the [shed]; your policy caps outbuildings at [limit] (clause [o])." |
| Away from home | quoted; in Incident mode, an item the user says was away from home | Inventory: a summary line. Incident: "Taken away from home; your policy covers [limit] (clause [a])." |
| Excess, notification, theft conditions, required documents, business exclusion | quoted | summary lines; the notification limit becomes a date in Incident mode |
| Peril covered or excluded (17) | quoted | Incident mode: "Cover for [flood]: [quote] (clause [c])." in the decisions and the pack-ready message. "not stated" is shown as not stated, with "ask your insurer"; the Skill never says whether a loss is covered. A US flood is often excluded from a standard homeowners policy, so this line is never skipped. |
| Proof of loss deadline (18) | quoted | Incident mode: a date in chat, counted from the incident start when the clause gives a number of days, like the notification date |

The Policy flag cell holds the single-item, specified and bicycle lines for that row. Everything else goes in the summary. Amounts above a limit may be shown as arithmetic ("[price] is [difference] above the quoted limit"). Never say what the insurer will pay. Outbuilding and away-from-home limits are never applied to an item unless the user said where it was; in pre-loss checks, if an item's newest photo was taken elsewhere, phrase it only as a question ("last photographed away from home — if kept away from home, note clause [a] ([limit])") without asserting storage location.

## Underinsurance wording

Never state that the user is underinsured. If an average condition is quoted, add one line under the sum-insured comparison:

> Your policy says: "[quoted average clause]" (clause [v]). The inventory total is only what was found on the NAS; the cover needs to reflect everything you own. Check your sum insured with your insurer.

## Claim-time use

- In Incident mode the saved policy lines are reused. If the inventory had no policy check and the user gives the policy now, run the same delegation.
- **Notification deadline as a date**: the quoted limit counted from the incident start, as arithmetic ("30 days from [start date] is [date]", counting the start date as day 0). Shown in the first-hours checklist and in the claim-pack-ready message, never in the letter.
- **Excess**: quoted in the decisions and the pack-ready message, never subtracted from anything.
- **Required documents**: the quoted list becomes a checklist in the pack-ready message, each line ticked only when the pack holds it (list of items, ownership and value proof, damage photos, emergency receipts); the crime reference is "you add" unless given.
- **Theft conditions**: quoted in the first-hours checklist so the user knows a crime reference is needed.
- **Wording**: UK terms by default, US terms for US users (deductible, scheduled items, proof of loss, police report number, shut-off valve), from the wording sets in [conversation.md](conversation.md). Quotes are always the policy's own words.
- **Finding the policy**: Step 3 (Inventory mode) and Step 9 (Incident mode) look for documents named like policy, insurance or schedule, and the Skill offers what it finds by name before asking the user where the policy is.

## Alternative value proof

When an item has no receipt, the draft and summary list the alternatives insurers commonly accept, without promising any: a card or bank statement line (searched in Step 4), the shop's online order history saved as a PDF, a registration or warranty email saved as a PDF, a valuation certificate, a photo of the box or price label, or a gift message. These are suggestions for the user to find; the Skill never treats them as found until a real file is matched.

## Specified-items list for the insurer

When items are above the single-item limit and not named as specified, the Skill offers a short list the user can send (Specified-items list offer in [conversation.md](conversation.md)). On a yes, the parent assembles it and it is saved with the Step 8 knowledge-agent delegation (one approval), filename-hint specified-items-request-[YYYY-MM-DD]:

- Title "Items to add as specified items"; "Prepared [date] by the policyholder from their own records. Not sent by the Skill."
- Blank lines for name and policy number.
- One row per item: item, make and model, serial (confirmed only), purchase date, purchase price from the receipt, receipt file, photo file.
- The single-item and specified-items clauses quoted.
- Closing: "Please confirm what you need from me, and any change to my premium."
- Never an estimate, never an item already specified, never a replacement value. The Skill does not send it.

## Renewal Watch

When the user asks ("compare my new policy with last year's"), or when Step 3 or Step 9 finds two documents named like policies for different periods:

1. Confirm the two files with their quoted periods (Renewal Watch templates in [conversation.md](conversation.md)).
2. Step 5b: `reconcile` with both files (`file` is repeatable in the catalog) and a query listing the 18 questions, with every square-bracket description replaced by real values:

   `delegate --target document-agent --instruction 'Run reconcile with file [last year policy path] and file [this year policy path] and this query: For each of these terms quote the wording from each file with its clause, or write not stated: [the 18 policy questions from references/policy-check.md, written out]. Do not interpret or advise.'`

   The catalog does not document reconcile's output shape; if it does not return a quote per term for each file, run the Step 5 `qa` delegation on each file separately and compare in the parent.
3. For each term: last year, this year, clause, and "higher", "lower", "shorter", "longer", "added", "removed" or "unchanged". Quote; do not interpret.
4. Re-run every comparison above against the saved inventory with this year's figures, and say what changed for listed items: "now above the single-item limit and not specified", "valuables total within last year's limit, above this year's", "no longer named in the schedule".
5. Renewal date: the day after the quoted period ends, confirmed with the user; if no period is quoted, ask for the date once. Suggest saying "update my home inventory" in the week before, from the renewal date minus 7 days. The Skill has no scheduler, so it cannot remind the user itself.
6. Saving the comparison as renewal-check-[YYYY-MM-DD] is one approval (Step 8). The specified-items list can be offered again with the new limit.

## When terms are missing

If the document cannot be read or a term is not stated, show no flag for that check and use error E6. Never fall back to typical market limits.
