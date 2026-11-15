# r14-research: RESEARCHER report (accessed 2026-11-09 11:25 to 12:00 GMT)

## 1. Verdict
There is no new official guidance since 2026-11-07. The kit is unchanged and the gallery is still unpublished. One rival claim-pack entry is public, and it is simpler, more first-person and easier to demo; ours is the only public entry that rebuilds rooms from photos. That one feature is the entry's moat, and also its biggest Round 2 risk.
Upside: recent on-device AI winners all show *measured* local-model behaviour plus one vivid human case. Before the deadline we should add evidence about the model, not more prose.

## 2. Findings

**F1 · high · PDF answers + about.md (the voice).** The Resources FAQ is live and confirmed word for word: "Our advice: be human where it counts. Many projects now sound the same because AI wrote them. Judges want to hear your ideas in your own words… Where we recommend you skip AI: Naming your project; Writing your text description and PDF answers; Coming up with your core idea" (https://ugreenhackathon.devpost.com/resources). Our PDF disclosure says AI was used "for drafting and review assistance on … this proposal". This is honest, but it invites a voice penalty. It is advice, not a rule. Confidence: high (this is verbatim).

**F2 · medium · Official channels: nothing new.** /updates has a single post, "Join the UGREEN Community & Enter the Hackathon Giveaway" (11 days old). None of the /forum_topics questions has an organiser reply, including "Three more questions on Skill triggers, write approvals and models", "Three clarifications on Round 1 (image extraction, word limit, video)", "Proposal PDF inclusions" (diagrams) and "Two technical questions: gateway approval scope…". The starter kit still links uliya-skill-kit-0.7.3-en.zip, and its SHA-256 `cf557e5a…e1b3` is byte-identical to our /workspace/work/ugreen/kit.zip. So scheduling, write approvals, the vision model and ug-document on JPG remain undocumented. Our "pending NAS validation" framing is still correct. Confidence: high.

**F3 · medium · ZIP contents: README is a conflict, keep it out.** The starter kit calls README.md "Recommended", and the Devpost form hint says "Include your manifest, source code, dependencies, README, and disclosures". The Official Rules, however, allow only SKILL.md plus references/*.md: "Separate manifests, scripts, executables… must not be included". The rules also say they prevail over form text. Our ZIP (16 .md files, no README) follows the Rules. Do not add a root README. Confidence: high.

**F4 · high · Closest competitor: "Claim Evidence Pack for UGREEN AI NAS" (Moch Virgiawan Caesar Ridollohi, verified entrant page, started 25 Oct) https://devpost.com/software/claim-evidence-pack-for-ugreen-ai-nas.** It is a 5-step file→policy→receipts→photos→pack chain. Where it does better than us:
- The deliverable is "what the insurer asked for and the pack does not contain".
- A wrong-address policy triggers a stop.
- Surveillance is deliberately avoided so the one-day demo cannot fail on missing footage.
- The voice is first-person and plain ("My first draft ran to 720 words").
- The checker was run on the extracted ZIP.

It has no pre-loss inventory, no Room Recall and no possession timeline. Confidence: high (from their page).

**F5 · medium · Other overlap (entrant status as stated).**
- (a) `omni-claim-guardian`, GitHub kevin9327/UGREEN_AINAS2026, *no Devpost page found*: surveillance with "recognized identities, and vehicle plates", SHA-256 digests, a claim dossier. Our SHA-256 fingerprint is therefore **not unique**, but our refusal of face and number-plate recognition does set us apart.
- (b) A UGREEN Community post by "jon_andrei04" (29 Oct, *identity and submission unverified*; please check this is not Olly's own post): "finds household belongings in a user's existing photo library and pairs them with receipts". That is our core idea, conceptually.
- (c) Adjacent verified entrants: Receipt Vault Reconciler, Paper Trail, Medical Bill Checker ("All five delegation states are handled… 0 errors, 0 warnings") and Family Medicine Register ("uliya-skill-kit 0.7.3 static check with zero errors"). **Our "checker 0/0" claim is table stakes, not a differentiator.**
- (d) Better evidence practice: One More Shot ran "local Qwen text-evidence tests" on controlled photo sets. Import Google Takeout metadata cites UGREEN's own docs to prove the gap is real. Confidence: medium.

**F6 · medium · Native UGOS features compete with our pitch.** The AI NAS page lists "OCR Text Recognition: Search inside receipts or notes by amount, location, or date", "Image Recognition… faces, scenes, and objects", "Custom Categories… objects" and "Custom Learning: Train your AI album on new objects with just a few uploads". It also notes that on-device AI is "optimized for English, German, Japanese, and Chinese" (https://ai.ugreen.com/pages/ugreen-ai-nas-feature-introduction). A judge may read "finds receipts by their text" as something the NAS already does. Our differentiation has to be the *proof logic*: ownership vs value, seen-at-home, policy limits and Room Recall. Search is not the differentiator. The same page confirms the hardware: iDX6011 Pro, Intel Core Ultra 7 255H, 96 TOPS, built-in local LLM. Confidence: high.

**F7 · info · Verified winners of comparable contests and what transfers.**
- *Arm AI Developer Challenge* (Devpost, Feb 2026, 142 submissions), https://newsroom.arm.com/blog/arm-ai-dev-challenge. 1st: **Chuck'it**, on-device "organize and semantically search anything you save… without sacrificing privacy". 2nd: DreamMeridian (offline GeoAI for field workers) and InstaMeme. The judges' stated themes were "privacy and trust by default", "operate in real-world conditions where connectivity is unreliable" and performance as a feature. Criteria included "wow factor".
- *Google Chrome Built-in AI Challenge 2025* (1,300+ submissions), https://developer.chrome.com/blog/ai-challenge-winners-2025. The "Most helpful" winners were Nutshell (hands-free browsing for users with motor disabilities) and AAC Board AI ("privately and offline"). Trail won with an offline trail companion. Judges cite "functionality, your videos, and code".
- *OpenAI Open Model Hackathon* (gpt-oss, 2025), https://openai2025.devpost.com/updates/37529-and-the-winners-are. Best Overall was RoboChef, a physical demo with a live progress UI. Malek Gharsallah won Best Local Agent and For Humanity (LinkedIn self-report, so treat as entrant-reported).

What these winners share: a narrow, named sufferer in a hard moment; offline/private use as the *reason* the product exists; a demo video showing real output on the real device; and one "wow" moment. Our Room Recall-after-fire fits this pattern exactly, but only if it visibly works.

## 3. Highest-upside feasible improvement
**Measure Room Recall's vision step on a local open VLM before the 16 Nov deadline, and report the numbers truthfully as an off-NAS pre-test.**
- Run the exact SKILL.md vision-vlm prompts on the existing synthetic room scenes (plus about 20 new ones with known contents, clutter and partial occlusion) through a small local model (for example a Qwen2.5-VL 3B/7B class model on CPU).
- Score per-room object recall and false adds against ground truth.
- Tune the prompts and the "unsure" threshold on the result.
- Put one line in Q8/Q9, e.g. "Off-NAS pre-test on a local open VLM: X of Y background objects recalled, Z false adds; NAS model pending". Use only real figures.

Why this is the top move:
- It turns the core innovation from a claim into evidence, which helps Technical Quality and Fit & Validation.
- It de-risks the Round 2 demo.
- It matches what One More Shot is already doing.

Effort: 1.5–2 days (sandbox CPU inference may be slow; confirm the model licence and disclose it in Q10). Risk: the results may be weak. If so, they still show where to reduce Room Recall's scope, for example to large objects only. Never present them as NAS results.

## 4. Urgent fixes (before 2026-11-16 07:45 GMT)
1. Olly personally rewrites the 10 PDF answers and the Inspiration section in his own voice (F1). Keep the facts and drop the polish.
2. Q3/Q6: one sentence on what UGOS already does (receipt OCR search, object albums) and what Still Home adds on top (F6).
3. Don't lean on "checker 0/0" or "SHA-256" as differentiators. Lead with Room Recall + Tonight Check (F5).
4. Keep README out of the ZIP (F3).
5. Consider the competitor's demo-reliability logic: make sure the test-day plan never depends on camera events (security-monitor-agent stays optional).

## 5. Unknowns
- The full field is unknown because the gallery is unpublished. Only search-indexed project pages were seen; the strongest rivals may be private until judging.
- The identity of jon_andrei04, and whether omni-claim-guardian was submitted.
- Organiser answers on triggers, write approvals and the vision model are still absent.
- The judges' names and the iDX's default local model are not published for the global edition. A DoNews piece names Seagate, Intel and Qwen experts as judges, but for the separate Chinese edition: https://www.donews.com/news/detail/4/6769852.html.
