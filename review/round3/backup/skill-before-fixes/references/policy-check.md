# Policy check (quote-only)

The policy check reads the user's own policy document with document-agent qa and compares quoted figures with the inventory. It never gives advice, never says the user is or is not covered, and never fills a term that is not stated.

## Questions asked (one qa call, answer-mode list)

Each answer is quoted word for word with its clause or page, or "not stated":

1. Contents sum insured.
2. Single article or single item limit.
3. Total limit for valuables or high-risk items, and what the policy counts as valuables.
4. The rule for specified items, and every specified item named in the schedule with its amount.
5. Bicycle, outbuilding and away-from-home limits.
6. Basis of settlement (new for old, or indemnity).
7. Underinsurance or average condition.
8. Contents excess.
9. Time limit for notifying a claim.
10. Theft conditions (crime reference number, forced entry, unoccupancy).
11. Proof of ownership requirements.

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

The Policy flag cell holds the single-item, specified and bicycle lines for that row. The valuables and sum-insured lines go in the summary.

Amounts above a limit may be shown as arithmetic ("[price] is [difference] above the quoted limit"). Never say what the insurer will pay.

## Underinsurance wording

Never state that the user is underinsured. If an average or underinsurance condition is quoted, add one line under the sum-insured comparison:

> Your policy says: "[quoted average clause]" (clause [v]). The inventory total is only what was found on the NAS; the cover needs to reflect everything you own. Check your sum insured with your insurer.

## Claim-time use

In Incident mode the saved policy lines are reused, and two more quotes go into the letter's checklist when present: the notification time limit (with the date it falls on, counted from the incident start, as arithmetic) and the theft conditions, so the user knows a crime reference is required. If the inventory had no policy check and the user gives the policy now, run the same qa.

## When terms are missing

If the document cannot be read or a term is not stated, show no flag for that check and use error E6 in [conversation.md](conversation.md). Never fall back to typical market limits.
