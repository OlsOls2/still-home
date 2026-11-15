# Round 11 · User panel (SIMULATED proxies, not real users)

Six simulated users, built from `review/round11/frozen/` (about, captions, images, PDF, SKILL.md v2.3.0 + references). Not real research.

## Verdict
SIMULATED: the burglary-morning flow is the strongest, calmest part and wins trust from stressed and older users. Appeal is narrow, though. Every public artifact is in £, about one house, after a disaster, so renters, US users and landlords don't see themselves in it, and nothing brings anyone back between disasters.

## Simulated personas (try first → confusion → trust → abandon → "I'd buy a NAS for this")
1. **Priya, UK, burgled last night, non-technical.** Tries "we were burgled, laptop and watch gone". Confused by "fingerprint", "4 approvals", "baseline". Trusts the first-hours checklist and insurer-deadline date. Abandons if there's no inventory yet and photo indexing is "not ready". Buy line: "a claim letter ready before the insurer's call."
2. **Jordan, US renter, NAS full of phone photos.** Tries "am I underinsured?" Sees £ and "specified", assumes UK-only. Abandons when the policy is an emailed PDF it can't read. Buy line: "photos I already have become renter's-insurance proof automatically."
3. **Sam, parent and photo hoarder (40k photos, 3 accounts).** Tries "make a list of everything". Confused that a partner's photos are excluded, and by the 30-photo cap. Trusts Room Recall finding unlisted items. Abandons if the first run says "not processed this run" too often. Buy line: "my family photos quietly double as insurance."
4. **Alex, privacy-focused homelab user.** Likes no face recognition, GPS discarded, SHA-256. Unsure whether vision runs locally or in the cloud. Abandons if a cloud model is the default with no per-run warning. Buy line: "an insurance-grade inventory with zero cloud."
5. **Margaret, 74, low vision.** Screen-reader ordering is good; the gallery's thin grey text and long pickers aren't. Trusts the printable one-page summary. Abandons at multi-approval prompts she can't read. Buy line: "my son can check my inventory is up to date."
6. **Dev, landlord, 3 lets.** Tries "inventory for Flat 2". Unsupported (one home, one inventory). Abandons immediately. Buy line: "dated check-in vs check-out condition evidence per property for deposit disputes."

## Findings
| # | Sev | Finding | Evidence | Conf. |
|---|---|---|---|---|
| F1 | High | Public positioning reads UK-only, though the Skill supports US terms | Captions, gallery and PDF all in £; US terms only in conversation.md | High |
| F2 | High | No recurring value: the main use is after a loss, which most users never have | Renewal Watch is yearly; refresh is user-initiated (policy-check.md:91) | High |
| F3 | High | Landlords/multi-property unsupported | One home place, one `HomeInventory`; no property field | High |
| F4 | Med | Renters hidden | "Renter" category in SKILL.md; absent publicly | High |
| F5 | Med | NAS-loss paradox weakens trust ("the NAS burns with the house") | edge-cases.md:67; relies on user emailing a copy | Med |
| F6 | Med | Jargon leaks into the public face | "fingerprints", "4 approvals", "Quick pack" in about/captions | Med |
| F7 | Med | Family-account blind spot | Only own account + shared folders (conversation.md) | High |
| F8 | Low | Low-vision legibility of mock-ups | Grey monospace labels on cream (gallery-1/2) | Med |
| F9 | Low | Cloud/local model default unclear to privacy users | disclosures.md: "whichever model… set to use" | Med |

## Single highest-upside improvement
**Reposition from "claim pack after a disaster" to "Proof Ready, all year, for any home you own or rent", with a quiet monthly "Proof Check".** Monthly it reports only the change: "2 new purchases found with receipts, 1 item not seen at home for 6 months, Proof Score 83→88%". Add a **Property** label so one NAS can hold several inventories (home, a let flat, a parent's house). Add a **Move-in / Move-out condition record** mode for renters and landlords: dated room photos at check-in compared with check-out, using the existing Room Recall comparison. Make headline examples region-neutral (show £ and $ side by side, "scheduled/specified items").
- **Why:** it turns a once-in-a-decade tool into a monthly habit. It opens up renters, landlords and US users. It reuses Room Recall before/after, the baseline and the refresh diff.
- **Effort:** Medium (one mode reference, a property field, a refresh-diff message, a schedule if UGOS allows it, otherwise prompt-on-refresh). Copy rework: Low.
- **Risk:** Medium. Late scope creep on untested paths. Tenant privacy (room/object photos only). Could dilute the burglary story unless it stays the hero.

## Urgent fixes (low effort)
1. Say "UK and US wording" and "renters too" in about-short.md and one caption. Add a $ example.
2. Swap jargon publicly: "fingerprint" becomes "tamper-check", and lead with "a claim letter in minutes" ahead of "4 approvals".
3. Answer the NAS-loss fear in one line: "Saves a one-page copy you can email or print, so it survives if the NAS doesn't."
4. State the default model (on-device vs cloud) and warn on every run when it's cloud.
5. Raise contrast and size of the mock-up labels.

## Unknowns
- Whether UGOS lets a Skill run on a schedule or trigger on new photos. This decides the shape of the recurring feature.
- Real photo-index quality on everyday phone libraries (no NAS run yet). Room Recall's usefulness depends on it.
- Whether a burgled user would turn to a NAS assistant that morning at all.
