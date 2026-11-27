# R17 Researcher: competitors, finalists and UGREEN priorities
Accessed 2026-11-27, 20:35–21:15 GMT. Raw data: `/workspace/work/ugreen/review/round17/finalists/` (`profiles.json`, `pick.txt`, `proj/<user>.txt` = the finalists' Devpost page text).

## Verdict
Still Home is a **confirmed finalist**. One of the other 29 finalists, **Already Owned**, is a near-twin of Room Recall plus the claim pack, and it is backed by a real personal flood claim, recall measured on 1,749 real photos, a live demo and a video. Room Recall is **no longer unique among finalists**.
The cash edge is to be the entry with **real-home numbers measured on the iDX6011 Pro**, and to lead with what Already Owned lacks: the Tonight Check against your policy limits, and "seen at home N of 12 months".

## Findings

**F1 · CRITICAL · The finalist list is out, and Olly is on it (verified).** UGREEN Community post "🎉 Meet the Top 30 Finalists!" (UGREEN NAS official, 2026-11-27 12:00) lists Devpost usernames, `ollymcbride4` among them. Source: https://community.ugreen.com/nas/pagesD/shop/search?keyword=%23Hackathon (the post is in the feed at https://community.ugreen.com/nas/). Invitation emails with the **assigned test day, login details and the final submission link** go out today; the test window is 28 Nov–4 Dec PT (https://ugreenhackathon.devpost.com/updates/47894-judging-extended-new-winner-announcement-date). The Devpost gallery is still unpublished (https://ugreenhackathon.devpost.com/project-gallery). Confidence: high.

**F2 · CRITICAL · The closest rival is a finalist: Already Owned (JonathanSolvesProblems), verified.** https://devpost.com/software/already-owned-insurance-claim-proof-from-your-nas-photos (page says it was submitted to UGREEN Hackathon 2026; it has a YouTube video).
- Flow: you walk the room recording a voice note. The NAS transcribes it, finds each named item in photos from before the loss, then "shows you belongings in those same photos that you never mentioned". That is Room Recall's hook.
- Claim folder: a proof level per row, SHA-256 and capture time per exhibit, and a read-back after save. A weekly ledger in which "the date an item was first recorded is evidence in itself".
- Evidence: the author's own June 2026 flood claim (27 items, $10,915 CAD). On his real library, using qwen3.5:4b as a stand-in, it proved **13 of 22 items ($6,945)**, 15 on a second pass, with 38 of 84 cited photos wrong. A scripted-NAS rehearsal passed 140 of 140 checks, an injected receipt was ignored, it cites Farmers, Insurance Journal and NYT, and it has a browser demo.
- His stated test-day plan: rerun his real claim on the NAS, target ≥15 of 22.
- What it lacks next to us: policy single-item and valuables limits, Proof Score and "this weekend" actions, the months-seen-at-home strip, renewal diff, UK/US renter framing, and the burglary fast lane. It uses five of the six expert agents (adds audio transcription), so it is the stronger AI NAS Fit showcase.
Confidence: high, from their page.

**F3 · HIGH · Other finalists in or next to our niche (all verified as UGREEN submissions).**
- Home Inventory Ledger (gowtham0992), https://devpost.com/software/home-inventory-ledger: links photos to receipts, keeps the user's decisions across updates, 32 local tests, Apple Vision OCR pre-test. Narrower than us.
- Household Emergency Dossier (hhyurdagul), https://devpost.com/software/household-emergency-dossier: papers plus a photo contents inventory, **confirmed receipt totals set against each stated contents limit**, flood and fire exclusions quoted, a draft claim card. Our limit check is therefore not unique.
- Exhibit A (alschr0806), https://devpost.com/software/exhibit-a-gsqhuz: a "prove it" case file (Proven/Supported/Missing, timeline) built from a real deposit story.
- Evidence and integrity cousins: Extortion Case Hub, RawTrace, Consent Recall Map, Word for Word, Shoot-to-Delivery.
- Field shape: 30 finalists. About 9 family-memory, archive or backup entries (Say It Again for ALS, Ask Grandma, Before It's Gone, Heirloom Cookbook, Chaabi, Which Year, Last Copy, Unplugged, Cloud Escape), about 9 proof or evidence entries, 4 photographer workflows, and a few document and privacy entries.
- Pattern among finalists: a first-person, real stake plus measured numbers. Already Owned, Unplugged ("91.4% of bytes… 46.2% of irreplaceable files"), Say It Again (a father-in-law with ALS).
Confidence: high for which entries are finalists, medium for the category counts (my own tagging).

**F4 · HIGH · Our proof is all synthetic.** Every result on Still Home's page reads "Synthetic data", and the run-sheet, test plan and video script use only the synthetic fixtures. Already Owned is about to put real-claim numbers on the NAS. On User Value, the first tie-break, a judge will likely trust "my flood, my photos" over "Sam's synthetic home". Confidence: high.

**F5 · MEDIUM · What UGREEN wants (verified).**
- "You don't need to build the most complicated Skill. We're looking for ideas that make AI NAS genuinely better" (https://ai.ugreen.com/pages/ugreen-hackathon).
- Technical FAQ (Community, 5 Nov): no scheduling or triggers; all vision and document processing runs on the device; approval is per call, and "Always allow" covers a parent folder.
- Strategy: its listing document plans to open UGOS to developers in 2026–27 and later an "AI assistant for complex skills execution" plus "cross-camera tracking". HomeAgent is presented as a privacy-first local hub with SynCare cameras (https://insidechinaai.com/ugreen/, 27 Nov, citing the HKEX application proof).
- Partner agents (Tencent Marvis, WorkBuddy) do file and video retrieval with second confirmation for writes (https://www.lulian.cn/news/tag/lvlian).
- Judges are not named for the global edition. The rules allow "automated AI-driven analysis", with final decisions by humans.
- A camera-data question in the Community (Chikiboy, 10 Nov) has no visible answer, so keep cameras optional.
Confidence: high on the quotes, unverified on how the judges weigh them.

**F6 · MEDIUM · Past winners (verified in R11 and R14, not re-fetched).** Arm AI Dev Challenge (https://newsroom.arm.com/blog/arm-ai-dev-challenge), Chrome Built-in AI 2025 (https://developer.chrome.com/blog/ai-challenge-winners-2025) and OpenAI Open Model (https://openai2025.devpost.com/updates/37529-and-the-winners-are) all rewarded one vivid human case, privacy or offline use as the reason the product exists, and real output on the real device. No previous UGREEN global contest exists. The parallel China edition (with Seagate, ¥34k prizes) promises Skills Hub listing for top entries (https://www.lulian.cn/news/tag/lvlian).

## Single highest-upside feasible improvement
**The "Olly's real room" measurement, run on the NAS.** This is the only move that answers F2 and F4 head-on.
1. **Before test day (about 3 h).** Pick one real room in Olly's home and hand-count its contents as ground truth, say 20–30 items. Export 150–300 ordinary phone photos from the last 12 months with dates kept. Exclude faces, documents and screens showing addresses. Add 3–5 real receipts or order screenshots.
2. **On test day (about 40 min).** Upload that set to the test NAS. Run Room Recall on that room and a Tonight Check on 5 real valuables, then record:
   - items found / hand count
   - candidates the user rejected
   - "seen at home" months per item
   - minutes taken, on the NAS local model
3. **Video and docs.** One 10-second real segment after the synthetic story: "My own living room, on this iDX6011 Pro: X of Y things found from everyday photos, Z rejected, nothing left the NAS." Add one row to validation.md.

This beats Already Owned on its own ground: their numbers come from a laptop stand-in, and "Recall on a real NAS is not measured yet". It also turns our unique parts (limits, the seen-at-home strip) into real output.
- **Effort:** about 4 h in total.
- **Risk:** medium.
  - The numbers may be weak. Report them anyway and cap the scope, for example to large items only.
  - Privacy. GPS points to his home, so never show coordinates. The data must stay out of the ZIP ("no real personal data"). The NAS is reset after the day.
  - Upload time eats into the single test day, so prepare the folder in advance.

## Urgent fixes
1. **Today:** Olly checks the Devpost email address (including spam) for the test-day email. His day could be 28 Nov PT. Back up everything before that day ends.
2. Never claim Room Recall is the "only" one of its kind (the current About copy doesn't). Position it as "the room you'd list, and what you'd forget, plus your policy's limits before a loss".
3. Add one honest line to the Q&A or docs, ready for when a judge compares us with Already Owned: we start before any loss (Tonight Check, limits, months seen at home) and don't need a voice walk-through.
4. Keep the test-day plan camera-free (F5).

## Unknowns
- Each finalist's assigned test date and Round 2 content. Already Owned's final numbers.
- The judges' identities, and whether the same panel scores both rounds.
- How the scores and tie-break will separate the two insurance-proof finalists (at most one probably places).
- Whether the iDX6011 Pro's recognition index tags household objects well (ours is unmeasured, and so is theirs).
