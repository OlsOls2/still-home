# Round 11 judges: Still Home (v2.3.0, frozen artifacts)

**Official criteria** (https://ugreenhackathon.devpost.com/rules, fetched 7 Nov 2026), equally weighted: "**User Value:** Whether the Skill addresses a clear user problem and gives users a clear workflow, useful feedback, and a meaningful result. **Innovation & Differentiation:** … a substantive new function, interaction, or workflow that differs from conventional AI tools and existing solutions. **Technical Quality:** … sound orchestration approach, appropriate use of supported CLI capabilities and expert agents, proper handling of permissions and errors, and reliable execution appropriate to its development stage. **AI NAS Fit & Validation:** … meaningful use of UGREEN AI NAS capabilities … rather than merely running on NAS." Round 1 has no NAS runtime evidence and isn't marked down for it. Ties go to User Value first; Most Creative = top Innovation.

**Gate:** passes the viability screen easily. **Credibility flags (all judges):** (a) every image is a labelled mock-up; (b) "Proof Score", "fingerprint" and "seen at home" have no insurer-side standing yet, because a hash kept on the user's own NAS proves nothing to a third party unless it was sent somewhere first; (c) a 28.6k-word package (SKILL.md alone is about 4.3k words) is a reliability risk on test day.

## J1: UGREEN product manager (what sells NAS)
| Criterion | Score | Confidence |
|---|---|---|
| User Value | 8 | high |
| Innovation | 7 | med |
| Technical Quality | 7 | med |
| NAS Fit | 9 | high |
| **Total** | **31/40** | |

Rationale: a strong "why keep a decade of photos on a NAS" story: private photos turn into money, with no cloud involved. But the hero is a burglary claim, which most buyers face maybe once a decade. The £4,598 underinsured finding works on day one for every household, and right now it sits in gallery slot 1 as a supporting beat.
**Top 3 for cash if:** the Round 2 video shows the before-loss finding live on a real iDX6011 Pro in under 30 seconds. **Dismiss if:** it reads as an insurance-paperwork tool with a 4-approval friction tax.
**Most ambitious change:** pivot the hero from "claim" to **"What could you prove if the house burned tonight?"**, a one-sentence household readiness audit. It gives a £ figure that's provable, a £ figure that isn't, the over-limit items, and the 3 photos to take this weekend. Claims become the safety net, not the headline.

## J2: Devpost "Most Creative" judge (200 entries in)
| Criterion | Score | Confidence |
|---|---|---|
| User Value | 7 | med |
| Innovation | 8 | high |
| Technical Quality | 6 | low |
| NAS Fit | 8 | med |
| **Total** | **29/40** | |

Rationale: most entries are "search my photos" or "summarise my docs." Two ideas here I haven't seen: the **Possession Timeline**, a month strip of an object seen at home, and **Room Recall**, which inventories a lost room from background objects in birthday photos. Both are true cross-domain inventions. They're buried, though. The About opens with "builds a home inventory" (inventory apps exist), and Room Recall is the 3rd bullet and gallery image 3, labelled "a separate test."
**Top 3 / Most Creative if:** the first 5 seconds of every artifact show "your photos remembered what you forgot." **Dismiss if:** I skim it as an inventory app with extras.
**Most ambitious change:** make **Room Recall the product**: zero-setup, retroactive inventory, built after the loss from photos you never meant as evidence. Extend it into a **whole-home walk-through**: room by room, "+ items you never listed", with a £ total of what memory alone would have missed. One striking number ("photos found £1,840 you forgot") beats four features.

## J3: Skeptical UGOS platform engineer
| Criterion | Score | Confidence |
|---|---|---|
| User Value | 7 | med |
| Innovation | 7 | med |
| Technical Quality | 6 | med |
| NAS Fit | 8 | high |
| **Total** | **28/40** | |

Rationale: the catalog work is careful: every undocumented parameter has a fallback. That is also the problem. The whole pipeline rests on five unverified assumptions, 33 actions and very long child instructions, some asking for 10+ calls in one delegation. The 274 scorer checks test author-written fixture outputs, not the orchestration. Vision recall of background objects (the Room Recall hero) is the least likely thing to work as described.
**Top 3 if:** test day runs T1, T9 and T13 end to end with announced approval counts matching the real prompts. **Dismiss if:** the first `search-picture` returns empty and the run spends the demo inside fallback branches.
**Most ambitious change:** add a **self-calibrating "Probe" mode**. On first run, the Skill runs the five first-hour checks itself on a known photo/receipt and records which parameter formats, GPS fields, scene search and approval granularity this NAS supports. Then cut SKILL.md to a ~1.5k-word core. This turns the biggest Round 2 risk into a feature: a Skill that adapts to firmware it has never seen.

## Panel consensus
Mean **29.3/40**. Credible finalist, not yet a cash lock. Tiebreak (User Value 7.3) is the weak spot because the hero event is rare. All three, independently: strong engine, wrong framing. Lead with a universal moment (J1's readiness audit, or J2's "photos remember the room"), and prove it runs (J3's Probe).
