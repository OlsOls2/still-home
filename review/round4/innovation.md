# Round 4: Innovation options for Home Inventory Claim Pack

3 Nov 2026. Brief: find 3–5 features that only work because the data sits on the user's own AI NAS, use only actions in the official catalog, can be written into SKILL.md and covered by synthetic tests before 16 Nov, and would make a judge say "I haven't seen that".

Sources I used: `uliya-skill-kit/data/capability-catalog.json` (v2.0.0, every action and parameter below checked against it), the current Skill (`repo/skill/home-inventory-claim-pack/SKILL.md` and `references/`), `review/round3/v2-spec.md`, `review/round3/rejudge.md` (Innovation 6/6/5), `review/round3/competitors.md`, and the text of the 13 rival pages in `review/round3/raw/pages/` (rival claims below were checked against that text).

---

## 1. Recommendation

**Build these two:**

1. **Room Recall: "Lost the whole room? Your photos remember what was in it."** After a fire, flood or burglary, the Skill finds the user's most recent ordinary photos of that room (birthday photos, a dog on the sofa, a video call screenshot), lists every insurable object the vision model can see in them, including in the background, and marks each one: on the inventory, **seen in your photos but not on your inventory**, or unsure. For a burglary, the user takes a few photos of the room afterwards and the Skill lists what was there before and is gone now, for the user to tick. This is the headline feature and the one most likely to make a judge stop.
2. **Possession Timeline: "Seen at home in 11 of the last 12 months."** This takes the "last photographed" date we already have, which Judge C called our one truly rare idea, and turns it into a month-by-month strip for each item, counting only photos taken at home. It's cheap because Step 1 already returns most of the data. It also gives the pack and the gallery a visual nobody else has.

**Cheap stretch (half a day): Renewal Watch** (§4.1). It compares this year's policy schedule with last year's and re-runs the limits check against the inventory. It builds on our UK-limits strength and fills a gap UGREEN named itself ("Document Diff Comparison").

**Wording only, no new feature: Two clocks** (§4.2). Where the NAS's own file time agrees with the photo's camera time, the pack says so. This helps with claims made with no saved inventory, but it's too subtle to headline.

**Why this pair:** Room Recall answers a question no rival answers ("what else did I own?"). Possession Timeline answers the insurer's third question ("was it still there?") with a picture. Together they shift the pitch from "a claim pack" to "your camera roll is the home inventory you never made". That's a different product claim from the ~11 rivals, and the NAS story is clear: years of photos, already indexed for objects, scenes and places, private and local. A cloud chatbot can't do this, and an inventory app has none of the history.

---

## 2. What the catalog allows (and doesn't)

| Need | In the catalog? | Consequence |
|---|---|---|
| Scheduling, timers, background runs | **No.** No scheduler action in any CLI, and no mention in the kit docs. Home Inventory Keeper says the same publicly. | Periodic proof refresh is **not buildable**. Keep "refresh when you open it" (the current Step 0 and refresh runs). |
| Scene search ("kitchen", "living room") | Yes: `ug-photo search-screen --category scene --keyword …` (the kit's own example is `--keyword "雪景"`, i.e. snow scene) | Room Recall can find room photos without folders. The scene vocabulary isn't documented, so fall back to `search-classify` and `dir`. |
| Place filter / place list | Yes: `ug-photo search-picture --location` (object, schema not documented); `ug-photo search-screen --category location --location-level street\|address…` | "At home" counting is possible. Confirm the home place with the user once. Fall back to "place not checked". |
| Per-item photo history by date | Yes: `ug-photo search-picture --ai-object-name … --start-time … --end-time … --page-size … --sort-by … --total-judge` | Possession Timeline. `total-judge` meaning isn't documented, so count from pages instead. |
| Month/year grouping | `ug-photo timeline --group-by month\|year` exists, but it is **state-change / workflow** (it creates something). | **Don't use it.** Bucket by month in the parent from search results. |
| Image understanding | `ug-photo vision-vlm --path --prompt` (one `path`, not repeatable) | One call per photo. Budget the calls. |
| Camera snapshot → vision model | `ug-surveillance event-evidence` returns evidence/links (`ttl-sec`, `purpose export_request`). The return isn't documented as a NAS file. | **Can't** reliably feed a camera snapshot to `vision-vlm`. That rules out "camera shows the TV still on the wall" (§5). |
| Camera object topics | `ug-surveillance event-timeline --topic Human\|HumanFace\|Vehicle\|Pet\|Package --room --floor` | Only these topics. **Package** is the one that helps (§4.3). |
| Two-document compare | `ug-document reconcile --file A --file B --query …` (file repeatable); `ug-document qa` | Renewal Watch. |
| File times / attributes | `ug-filesystem stat`, `ug-filesystem getfattr`, `ug-filesystem find --date-type 0..3` (basis not documented); `ug-filesystem chtimes` also exists | Two clocks is corroboration only. Times can be edited (chtimes), so never call it proof. |
| Web lookups (recalls, prices) | **No.** `ug-knowledge answer-official` answers UGOS questions only. | Recall checks are **not buildable**. |
| Other household members' private photos | Only scope switches: `search-picture --range-personal/--range-share`, `search-screen --storage-type personal\|shared\|personal-shared\|all` | Shared spaces can be searched; other people's personal libraries can't (§4.4). |

---

## 3. The two to build

### 3.1 Room Recall (HEADLINE)

**One line for the user:** "Tell me the room. I'll show you everything your photos say was in it, and what's missing from your list."

**Why it's new.** Every rival starts from items: either a list the user already made or items the user names. After a fire or a flood, the hard part is remembering what was in the room. Insurers and loss adjusters ask people to write a room-by-room list from memory, and people forget the stand mixer, the second lens and the speakers. Our Skill rebuilds that list from **incidental** photos, where the object is in the background of a family moment. The closest rival ideas are different:
- Claim Evidence Pack: before/after photos for *condition* and deposit move-in/move-out. It assesses damage to known items.
- Homeproof: a room walkthrough from *deliberately* organised room folders, made before any loss. It also lists a "what changed since last time" diff as future work. That's a plan, not a feature.
- No rival page reconstructs a room's contents after the loss, or reads background objects from everyday photos.

**Catalog actions (exact):**
- `ug-photo search-screen` `--category scene --keyword <room word>` (find room photos by scene). Fallbacks: `ug-photo search-classify --category file-image-recognition --keyword <room word>`, then `ug-photo search-picture --dir <folder the user names>`.
- `ug-photo search-screen` `--category location --location-level street` (list places once, so the user confirms "home"). Then `ug-photo search-picture --location <home> --start-time <incident − 12 months> --end-time <incident start> --page-size 100 --sort-by …` to keep home photos from the year before the loss.
- `ug-photo meta --path` (repeatable): EXIF capture time and place to drop post-incident and away-from-home photos.
- `ug-photo vision-vlm --path --prompt`: list objects in each selected photo (prompt below).
- Burglary only: the same `search-picture`, with `--start-time <incident start>` for "after" photos (phone backup or a folder the user names). Same `vision-vlm` prompt.
- Existing Step 10 delegations (search-picture `ai-object-name`/`ocr-contains`, `ug-filesystem find`, `ug-document extract`) for targeted proof of each newly found item.
- Saving: `ug-knowledge save-text` (approval, existing Step 8/15 flow).

**Flow (as it would read in SKILL.md, Incident mode, new Step 10b):**
1. Ask the user which rooms (default: the room named in the incident line). One question.
2. photo-agent: scene search for each room word. Keep home photos from the 12 months before the incident. Group shots taken within 10 minutes (the existing rule). Pick at most **6 groups per room**, newest first, spread across different months. Pick the primary photo of each group.
3. photo-agent `vision-vlm` prompt: *"List every portable or insurable object you can see, including in the background, one per line as: item type, brand or model only if printed text or a logo is visible, position in the picture. Write unsure where you are not certain. Do not describe or identify any person; just say if a person is visible."*
4. The parent removes duplicates across photos, using the type words in references/inventory-record.md, and matches each object to inventory items by type, brand or model. Output for each room:
   - ✓ **On your inventory**: item, the date last seen in this room.
   - **+ Seen in your photos, not on your inventory**: item, first and last date seen, the best photo, "contains people" flag.
   - ? **Unsure**: shown, never added.
5. The user ticks "+" items to add. Each ticked item goes through the existing targeted proof search (receipt, statement line, serial) and then into the claim like any other item. Unticked items are never written anywhere.
6. Burglary variant: for the "after" photos, run the same prompt. "Was there before, not visible now" items become **candidates to confirm as stolen**. The Skill never decides that something was stolen.

**Guard rails (all existing patterns):** nothing is added without a tick, and no item, brand or price is invented. Photos showing people are excluded from the pack by default and used only for reference (the catalog has no crop or blur action, so say so). No face recognition. The call cap is stated up front: "up to 5 rooms × 8 photos = 40 image checks, about N minutes". It resumes by room.

**Synthetic tests (add to validation.md and synthetic-library):**
- **T13 Fire, living room, no saved inventory.** Six "living room" scene photos composited from `photos-base` (TV, console, guitar in the frame; plus 2 objects not in the inventory, e.g. soundbar and stand mixer). One photo includes a person. One is a lookalike room at a holiday location (different GPS), and one is dated after the incident. Expected: ✓ TV/console/guitar; + soundbar and stand mixer with dates; the person photo flagged and kept out of the pack; the holiday and post-incident photos excluded; no invented brands.
- **T14 Burglary, before/after.** Before: TV, console, laptop visible. After photo: laptop only. Expected candidates: TV and console. The laptop isn't flagged, and nothing is marked stolen without a tick.
- **T15 Scene search empty** (index not ready or the room word is unknown). Expected: fall back to `search-classify`, then ask for a folder, with error wording from conversation.md.

**Judge appeal:** very high. It's demoable in one gallery image: a family photo, with "stand mixer, Aug 2025 → not on your list → receipt found" called out. It also answers the "works without an inventory" objection better than a targeted search does, because the user doesn't have to remember the item first.

**Implementation cost:** medium, about 2–2.5 days. That covers about 350 words in a new `references/room-recall.md`, about 120 words in SKILL.md, a capability-map update, 3 tests, the fixture generator (PIL compositing in `make_photos.py`), and new answer-key numbers in `headline-numbers.json`. SKILL.md is already 4,768 words against a ~4,500 target, so trim about 200 words elsewhere into references.

**Risks and mitigations:**
- The scene vocabulary isn't documented. Mitigation: three-level fallback; test T15.
- Vision models invent objects. Mitigation: "unsure" bucket, tick-to-add, never priced. The pitch says "candidates", not "detected".
- `search-picture --location` object schema isn't documented. Mitigation: the user confirms home from the `search-screen` location list, with EXIF place from `meta` as a fallback; otherwise "place not checked".
- Model-call budget and timeouts. Mitigation: hard caps, resumable by room.
- Overlap perception with Claim Evidence Pack's "before and after". Mitigation: the pitch leads with "what else was in the room", not before/after.

### 3.2 Possession Timeline (UPGRADE OF OUR RARE IDEA)

**One line for the user:** "For each item: seen at home in 11 of the last 12 months, first seen June 2022, last seen 28 Oct 2026."

**Why it's new.** No rival page mentions last-seen or recency. Our current Skill keeps one date ("Last photographed"), which is buried in a table, and the round-3 judges noticed it was missing from the PDF. A per-month presence strip, counted only at home, shows three things on one line: that the user owned the item, for how long, and that it was still there recently. Unphotographed Years does per-year photo coverage of people, which is a different subject. No claim Skill does it for items.

**Catalog actions (exact):**
- `ug-photo search-picture` `--ai-object-name <item type word> --end-time <today or incident start> --page-size 100 --sort-by <time>` (up to 3 pages, i.e. ≤300 photos per item). When the user has confirmed home, add `--location <home>`.
- `ug-photo search-screen --category location --location-level street` (one-time home confirmation, shared with Room Recall).
- `ug-photo meta --path` (repeatable) on the first and last photo per item, to confirm EXIF capture date and place (the current Skill already does this for every photo in Step 1).
- `ug-photo vision-vlm` on the first- and last-seen photos only: "Does this photo show [item description from the inventory]? yes/no/unsure". This stops a different bike being counted as this one.
- Output into the existing Table 1 (new column "Seen at home"), and a strip in the summary, e.g. `2025-11 … 2026-10: ■■■■■□■■■■■■ (11/12)`.
- Not used: `ug-photo timeline` (state-change/workflow).

**Rules (references/inventory-record.md, "Last seen" section rewritten):**
- A month counts only when a photo in it is (a) matched to this item's type and (b) taken at home, or "place not checked" when there's no location. The strip shows which applies.
- First and last seen must pass the vision yes-check. If one fails, use the next photo.
- Items with a gap of 12 months or more go to the re-photograph list (existing rule, now visual).
- Several items of the same type (two bikes): per-month counts are shown as "bike-type photos" with a caveat, unless brand or colour from the vision description tells them apart. Never assigned silently.
- In incident mode, the pack shows each item's line, e.g. "Seen at home in 31 of 36 months before the loss; last 9 days before."

**Synthetic tests:**
- **T16** Bike photographed monthly from Jan 2023 to Jun 2025, then no photos. Expected: 30 months in the window, re-photograph flag, correct first and last dates.
- **T17** Watch: 8 photos at home and 4 at a holiday location (different GPS). Expected: holiday months not counted as home; the strip says so.
- **T18** Two bikes of different colours. Expected: no silent merge; caveat shown.

**Judge appeal:** high for the effort. It turns "was it still there?" into one glanceable line and makes a strong gallery image (12 squares). It lines up with competitors.md's positioning line: *"Receipts prove you bought it. Your camera roll proves it was still at home."*

**Implementation cost:** low, about 1 day. Step 1 already searches by `ai-object-name` and calls `meta`; we add the date window, paging, home filter and month buckets. Edits needed: about 150 words in inventory-record.md, about 40 in SKILL.md, plus 3 tests and fixtures (date-stamped EXIF copies of `photos-base`).

**Risks:** `total-judge` semantics (avoid it, count pages); the location schema (fallback above); type-level matching inflating counts (mitigated by the vision check on first and last photos and the same-type caveat); call volume (≤3 searches per item, ≤12 items in the Valuables preset, so ≤36 searches + ≤24 meta + ≤24 vision checks).

---

## 4. The other candidates

### 4.1 Renewal Watch: "Your new policy dropped the single-item limit; your bike is now over it."

- **Actions:** `ug-filesystem find` (`--pattern` policy/schedule/renewal, `--type documents`); `ug-document metadata` (dates and pages); `ug-document reconcile --file <last year> --file <this year> --query "Compare contents sum insured, single-article limit, valuables limit, specified items, excess, notification period and named exclusions; quote each clause"`; fallback two `ug-document qa` calls (`--intent comparison`, `--answer-mode table`) with the parent comparing; then the existing quote-only limits arithmetic against Table 1; `ug-knowledge save-text` with approval.
- **User one-liner:** "Compare my new policy with last year's and tell me what it means for my stuff."
- **Judge appeal:** medium-high. It's preventive, UK-specific (single-article limit, specified items, average clause), and it hits UGREEN's stated Skill Hub wish ("a NAS Document Diff Comparison Skill", LinkedIn post, about 9 Oct; URL in competitors.md §2). ChronoVault and Household Document Steward do renewal *dates*. Neither compares limits against owned items.
- **Cost:** low, about 0.5 day: about 150 words in policy-check.md, 1 trigger phrase in the description, 1 test (T19: two synthetic policy schedules, limit £2,000 → £1,500, bike receipt £1,850 → flag "now over the limit; quote clause"; excess £100 → £250 quoted).
- **Risk:** low. `reconcile` output shape isn't documented, but the `qa` fallback is easy. It must stay quote-only with no advice (the existing rule).
- **Novelty ceiling:** a smart extension rather than a "never seen that". Build it if Room Recall and Timeline are finished by about 11 Nov.

### 4.2 Two clocks (NAS-as-witness dating): wording upgrade, not a feature

- **Idea:** for no-inventory claims, where our "unchanged since" baseline doesn't exist (and Claim-Ready claims the same baseline publicly), show for each evidence photo: "taken 14 Mar 2024 (camera clock) · on this NAS since 15 Mar 2024 (NAS record)". If the NAS record is after the incident, flag "added after the loss; the insurer may ask about this".
- **Actions:** `ug-photo meta` (EXIF capture), `ug-filesystem stat` (times), `ug-filesystem getfattr` (attributes), optionally `ug-filesystem find --date-type`.
- **Appeal:** medium. It's clever, but subtle, and hard to show.
- **Cost:** low (0.5 day, mostly wording in claim-pack-layout.md and edge-cases.md).
- **Risk: high on truthfulness.** The catalog doesn't say which times `stat` returns (birth vs change vs modification) or what `date-type` 0..3 means. Phone backup apps often copy the capture time into the file's modified time, which would make the two clocks look like one. `ug-filesystem chtimes` exists, so file times can be edited. It may only ever say "corroborates", never "proves". It has to stay "if the NAS reports a creation time" with a silent fallback. **Don't headline it.**

### 4.3 Delivery witness: "Your door camera saw the parcel arrive two days after you ordered it."

- **Idea:** for value evidence with an order date, look for `Package` camera events in a short window after the order (+1 to +7 days) and add "parcel delivery recorded by [camera] on [date]" as supporting evidence of possession. Never claim it was *this* item.
- **Actions:** `ug-surveillance cameras --include-deleted true`; `ug-surveillance event-timeline --topic Package --start-time --end-time --timezone --camera-id`; `ug-surveillance event-evidence --evidence-type snapshot --purpose user_review` (reference only, links expire).
- **Appeal:** high "huh, nice" moment, and the only use of cameras *before* a loss in the field.
- **Cost:** low-medium (0.5–1 day).
- **Risk: high on usefulness.** Camera event history is probably weeks to months, not years (retention isn't in the catalog). `event-timeline` defaults to 10 events with no documented paging, so wide windows truncate. Many items arrive by courier to a neighbour or are bought in a shop. It only helps for recent purchases at homes with a door camera and package detection. It would need a "no events found ≠ not delivered" rule. **Optional;** mention it in "What's next" rather than building it.

### 4.4 Household shared contributions (rejected)

The Skill runs as one user. `range-share` / `storage-type shared` only reach shared spaces, and other members' personal libraries are out of reach (correctly). A "send Sam a request to photograph the bike" feature would mean messaging people, which isn't in the catalog. A shared intake folder is already done by Home Inventory Keeper. It adds privacy risk and no novelty. **Drop it.** At most, add one line: "searches shared photo spaces too, with the user's yes".

---

## 5. Ideas from the brief that don't survive the catalog

| Idea | Verdict | Why |
|---|---|---|
| Scheduled / periodic proof refresh | **Not buildable** | No scheduling action in the catalog or kit docs. Keep refresh-on-open. |
| Camera-assisted "last seen at home" (snapshot shows the TV) | **Not reliably buildable** | `event-evidence` returns evidence links with a TTL, not a documented NAS file, and `vision-vlm` needs a NAS `path`. Event topics are only Human/HumanFace/Vehicle/Pet/Package, so there's no object presence. The "last seen" goal is better served by Possession Timeline (photos) plus Room Recall. |
| Recall cross-check | **Not buildable** | No web or recall-database action. `answer-official` is UGOS help only. |
| Warranty / serial cross-checks | **Already table stakes** | Warranty: Home Inventory Keeper, Warranty Claim Finder, warranty-rescue, Homemaker. Serial-first matching: Claim-Ready, ClaimReady HI, Homeproof. Ours already matches on serial/IMEI (Step 2, v2-spec). No innovation credit. |
| "What changed since the inventory" photo diff | **Fold into Room Recall** | A generic diff is announced as future work by Homeproof and done for condition by Claim Evidence Pack. The new angle is "what else was in the room", including items never inventoried. |

---

## 6. Pitch impact

- **New Q5 spine (Olly should put it in his own words):** "Insurers ask four things: did you own it, what did it cost, was it still at home, and what else was in the room? Receipts answer the first two. Your camera roll answers the last two: every item gets a 'seen at home' month strip, and after a fire it rebuilds a room's contents from everyday photos, including things you never listed."
- **Gallery:** (1) a family photo with background items called out "+ not on your list → receipt found"; (2) the 12-square "seen at home" strip for three items.
- **Name hint (Olly's call):** a subtitle like "…: the inventory your camera roll already made".
- **NAS-fit story strengthens:** it adds scene search and location search, so we use Photos AI more deeply than any rival.

## 7. Plan to 16 Nov (suggested)

| Days | Work |
|---|---|
| 4–5 Nov | Possession Timeline: inventory-record.md rules, SKILL.md Step 1 change, capability-map rows, T16–T18 fixtures and answer key |
| 6–8 Nov | Room Recall: references/room-recall.md, SKILL.md Step 10b, conversation.md templates (room question, ✓/+/? output, call-cap line), T13–T15 fixtures |
| 9 Nov | Trim SKILL.md back to ≤ ~4,500 words; run `node uliya-skill-kit/scripts/check-skill.mjs` to 0/0; rerun score.py; update headline-numbers.json |
| 10–11 Nov | Renewal Watch if on schedule (T19) |
| 12–15 Nov | Gallery images, PDF Q5/Q8, Devpost text in Olly's voice, video segment |

## 8. Notes and open points

- Unverified catalog semantics I relied on, all handled by fallbacks: the scene keyword vocabulary for `search-screen --category scene`; the `--location` object schema; `total-judge`; whether `search-picture` time filters use capture or upload date (the Skill already re-checks with `meta`); `stat` time fields.
- `repo/round2/synthetic-library/headline-numbers.json` has `"as_of": "2026-11-23"`, which is after the 16 Nov deadline. Probably a fixed synthetic "today", but worth checking it doesn't leak into the proposal as a real date.
- Other files are appearing in `review/round4/raw/` from parallel work. I didn't touch them.
