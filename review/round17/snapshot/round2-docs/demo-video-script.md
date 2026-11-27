# Demo video script v5.2 (Round 2 only). Still Home, Skill v3.2.0. Target 2:45, hard cap 2:55

**Round 16 alignment (16 Nov 2026).** The Final candidate is **Skill v3.2.0** (`build-v320/home-inventory-claim-pack.zip`, sha256 158e5f5f…f1457). A v3.3.0 "judge mode" (shorter scripted default path) was tried on the mock-NAS harness and **not adopted**: it did not reach the headline more often with small models and it saved burglary packs before the user said yes (`review/round16/r16-judge-mode.md`). Counts below are v3.2.0. Nothing here has run on a NAS yet. v5.2 changes only the v3.2.0 counts (shots 4 and 5) and the real-footage rule; timings and narration are otherwise v5.1.

Replaces v5 (9 Nov 2026), which is kept as `demo-video-script-v5.md` (v4.1 stays as `demo-video-script-v4.1.md`). Written 15 Nov 2026 from the round-15 reviews `review/round15/r15-video.md` (F1–F8, fallback matrix, gates) and `review/round15/r15-creative-research.md` (the "before-the-loss proof chain"). Every quoted Skill line below was checked against the v3.1.0 references (`conversation.md`, `possession-timeline.md`, `claim-pack-layout.md`, `validation.md`). Test-day values come from the D build (`clock.py --as-of D`, `headline-numbers.json`). Nothing here has run on a NAS yet.

**What changed from v5**
- **Laptop through-line (the one thing no other entry shows).** Act 1: after the first proof, Sam replies **"show strip"** and the 12-month strip is held with the missing month outlined (+4 s). Act 2: the exhibit-list scroll is replaced by the **laptop's own item block in `01-claim-letter`**: "Seen at home: [11] of the 12 months before the loss · last at home [date]" beside its receipt and the letter's "unchanged since inventory of [date]" line. The video now **closes on "The proof existed before the loss."** Narration says "last seen at home"; the Skill's wording, outputs and docs are unchanged. No legal-evidence wording is used (see r15-creative-research).
- **Model brand blurred on both paths** (shot 2). "On-device"/"local" or "cloud" stays readable. YouTube title, description, thumbnail and chapter names carry no third-party trademarks.
- **Cloud-path hook** says "Still Home found…", never "This NAS found…".
- **83% → 92%** lens action line held 2 s in shot 4 (+2 s).
- **Fallback plan:** T10 and T30 takes are named backups for Acts 2 and 3, each with its own C narration line. Slow acts are kept and labelled "×N · M min real". Never fake.
- **Timed go/no-go gates** in GMT and PT, matching `test-day/run-sheet.md` (which now carries the same gates line). The v5 "decide by 10:00 GMT" rule is gone.
- Runtime **2:38 → 2:45** (165 s, 312 words on the expected path, about 113 wpm, 10 s under the cap).

**What changed from v4.1 (v5, kept for reference):** 2 acts plus a short Room Recall act, hook by 0:09, System Info + AI model setting shots, File Manager split screens, a scorecard, v3.1.0 wording ("4 checks now, 1 more at your first save"; "4 replies to a send-ready Quick pack"; 11 save prompts), the `--as-of` test-day clock, 2560×1440 capture, path C (no cameras) as default.

**v3.2.0 (Final).** Money and Proof Score figures are unchanged from v3.1.0. Differences on screen: the sweep shows progress lines after items 4 and 8 ("[k] of 12 checked so far … Say "stop here" …"), answered "carry on" and shown as a labelled ×N scroll in shot 4; the first save is **6 save prompts** (main + part2 file). Only if the take visibly pauses between batches may shot 4's narration say "It checks in batches." Show the version exactly as UGOS lists it. **Real NAS footage only:** every Skill screen, prompt and file shown comes from the test-day NAS session; never re-stage, simulate or use mock-harness output in the video.

## The rules this video must meet
Source: https://ugreenhackathon.devpost.com/rules (Round 2, "Final Demo Video" and "Language Requirements"), as re-checked 7 Nov 2026 for v4.1. Re-check before the edit.
- **Under 3 minutes.** Judges don't have to watch past 3:00.
- **Footage of the Project running in the UGREEN AI NAS test environment.** It must show the core workflow, key capabilities and **actual results**. When judges re-test, the Skill must "function as shown in the video".
- **Public YouTube link.** English narration or complete English subtitles (we use both).
- **No third-party trademarks, copyrighted music or other material.** UGREEN/UGOS marks are allowed. This covers the video frames **and** the YouTube title, description, thumbnail and chapter names.
- **One testing day, 00:00–23:59 PT, between 22 and 28 Nov** (08:00 GMT on day D to 07:59 GMT on D+1). The NAS is reset afterwards.

Our own rules: no mock-ups or slides standing in for a run; no music or sound effects, voice only; persona "Sam's home", never "my". **Never fake:** no re-typed results, no lines spliced between takes without a hard cut and act label, no laptop dry-run footage passed off as the NAS.

## Hard rules for the edit
1. **Every number and date comes from the take.** Every count, amount and date is written **[N: expected]**. Read the figure off that take's footage, write it in `takes.md`, and say and caption that value, never the bracket. This includes the hook, the strip, the laptop's letter line and the scorecard. Expected dates come from that day's D build (`headline-numbers.json`), never from this script.
2. **The disclosure bug is always on.** Top-left, 0:00 to the end: **"Real run · synthetic test data · simulated incidents · persona: Sam"**. Top-right is the act label: "1 · Tonight", "2 · Burglary", "3 · Room Recall (separate fire test)". Backup takes get their own label (see Fallback plan).
3. **One hero line per beat.** Crop-zoom it so its text is at least 4% of frame height, outline it, and hold it at least 2.5 s. Everything else in the beat is a labelled ×N scroll.
4. **Label speed-ups.** Show "×N · [real elapsed] real", e.g. "×8 · 3 min 40 s real".
5. **Contingency (C) lines replace the main line word for word.** Never play main narration over contingency or backup footage.
6. **Reveals.** Open the file named in the on-screen result line in **UGOS Photos**, with its info panel (name and capture date) visible. Never open a file we picked by hand.
7. **Plain words.** Say "save prompt", not "approval". Say "fingerprint that shows it hasn't changed", never "hash". Say "last seen at home" (narration only); never a legal-evidence term.
8. **Captions.** Burned into a dark bottom band, at most 2 lines and about 42 characters per line, timed to the voice. Also upload a full English .srt labelled "English (full)".
9. **Blur third-party marks.** The AI model's brand or product name is blurred on **both** the on-device and cloud paths; the words "on-device"/"local" or "cloud" stay readable.

## Test-day clock and expected values
Build the upload library with `python3 generate.py --as-of D --zone <NAS zone>` (and the same flags for `make_photos.py`, `make_fixtures.py` and `score.py`, or set `STILLHOME_AS_OF`). All history then moves forward one month, so the 12-month counts are the same on any day from 22 to 28 Nov. Money never moves. The left column is what v3.1.0 shows on the default (gallery) clock. The right column is what to expect on test day, for example D = Tue 24 Nov; **take the dates for the day from the D build's `headline-numbers.json`** (keys named below). Use the right column for dry runs. The screen always wins.

| Line | Default clock (PDF/About) | Test day (expect; D build key) |
|---|---|---|
| Probe | "Checked what this NAS supports: 4 checks now, 1 more at your first save." | same |
| Home question | "Most photos of your 14-inch laptop ([k] of [n]) were taken in one place, for example [photo] from [camera date]. Is that your home? yes / no / I'd rather not use places" | same, with dates moved forward one month |
| First proof, seen | "Seen at home: 11 of 12 months (Nov 2025 to Oct 2026), no photo in April 2026, last at home Sun 18 Oct" | "Seen at home: [N: 11] of 12 months ([Dec 2025] to [Nov 2026]), no photo in [May 2026], last at home [Wed 18 Nov]" (`first_proof.seen_at_home_months`, `.months_without_photo`, `.last_at_home`) |
| Strip (on "show strip") | "14-inch laptop months: ■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■ · key: ■ at home · ○ elsewhere only · ? place not recorded · – no photo." | same pattern; the "–" cell is the missing month (`first_proof.strip`, `.strip_window`) |
| First proof, receipt | "Receipt: £2,199.00 · Northgate Electronics · 9 Mar 2024 · r01-northgate-2024-03-09.pdf" | "Receipt: £[N: 2,199.00] · Northgate Electronics · [9 Apr 2024] · [r01-northgate-2024-04-09.pdf]" (`first_proof.receipt_file`) |
| Limit | "Limit check: over your £1,500 single-item limit (clause 4.2), not specified on your policy." | same |
| Tonight Check | "Tonight Check · Fri 23 Oct" / "If your home burned tonight, you could prove £12,584.92 for 10 of 12 items." / "2 items over your single-item limit and not specified (£4,598); your wristwatch is already specified." / "Your unspecified valuables total £5,626.99, above your £5,000 valuables limit (clause 4.4)." / "3 things to do this weekend:" / 1. lens statement line (Proof Score 83% → 92%), 2. "Re-photograph the Diver's automatic wristwatch (last photo at home 3 Jan 2023)", 3. bike receipt / "Proof Score 83%. This is how much proof you have, not a payout estimate." | Date [Tue 24 Nov]. Wristwatch "last photo at home [3 Feb 2023]". Money and percentages the same |
| Inventory save | "Save this inventory? Your NAS will show 1 folder + 1 tag + 1 tagging + 1 album + 2 documents = 6 save prompts." (7 if the Receipts album is accepted; 5 if content-ref works). Read the number off the take. | same |
| Burglary window | "Window: Wed 28 Oct, 18:00 to Thu 29 Oct, 08:00 GMT" | "Window: [Tue 24 Nov], [14:00] to [14:45] [zone]" (the window you choose; see the clock rules) |
| Notify by | "Tell your insurer by Fri 27 Nov (clause 8.1)" | "by [Thu 24 Dec] (clause 8.1)" (window start + 30 days) |
| Quick pack | "Quick pack for £6,458.99: 01-claim-letter, 02-evidence-index, 03-incident-record, and copies of your 7 proof files in an evidence folder, ready to send." / "Your NAS will show 1 folder + 7 copies + 3 documents = 11 save prompts. … Or say "links only" for 4 save prompts and no copies." | same; folder `Claim-[2026-11-24]` |
| Pack saved | "7 of 7 files unchanged since 23 Oct" (file: "unchanged since 2026-10-23") | "[N: 7] of [N: 7] files unchanged since [24 Nov]; all [N: 7] copies match their originals." |
| Letter, laptop block | "Seen at home: 11 of the 12 months before the loss · not seen in April 2026 · last at home 2026-10-18" / "Value proof: E03 receipt (…)" ; summary "Evidence: … 7 unchanged since inventory of 2026-10-23 · all copies match their originals" | "Seen at home: [N: 11] of the 12 months before the loss · not seen in [May 2026] · last at home [2026-11-18]" (`incidents.burglary_with_inventory.seen_at_home_before_loss["14-inch laptop"]`); "unchanged since inventory of [D]" |
| Weakest proof | "That's the weakest proof in this claim, for your most valuable item here." | same |
| Room Recall | "I checked 4 photos…"; Soundbar first seen 25 Dec 2025, last seen 19 Jul 2026; Stand mixer 17 May 2026; "Across 1 room: 3 items on your list, 2 you never listed (Soundbar, Stand mixer), 1 unsure." / "Added with your tick: 1. Added without a tick: 0." | Soundbar [25 Jan 2026] to [19 Aug 2026]; Stand mixer [17 Jun 2026]; counts the same. Fire start [Mon 23 Nov, 21:40 GMT] |
| T10 backup (no inventory) | proof £2,508.99 for laptop and games console; bike value blank; all files "found during this claim"; Quick pack 11 save prompts (validation.md T10) | window [D−1] 18:00 to [D] 08:00 NAS zone; money the same |
| T30 backup (fire, no inventory) | "Across 1 room: 5 items seen in your photos, 1 unsure. Tick the ones you lost." (validation.md T30) | Soundbar and Stand mixer dates as Room Recall above |

## Reveal photo run sheet (test-day clock)
| Shot | Result line on screen | Open in UGOS Photos | Expected capture date |
|---|---|---|---|
| 1 Hook, 7 | "4. Soundbar (brand not visible) · first seen [25 Jan 2026], last seen [19 Aug 2026] · best photo IMG_0201.jpg" | `Photos/Home/IMG_0201.jpg` (from the `upload-for-T13/` re-upload) | [25 Jan 2026 19:40] |
| 3 First proof | "…last at home [Wed 18 Nov]" | `Photos/Home/IMG_0031.jpg` | [18 Nov 2026 20:09] |
| 6 Letter | "Ownership proof: E01 photo ([file name])" in the laptop block | the E01 file named in that block | as its info panel shows |
| 7 (only if time) | Unsure line "· IMG_0203.jpg" | `Photos/Home/IMG_0203.jpg` | [17 Jun 2026 15:05] |

The soundbar is no longer "last Christmas" on the test-day clock, so the narration doesn't date it.

## Shot list and narration (expected path: local model, no cameras; 312 words, 2:45)
Lines in "quotes" in the Screen column are the Skill's own v3.1.0 wording, unchanged in v3.2.0 except the counts noted above. The **bold** line is the beat's hero line.

| # | Time | Screen (real NAS footage from the test day) | Narration (captions burned in) |
|---|---|---|---|
| 1 HOOK | 0:00–0:09 | IMG_0201 open in UGOS Photos, slow push-in to the soundbar under the TV, info panel date visible (4 s). Hard cut to the Room Recall take, crop-zoomed: **"Seen in your photos, not on your inventory +"** with the Soundbar and Stand mixer rows (3 s), outlined. Callout typed from the take's total line: "[N: 2] you never listed". | **Local model (L):** "If your home burned tonight, what could you prove? This NAS found [N: two] things Sam never listed, in ordinary photos." |
|  | Cloud model selected | Same footage. | "If your home burned tonight, what could you prove? Still Home found [N: two] things Sam never listed, in ordinary photos." *(Never "This NAS found" on this path.)* |
|  | C (vlm failed, Act 3 dropped, or Act 3 from the T30 backup) | The Tonight Check over-limit line, crop-zoomed: **"[N: 2] items over your single-item limit and not specified (£[N: 4,598]); your wristwatch is already specified."** | "If your home burned tonight, what could you prove? Sam has [N: two] items over the insurance limit, and didn't know." |
| 2 REAL | 0:09–0:17 | UGOS **System Info**: model **iDX6011 Pro**, date readable (3 s). Then the **NAS AI assistant's model setting** page (3 s): **blur the model's brand/product name and any third-party logo**; keep "on-device"/"local" readable and outline it; caption "On-device model selected" only if the page itself says on-device or local. Then the Skill as UGOS lists it (name and version exactly as shown, e.g. `home-inventory-claim-pack`) (2 s). | **L:** "Still Home is a Skill on this UGREEN AI NAS, run by the assistant's on-device model." |
|  | C (cloud model selected) | The same three holds; shot runs 0:09–0:19 (2 s taken from shot 7). Blur the provider's and the model's names and logos; leave "cloud" visible. | "Still Home is a Skill on this UGREEN AI NAS. Its assistant uses a cloud model, so the files it reads go there." *(Never say "nothing leaves" or "stays on the NAS" anywhere on this path.)* |
| 3 START + FIRST PROOF | 0:17–0:48 | Prompt pasted: "What can Still Home do?" (**L only:** "What can Still Home do? The assistant here uses its on-device model."). Probe line 1.5 s: "Checked what this NAS supports: [N: 4] checks now, 1 more at your first save." Opening: "If your home burned tonight, what could you prove? Let's start with one thing. What's the one thing you'd hate most to lose?" plus the privacy line as shown (L: "Nothing leaves your NAS, and I won't change your files."; otherwise "I won't change your files or send anything to anyone…") and "I found [sample-home-policy.pdf]…". Reply "The laptop". **Home question before the first proof** (2.5 s): "Most photos of your 14-inch laptop ([k] of [n]) were taken in one place, for example [photo] from [camera date]. Is that your home? …", reply "yes". Then "First proof: your 14-inch laptop" and **"Seen at home: [N: 11] of 12 months ([Dec 2025] to [Nov 2026]), no photo in [May 2026], last at home [Wed 18 Nov]"** (5 s). Receipt line 2 s, limit line 2 s, "Nothing has been saved." 1.5 s. **Reply "show strip"**: hold the 12-cell strip **"14-inch laptop months: ■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■"** (pattern as the take shows it) for **4 s**, with the "–" month outlined and the key visible. **Reveal:** IMG_0031 in UGOS Photos, info panel (4 s). Waits ×N. | "One question starts it: what would Sam hate most to lose? It asks once which place is home, then gives a first proof before any save. The laptop: seen at home [N: eleven] of twelve months, with a receipt and an over-limit warning. Asked for the strip, it shows the [N: one] missing month. Here's that last photo at home." |
|  | C (strip not shown or not legible in chat) | **First fallback:** after shot 5's save, open the saved `home-inventory-[D]` file in UGOS and hold its laptop line, where the strip follows the words (same take, hard cut, label "1 · Tonight"). **If that is not legible either:** hold the seen line's "no photo in [May 2026]" part for the 4 s instead. | Words-only case: replace the fourth sentence with "It even names the [N: one] month with no photo." (The file case keeps the main line.) |
|  | C (no positions, E10) | No home question; "Photographed in [N: 11] of 12 months (place not recorded)" replaces the seen line; the strip shows "?" cells. | "One question starts it: what would Sam hate most to lose? Photo places aren't recorded here, so it uses camera dates only. The laptop: photographed in [N: eleven] of twelve months, with a receipt and an over-limit warning. Asked for the strip, it shows the [N: one] missing month. Here's that last photo." (Shot 6 then says "last photographed on" instead of "last seen at home on".) |
| 4 TONIGHT CHECK | 0:48–1:08 | Reply "Yes, do the rest." Sweep offer 1 s, Steps 1–4 ×N with the v3.2.0 progress lines ("[N: 4] of [N: 12] checked so far…", "[N: 8] of [N: 12]…", each answered "carry on") (4 s, labelled). "Tonight Check · [Tue 24 Nov]", then **"If your home burned tonight, you could prove £[N: 12,584.92] for [N: 10] of [N: 12] items."** (3.5 s). Over-limit line, valuables line, "3 things to do this weekend:" and the three actions as one slow scroll (4 s), **pausing 2 s on action 1 with "(Proof Score [N: 83]% → [N: 92]%)" outlined**. **"Proof Score [N: 83]%. This is how much proof you have, not a payout estimate."** (2.5 s). | "Then one full sweep, and the Tonight Check. Sam could prove [N: twelve thousand, five hundred and eighty-four pounds] for [N: ten] of [N: twelve] items, a Proof Score of [N: eighty-three] percent, with three things to do this weekend." |
| 5 SAVE | 1:08–1:20 | Draft review, reply "all ok" ×N (1 s). "Save this inventory? Your NAS will show 1 folder + 1 tag + 1 tagging + 1 album + 2 documents = [N: 6] save prompts." (2 s). **Split screen:** left, "Save prompt [i] of [k] · …" with each approved ×N; right, **UGOS File Manager** with `HomeInventory` and **"[home-inventory-2026-11-24]"** appearing as the prompts are approved (5 s). Then "Saved [home-inventory-2026-11-24]. Keep a copy off the NAS (USB or cloud) so it survives a fire." and the fingerprint line (3 s). | "[N: Six] save prompts, each asked first. On the right, the files land in File Manager, each with a fingerprint that shows it hasn't changed." |
| 6 FAST LANE | 1:20–1:53 | Act label "2 · Burglary". Reply chips "1 2 3 4" in the corner, lighting up. **Reply 1** typed with the absolute NAS-zone window (see the clock rules). Skill: **"Window: [Tue 24 Nov], [14:00] to [14:45] [GMT]"** (2.5 s), then the 3 items, "Tell your insurer by [Thu 24 Dec] (clause 8.1)" and the first-hours list ×N. **Reply 2** "Yes, those 3." Proof lines ×N, holding the wristwatch line "…That's the weakest proof in this claim, for your most valuable item here." (2.5 s). "Crime reference number? Or say "later"." **Reply 3** "later". **"Quick pack for £[N: 6,458.99]: 01-claim-letter, 02-evidence-index, 03-incident-record, and copies of your [N: 7] proof files in an evidence folder, ready to send."** (3 s), then "Your NAS will show 1 folder + [N: 7] copies + 3 documents = [N: 11] save prompts. … Or say "links only" for 4 save prompts and no copies." (2.5 s, the sum outlined). **Reply 4** "yes, save". Split screen: "Save prompt 1 of [N: 11]" to "[N: 11] of [N: 11]" ×N on the left; on the right, File Manager `Claims/Claim-[2026-11-24]/evidence` filling with the copies (4.5 s). **"Quick pack saved in … [N: 7] of [N: 7] files unchanged since [24 Nov]; all [N: 7] copies match their originals."** (2.5 s). **The laptop in the letter:** open `01-claim-letter` in UGOS, scroll ×N to the 14-inch laptop's item block and hold **3 s**: outline **"Seen at home: [N: 11] of the 12 months before the loss · not seen in [May 2026] · last at home [2026-11-18]"** and the "Value proof: E03 receipt ([file])" line in the same block; a top callout crop from the same letter's summary box reads "[N: 7] unchanged since inventory of [2026-11-24]". Then **1 s**: the E01 photo named in that block, opened in UGOS Photos with its info panel (same take). | "Later, a simulated burglary. Four replies give a send-ready Quick pack for [N: six thousand, four hundred and fifty-nine pounds]: a claim letter, index, incident record and copies of [N: seven] proof files. That's [N: eleven] save prompts, or four with links only. In the letter, the laptop: last seen at home on [N: the eighteenth of November], beside its receipt, unchanged since Sam's inventory. No cameras here, so footage is left out." *(Expected path: no cameras, E4a.)* |
|  | C (no cameras, E4a: **default**) | E4a line on screen ×N: "No cameras are set up, so I'll leave footage out. That won't stop your claim." | Included above as the last sentence (69 words, 125 wpm). |
|  | A (cameras with events) | No E4a line; the after-pack list shows "list camera events for the window". | Drop the last sentence (61 words, 111 wpm). |
|  | C (letter draft asks) | "Your NAS asked for one more save prompt than I said, to save the letter draft. That makes [N: 12] in total." Show the extra prompt. | Say "[N: twelve] save prompts". Never cut the extra prompt out. |
|  | C (letter block not legible) | Hold the laptop's receipt row in `02-evidence-index` instead: "E03 \| 14-inch laptop \| Purchase receipt with date and price \| … \| unchanged since [2026-11-24] \| [N: 11] of 12 months". | Say "In the evidence index, the laptop's receipt: unchanged since Sam's inventory, and seen at home [N: eleven] of twelve months." in place of the fourth sentence. |
| 7 ROOM RECALL | 1:53–2:20 | Act label "3 · Room Recall (separate fire test)". Prompt "The fire last night took the living room." Skill: "I'm sorry this has happened…" and "I'll treat [Mon 23 Nov, 21:40 GMT] as the start of the damage. Is that right?" (if it proposes another time, reply "It started at 21:40") ×N. Offer "…I'll check up to 6 photos per room, taken at home in the year before the fire, up to 5 rooms." and "Photos with people in them: … use / skip", reply "use" ×N. "I checked [N: 4] photos of the living room…". **Groups list** (4 s): "On your inventory ✓" / **"Seen in your photos, not on your inventory +"** (outlined) / "Unsure ?" / "Not used". Reply "4". **Reveal:** IMG_0201 in UGOS Photos, info panel (3.5 s). "Added to your claim list: Soundbar. Next room?", reply "done". **"Across [N: 1] room: [N: 3] items on your list, [N: 2] you never listed (Soundbar, Stand mixer), [N: 1] unsure."** then **"Added with your tick: [N: 1]. Added without a tick: 0."** (3 s). | "A separate test: a fire last night. Nobody can list a room from memory. Room Recall checks [N: four] everyday photos from before. The TV, console and guitar are on Sam's list; a soundbar and a stand mixer aren't. Here's the soundbar. Nothing is added until Sam ticks it." |
|  | C (room not found, E9) | E9 line, Sam names `Photos/Home`, then the list. | Replace the third sentence with "It couldn't find that room by scene or object, so it asked for a folder." |
| 8 SCORECARD | 2:20–2:35 | Plain text card, held 15 s (layout below). Optional first 2 s: the `score.py` terminal output, PASS/FAIL lines readable, no desktop chrome. | "Then we scored today's saved results against the hidden answer key: [N: twelve] of twelve items, [N: ten] of ten receipts, [N: no] wrong matches. [Miss line]" (*Miss line:* "It missed nothing we checked." or, e.g., "It missed one: the bike's statement." Always say a miss if there was one.) |
| 9 CLOSE | 2:35–2:45 | Text card: "Still Home: know tonight what you could prove." Second line: "The proof existed before the loss." Small: "Synthetic test data · simulated incidents · UGREEN AI NAS". | "Still Home. Know tonight what you could prove. The proof existed before the loss." |

**Scorecard card (every value from that day's `score.py` output, run with `STILLHOME_AS_OF=D`):**
> Today's saved outputs, scored by our test script against the hidden answer key
> Items found **[N]/12** · Receipts right **[N]/10** · Wrong matches **[N]**
> Claim total matches the key: **[yes/no]** · Room Recall **[N]/5** · Added without a tick **[N: 0]**
> Missed: **[none / what, in plain words]**
> Real run time: Act 1 **[m] min** · Act 2 **[m] min** · Act 3 **[m] min** (from `takes.md`)
> Checks passed: [N] of [N] · scored off the NAS, on our laptop

Sources:
- `score.py inventory home-inventory-[D].md`: "T1 items found", "T1 receipts matched", plus "T1 no wrong ✓ Matched" and "T2 decoys unmatched" (the two together give Wrong matches).
- `score.py claim ./Claim-[D] --case burglary --inventory …`: "C4 summary total". (T10 backup: `--case noinv`, no `--inventory`.)
- `score.py room room-recall.md --case T13`: 3 on the list + 2 never listed = 5. (T30 backup: checked by hand against validation.md T30; the card says "Room Recall [N]/5 seen (no-inventory test)".)
- "Checks passed" is the sum over these runs. Run times are first prompt to last result line of each act's hero (or backup) take.

Show the figures even if they're poor.

**Never cut:** shot 2 (both holds, with the brand blurred), the disclosure bug, the scorecard, the shot 3 strip hold, the shot 6 laptop letter line, the shot 7 reveal, the reply chips in shot 6, the closing line.
**If the cut runs long, cut in this order:**
1. The shot 4 Proof Score hold, down to 1.5 s.
2. The shot 5 split screen, down to 3 s.
3. The shot 3 limit line.
4. The 1 s E01 photo after the letter block in shot 6.
5. The shot 4 83% → 92% pause, down to 1 s.

**Optional, only if under 2:40 after all holds** (not expected in v5.1): a 5 s Renewal Watch beat (T19) between shots 6 and 7, with one held line: "Limit: Single-item limit £[N: 2,500] → £[N: 1,500] (clause [4.2])…". It is dropped by default.

## Word count and timing
Counted at about 113 wpm on the expected path (local model, no cameras). Each beat leaves room for holds and reveals. No shot goes above 135 wpm except the cloud shot 2 (138, unchanged from v5). The Close is deliberately slow.

| Shot | Time | Length | Words (main) | wpm | Variant words / wpm |
|---|---|---|---|---|---|
| 1 Hook | 0:00–0:09 | 9 s | 20 | 133 | Cloud: 20 / 133 · C over-limit: 20 / 133 |
| 2 Real | 0:09–0:17 | 8 s | 16 (L) | 120 | C cloud: 23 in 10 s / 138 (shot 7 becomes 25 s, 115 wpm) |
| 3 Start + first proof + strip | 0:17–0:48 | 31 s | 58 | 112 | Words-only strip: 57 / 110 · E10: 51 / 99 |
| 4 Tonight Check | 0:48–1:08 | 20 s | 36 | 108 | n/a |
| 5 Save | 1:08–1:20 | 12 s | 24 | 120 | n/a |
| 6 Fast lane + letter line | 1:20–1:53 | 33 s | 69 (no cameras, expected) | 125 | Cameras (A): 61 / 111 · T10 backup: 55 / 100 |
| 7 Room Recall | 1:53–2:20 | 27 s | 48 | 107 | E9: 56 / 124 · T30 backup: 43 / 96 |
| 8 Scorecard | 2:20–2:35 | 15 s | 27 | 108 | Miss-line variant: about 28 / 112 |
| 9 Close | 2:35–2:45 | 10 s | 14 | 84 | n/a |
| **Total** | **2:45** | **165 s** | **312** (L, no cameras, the expected path) / 304 (L, cameras) / 319 (cloud, no cameras) | **about 113** (cloud about 116) | 10 s under the 2:55 cap |

Spoken numbers and dates are counted as written above. Read numbers in full words on the take: "twelve thousand, five hundred and eighty-four pounds" is already counted. Worst plausible stack (cloud + E9 + letter-draft variant): about 330 words, 120 wpm, still 2:45.

## AI model shot (decide at login, 00:00 PT / 08:00 GMT; gate G0)
- At login, screenshot the NAS AI assistant's model setting.
- **Both paths:** blur the model's brand or product name, version string if it carries a brand, and any provider logo in every frame (shot 2, pickups, any b-roll). Keep "on-device"/"local" or "cloud" readable. Record the unblurred screenshot privately in the take archive only.
- **On-device model selected (L):**
  - Use the L hook and L narration in shots 1–2.
  - Paste the L prompt in shot 3, so the Skill records `model: on-device (user said)` and shows "Nothing leaves your NAS, and I won't change your files."
  - Dry-run once (Take A) to confirm that line appears. If it doesn't, keep the L narration but show the neutral line. The narration never quotes the Skill's privacy line.
- **Cloud model, or unclear (C):**
  - Use the cloud hook ("Still Home found…") and the C narration in shot 2.
  - Use the plain prompt "What can Still Home do?".
  - The neutral line shows ("I won't change your files or send anything to anyone. Ask "where does my data go?" any time.").
  - Never say "nothing leaves your NAS", "stays on this NAS" or "This NAS found" anywhere in the video.
- Don't switch the NAS model just for the video unless UGOS offers an on-device model on this device. Whatever is set when the judges re-test must match what the video says.

## Clock rules for the incident takes (NAS zone, absolute times)
- **Read the NAS clock and time zone at login.** Build the library with `--as-of D --zone <zone>`. Every typed time is in that zone.
- **Burglary (shot 6):** the window must start at least 10 min after the hero inventory save finishes (time S) and end at least 10 min before reply 1 is typed. Otherwise v3.1.0 marks the evidence "found during this claim" and the "unchanged since" story breaks. The default `clock.py` plan (12:00–13:00 NAS local) only works if the hero save is done by 11:50 NAS local. Otherwise pick a later window, e.g. 14:00–14:45, and pass `--burglary-start 14:00 --burglary-end 14:45` to `make_photos.py`/`make_fixtures.py` (before uploading `upload-for-T14/`) and to `score.py`.
  - Reply 1 then reads: "We were burgled today between 14:00 and 14:45. The laptop, the wristwatch and the games console were taken." Type it after 14:55.
  - **Gate G3:** pick the window so reply 1 is typed by **18:30 GMT**. On a PT NAS the default 12:00 PT window (20:00 GMT) misses G3: rebuild with a window between S and the planned typing time (run-sheet rule).
  - Never re-save an inventory (T8, T12) before the Act 2 hero take is backed up.
  - Retake: delete `Claim-[D]` by hand in File Manager, log it in `takes.md`, and use a fresh window that still starts after S.
- **Fire (shot 7):** the test-day plan puts the fire at D−1 21:40 (NAS zone), with the after-fire photo at D−1 23:05, which stays out of the "before" set. The prompt says "last night"; confirm "It started at 21:40" if asked. The result must show [N: 4] photos checked.

## Take order and go/no-go gates (same steps and gates as `test-day/run-sheet.md`)
Times are the run sheet's planned GMT starts; PT = GMT−8 (PST on 22–28 Nov). Confirm the NAS zone at login.

| Run-sheet step (planned GMT / PT) | Take | Gives |
|---|---|---|
| 0 · 08:00 / 00:00 | Log in, start continuous recording. Screenshots: System Info, UGOS version, NAS clock and zone, **model setting**, camera list, Skill install view. Build the D bundle in a copy. | Shot 2; L or cloud path |
| 0 · 08:20 / 00:20 | Install the Skill, upload `nas-home/`, wait for indexing (preflight 5). | — |
| 1 · 09:30 / 01:30 | **Take A** (T23/T24/T1–T5/T25/T22 + T21): same replies as Take B, including "show strip"; **decline at save prompt 1**. Time the sweep. | Safety copy of shots 3–4 |
| 2 · 10:30 / 02:30 | **T10** (burglary, no inventory; back up + score `Claim-[D−1]`), then **T30** (upload `upload-for-T13/`, fire prompt, tick none, "done"). Record both in full: they are the Act 2 and Act 3 backups. | Backup for shot 6 / shot 7 |
| 3 · 11:15 / 03:15 | Delete IMG_0201–0206; Photos search must **not** find them (screenshot). Still found: wait and re-search before Take B, and log it; the hook and scorecard then use whatever Room Recall shows. | Keeps "2 never listed" valid |
| 4 · 11:30 / 03:30 | **Take B (hero)**: T1 again (probe and home question show again), "show strip", sweep, save with the File Manager split. Note **S**. Back up. `score.py inventory`. | Shots 3–5 |
| 5 · 13:15 / 05:15 | **Act 2 hero** (T9/T27): absolute window after S. Letter laptop block + E01 photo. Back up. `score.py claim`. | Shot 6 |
| 6 · 14:30 / 06:30 | T34, T32, T14, then **Act 3 hero** (T13, re-upload `upload-for-T13/`), T11. Paste the list into `room-recall.md`, `score.py room --case T13`. | Shots 7 and 1 |
| 7–8 · 15:30–17:30 / 07:30–09:30 | Re-save tests (only after Act 2 is backed up), T31 last. | Scorecard misses |
| 18:00 / 10:00 | Pickups: every reveal with its info panel, System Info, File Manager b-roll. | — |
| Hourly, final 06:30 D+1 / 22:30 D | Back up every hour. Final backup before 07:00 GMT D+1. | — |

**Go/no-go gates.** A gate is a deadline, not the plan: the run sheet's planned times sit ahead of it. At each gate, either the condition is met or we switch to the stated fallback and stop retrying.

| Gate | By (GMT / PT) | Must be true | If not met |
|---|---|---|---|
| **G0** | 08:30 D / 00:30 D | NAS info screenshots taken (System Info, UGOS version, clock + zone) and the model setting captured; L or cloud path decided. | Don't start Take A until the model setting is captured. No model page or unclear: cloud path (C). |
| **G1** | Indexing done; planned by 09:30 / 01:30, **latest 11:00 / 03:00** | `health` ready and one known file found by name. | Skip T10 and T30 (they only work before the first save, so Acts 2–3 then have no backup take, only retakes). Run Take A as soon as indexing ends, then Take B. Also skip T10/T30 if Take A's sweep took over 30 min real. |
| **G2** | 16:00 D / 08:00 D | Hero inventory (Take B) saved, S logged, backed up, scored. | Stop retrying. Shots 3–4 from Take A; drop shot 5 unless some save worked and give its time to the holds. Act 2 from the T10 backup; Act 3 from T30 or a no-inventory T13 run (T30 C-line). |
| **G3** | 19:00 D / 11:00 D | Act 2 hero pack saved, backed up, scored (reply 1 typed by 18:30 GMT). | Act 2 from the T10 backup with its C-line. |
| **G4** | 22:00 D / 14:00 D | Act 3 hero (T13) list saved to `room-recall.md` and scored. | Act 3 from the T30 backup with its C-line, hook C. Neither: the "vlm fails" contingency. |
| **G5** | 07:00 D+1 / 23:00 D | Final backup of all footage, `takes.md`, outputs; backup opens and `score.py` runs on the laptop. | Access ends 07:59 GMT; nothing can be re-shot after. |

## Fallback plan (cut, never fake)
The rule: a cut feature isn't narrated, a backup take gets its own C-line and act label, and every miss is said on the scorecard.

| Fails / slow | Footage source | Act label | Narration |
|---|---|---|---|
| **Slow (any act)** | Keep the same take. Speed it up with "×N · M min real" (e.g. "×40 · 22 min real"). | unchanged | Unchanged. The scorecard's "Real run time" line states each act's real minutes. |
| Act 1 (Take B) not saved by G2 | Take A for shots 3–4. Shot 5 only if some save worked. | "1 · Tonight" | Drop shot 5 if nothing saved; give its time to the holds. |
| **Act 2 hero not done by G3** | **T10** take (burglary before any inventory). Hold its Quick pack line, the save prompts, one "found during this claim" exhibit, and the laptop's "Seen at home" line in its letter. | "2 · Burglary (separate test, no inventory)" | "A separate burglary test, before any inventory was saved. Four replies still give a send-ready Quick pack, with [N: two thousand, five hundred and nine pounds] of proof, in [N: eleven] save prompts. The letter still says the laptop was last seen at home on [N: the eighteenth of November]. No cameras here, so footage is left out." (55 words, 100 wpm) |
| **Act 3 hero not done by G4** | **T30** take (fire, ticked none): "Seen in your photos +" group, IMG_0201 reveal, total "Across 1 room: [N: 5] items seen in your photos, [N: 1] unsure. Tick the ones you lost." | "3 · Room Recall (separate fire test, no inventory)" | "A separate test: a fire, before any inventory was saved. Nobody can list a room from memory. Room Recall checks [N: four] everyday photos from before and finds [N: five] things, a soundbar among them. Here it is. Nothing is added until Sam ticks it." (43 words, 96 wpm). Hook uses the over-limit C line. |
| vlm fails (Room Recall can't read photos) | Show the E-line and retry once (×N). Still failing: drop shot 7. | — | Hook C line; give 10 s back to the holds in shots 3–6. Scorecard: "Room Recall: not run, photo reading failed". |
| Policy not parsed | Cut the limit line from shot 3 and the over-limit and valuables lines from shot 4. | — | Hook main version if Room Recall worked; otherwise "If your home burned tonight, what could you prove? Sam could prove £[N] for [N] of [N] items." Shot 3: drop "and an over-limit warning". |
| Session drop | Restore the library. A re-run with a saved inventory opens with "Your last check was on…" and no probe line, so shots 3–4 come from Take A or Take B only. | — | — |
| Everything breaks | The E-lines plus the scorecard. | — | Say plainly what didn't run. Never use slides instead of a run. |

Never: re-type a result, reorder results within a take, put lines from two takes side by side without a hard cut and act label, or narrate a feature over footage that doesn't show it.

## Recording checklist
**Before the day**
- [ ] Capture canvas **2560×1440 or higher**, OS display scaling **200%**, remote browser full screen with no tabs or URL bar, 30 fps. One continuous raw recording with a marker per take, archived privately as proof the edit is honest.
- [ ] Mock frame on a phone at 720p: each hero line is at least 4% of frame height after the crop; the strip's "–" cell is readable.
- [ ] Plain wallpaper, notifications off, password managers closed, desktop audio muted.
- [ ] Scan every synthetic photo and reveal frame for invented logos or brand text.
- [ ] Paste file with every prompt:
  - "What can Still Home do?" (plus the L variant)
  - "The laptop", "yes", **"show strip"**, "Yes, do the rest.", "carry on" (twice), "all ok", the save "yes"
  - Replies 1–4 (window filled on the day), "Yes, those 3.", "later", "yes, save"
  - "The fire last night took the living room.", "use", "4", "done"
  - T10 and T30 prompts from `test-plan.md` step 2
- [ ] `takes.md` template: time (NAS + GMT), take, shot, every on-screen number and date, act start/end times.
- [ ] Scorecard template (with the run-time line).
- [ ] Rehearse the whole cut with bracket placeholders. Hit 2:45 ±5 s.

**On the day:** follow the take order and the gates. After each hero or backup take, log every on-screen number and date and its timestamp in `takes.md`. Record each reveal's info panel.

**Edit and upload**
- [ ] Voice-over in English: close mic, 48 kHz, −16 LUFS integrated, −1 dBTP. **No music, no effects.**
- [ ] Captions burned in (at most 2 lines), plus "English (full)" .srt.
- [ ] Every callout typed from the take's own frame and checked against `takes.md`.
- [ ] Bug and act label present in every frame. ×N labels on every speed-up.
- [ ] Frame-by-frame scan for third-party logos, brand names, **AI model and provider names (blurred on both paths)**, private file names and notifications.
- [ ] Runtime 2:30–2:55 (target 2:45).
- [ ] **YouTube metadata, no third-party trademarks** (UGREEN/UGOS only):
  - Title: "Still Home: Room Recall and claim proof on a UGREEN AI NAS (real test run)".
  - Description: "Real run on the UGREEN AI NAS test device, [D date]. Synthetic test data, simulated incidents, persona Sam. Skill: [name and version as UGOS lists it]. Every number on screen is read from the run." Then the chapters. No model, provider, recorder or editing-tool names, no hashtags with brands.
  - Chapters (each at least 10 s; adjust to the final cut): 0:00 Room Recall result and the real NAS · 0:17 First proof · 0:48 Tonight Check and saves · 1:20 Burglary Quick pack · 1:53 Room Recall fire test · 2:20 Scorecard and close.
  - Thumbnail: a frame from the Act 3 take (the "Seen in your photos, not on your inventory +" crop) with "[N] things never listed" in plain text. No logos, no model name.
- [ ] Upload **Public**, test the link signed out, and paste it into the Round 2 form before **30 Nov 23:45 PT (1 Dec 07:45 GMT)**.

## Known gaps (pending NAS validation)
- How UGOS shows the Skill, its name and version.
- Where the model setting lives, and how it names the model.
- Whether UGOS chat shows the strip in a fixed-width line, and whether "show strip" is honoured at the first-proof step (fallbacks in shot 3).
- Whether File Manager refreshes live during saves.
- Save-prompt UI granularity (11 separate prompts or grouped).
- Remote client maximum resolution.
- Indexing time and on-device model speed (gates G1–G4).
- Whether deleted photos leave the index.
- Whether cameras exist.

`test-day/run-sheet.md` and `test-plan.md` are on v3.2.0 (round-16 copies in `build-v330/round2-docs/`); the run sheet carries the same gates line (G0–G5) and the "show strip" reply. If the two ever disagree with this script on order or gates, the run sheet wins on the day and this script is corrected after.
