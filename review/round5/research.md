# Round 5 research: Home Inventory Claim Pack
Scanned 5 Nov 2026, 16:30–17:30 GMT. Edit deadline: 16 Nov 07:45 GMT. Raw data is in `/workspace/work/ugreen/review/round5/raw/`.

## (a) Gallery re-scan

- **The official gallery is still unpublished.** I used the round 4 method again: Devpost search JSON (the `ugreen` sweep to its last page, plus niche queries), then kept pages that link to ugreenhackathon. Some queries were rate-limited (HTTP 429), so coverage is close to complete but not guaranteed.
- **About 391 public projects**: 344 on 3 Nov plus 47 newly visible. 46 of the 47 were created after the 3 Nov scan (their Devpost ids are higher than any seen then). I did not re-check for deletions. Participants: **1,339** (1,198 on 3 Nov).
- **Our niche: about 33 entries, ours included** (28 on 3 Nov). The new ones:

| Entry | Approach | Better than us at |
|---|---|---|
| Claim Kit (Latypov) https://devpost.com/software/claim-kit-96pqxs | Inventory mode and break-in mode. "No receipt, no value". | A crisp opening: one stat, then one preview line ("38 items: 21 with photo and receipt…"). |
| Home Inventory Ledger https://devpost.com/software/home-inventory-ledger | A ledger whose decisions survive updates; a new receipt closes an old gap. | Incremental updates; very candid limits. |
| Claim Evidence Pack (Regis) https://devpost.com/software/claim-evidence-pack-suif27 | A claim question becomes a cited dossier. Answers "Unknown" when evidence is thin. | A rule table and a worked example whose verdict flips to "Unknown". |
| Claim Evidence Pack (Akhuetie) https://devpost.com/software/claim-evidence-pack | Car-incident folder with policy deadlines. | Deadlines only. |
| incident-evidence-pack https://devpost.com/software/incident-evidence-pack-nefuyw | One camera event matched to one document. | Nothing. |

**Adjacent new entries**
- Warranty Claim Keeper (https://devpost.com/software/warranty-claim-keeper) and Warranty Ledger (https://devpost.com/software/warranty-ledger-eug6r5).
- NAS Witness (https://devpost.com/software/sds-5w4lsk): a "Silence Report" of what the evidence cannot show.
- **Renewal Deadline Radar** (https://devpost.com/software/renewal-deadline-radar): renewal *dates* only, with New/Changed/Resolved between runs. It does not check policy limits, so our Renewal Watch is still unique.

**The moat holds.** I keyword-checked all 390 other pages:
- 0 mention underinsurance or sum insured.
- 1 (ClaimReady tfrdxo) says "item limits", generically.
- 0 have a seen-at-home timeline or a police serial list.
- 0 new entries do Room Recall.

**Top 8 old rivals are unchanged** since 3 Nov (same word counts, images and videos). Our page: 272 words, 4 captioned images, no video.

**Name crowding is worse:** 3 entries are called "Claim Kit" and 4 are some form of "Claim Evidence Pack".

## (b) What won comparable Devpost hackathons

| Event | Level | Source |
|---|---|---|
| Google ADK Hackathon 2025 (477 entries) | **Winners**: SalesShortcut (Grand), plus 4 regional winners | https://cloud.google.com/blog/products/ai-machine-learning/adk-hackathon-results-winners-and-highlights |
| Windows on Snapdragon AI 2025 | **Winners**: AudioNova, Multilingual Translator, Civil Dialog | https://wos-ai.devpost.com/updates/34096-and-the-winners-are |
| Arm AI Developer Challenge 2025 (142 entries) | **Winners**: Chuck'it (1st) and 5 others | https://newsroom.arm.com/blog/arm-ai-dev-challenge |
| FIND EVIL! (SANS) | **Finalists** (5), with judges' quotes | https://findevil.devpost.com/updates/45839-announcing-find-evil-hackathon-finalists |

**Patterns that carry over:**
1. **One everyday job, closed end to end.**
   - Arm's 1st prize was a bookmarking app. Arm named "privacy and trust by default" as a theme across its winners.
   - SalesShortcut's highlight was one loop, from "type a city" to "meeting booked", with a human-approval stop: https://info.devpost.com/blog/hackathon-winning-project-salesshortcut
2. **Exact fit to the prompt.** Devpost judges penalise shoehorned ideas and over-indexing on one criterion, and call ambiguity "a red flag": https://info.devpost.com/blog/hackathon-judging-tips
3. **Visible proof and self-checking (finalists).** FIND EVIL judges praised an "audit trail… visible in the report itself" and agents that refuted their own briefing. Finalists were re-tested on unseen evidence, much like our Round 2 test day.
4. **Presentation.** All 7 winner pages I opened had a video and a repo. But those hackathons required videos, and UGREEN Round 1 does not, so a video is not a proven Round 1 edge.

**Gap:** I found no Skill-only, PDF-judged hackathon with published winners to compare against.

## (c) Updates and rules

- **Updates: nothing since 3 Nov.** The only post is the giveaway from about 29 Oct.
- **Rules: unchanged.** A line diff against our saved 30 Oct copy differs only in the participant count.
- **Reminders:**
  - Round 1 judges review **only the PDF (500-word cap) and the ZIP**.
  - Up to 30 finalists; invitations 21 Nov 00:00 PT.
  - The Round 2 video must be under 3 minutes.
  - The 4 criteria are equally weighted.
- Track names differ between the gallery filter and the rules, but ours appears in both.

## (d) Recommendation

**Sharpest differentiation:** the only entry that answers the insurer's third question, *was it still there?*, and checks the cover **before** a loss. Every rival assembles proof after the event. We alone have:
- the 12-month seen-at-home timeline
- Room Recall
- single-item and valuables limit checks
- Renewal Watch, which catches a limit that drops

One line for everywhere: *"Proves your things were owned, paid for and still at home, and warns you before a loss when your policy won't cover them."* The fingerprint re-verify and police serial list support this; they are not the headline.

**High-upside move: build the PDF around one hero case, and give the entry a name that can't be confused with the others.**
- Judges score from the PDF and ZIP alone, against about 33 look-alikes.
- Make Q1, Q3 and Q5 follow one synthetic household:
  1. Renewal cuts the single-item limit from £2,500 to £1,500.
  2. The laptop and camera are flagged before any loss.
  3. A burglary follows: 3 items, each seen at home in 11 of 12 months.
  4. The pack's files are unchanged since inventory day.
- Use only figures that are already in our gallery.
- Add a display name or subtitle tied to the hook, e.g. "Still Home: Home Inventory Claim Pack". SKILL.md `name` can stay as it is.
- Before 16 Nov 07:45 GMT, either apply the rename the same way across the PDF, the page and the ZIP disclosures, or skip it.
- Re-check that the PDF stays within 500 words.
