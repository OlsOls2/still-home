# Round 17 · Videographer + UI/UX panel (Still Home v3.2.0, script v5.2)

## Blockers before D
1. **Stale dates.** The script, run sheet and test plan say testing is 22–28 Nov and the upload is due 30 Nov. The rules say testing is **28 Nov–4 Dec**, with the deadline **6 Dec 23:45 PT (07:45 GMT 7 Dec)**. D may be tomorrow or in December. Rebuild `--as-of` for every candidate D, check the laptop still shows 11/12 with one "–" month, and replace every "Tue 24 Nov" example.
2. **"show strip" is off the default path.** The strip wording is only in conversation.md, which a normal run doesn't read. default-path.md's first proof has no strip, and quick-start never mentions it. This "never cut" beat is the least reliable one and can't be repeated by judges. Show the strip from the saved `home-inventory-[D]-part2` file instead, which always carries it (inventory-record.md).
3. **Prompt mismatch.** The video types "What can Still Home do?" but quick-start says "If my home burned tonight, what could I prove?" Use the quick-start line, adding the on-device sentence on path L, so judges re-test what they watched.

## Part 1 · Videographer
Script meets the rules (under 3:00, voice + captions + .srt, real footage, no music, brands blurred).

**Fixes**
- The hook spends 4 s on a push-in before any result. Put the result in frame 1.
- Shot 3 packs about 9 screen changes into 31 s, too much for a phone.
- Shrink the bug to one line; drop callouts that repeat captions.
- Cut the scorecard from 6 lines to 3.
- Audio: −16 LUFS fine; record room tone.

**Tightened shot list (2:44, cap 2:50, about 300 words at about 110 wpm)**
| # | Time | Screen (real take) |
|---|---|---|
| 1 Hook | 0:00–0:08 | Frame 1: Room Recall crop **"Seen in your photos, not on your inventory +"** (3 s) → IMG_0201 with its info panel (3 s) → lower third "Still Home · Skill on UGREEN AI NAS" (2 s). C: Tonight Check headline |
| 2 Real | 0:08–0:16 | System Info, model setting (brand blurred), Skill as UGOS lists it |
| 3 First proof | 0:16–0:40 | Quick-start prompt → opening question (2.5 s) → "The laptop" → home question and "yes" (2 s) → **seen-at-home line** (5 s) → receipt (2 s) → "Nothing has been saved" (1.5 s) → IMG_0031 reveal (3 s). No limit line, no chat strip |
| 4 Tonight Check | 0:40–1:00 | Sweep ×N → **headline** (3.5 s) → over-limit (2.5 s) → actions, pausing on 83%→92% (2 s) → Proof Score disclaimer (2.5 s) |
| 5 Save + strip | 1:00–1:16 | "[6] save prompts" (2 s) → File Manager split screen (4 s) → `-part2` open on the laptop's Seen-at-home words and strip, "–" outlined (4 s) → off-NAS line (2 s) |
| 6 Burglary | 1:16–1:52 | As v5.2 |
| 7 Room Recall | 1:52–2:18 | As v5.2 |
| 8 Scorecard | 2:18–2:34 | 3 lines: items, receipts and wrong matches; claim total; Room Recall, no-tick adds, misses and real minutes |
| 9 Close | 2:34–2:44 | "Know tonight what you could prove. The proof existed before the loss." |

**Capture checklist**
- 2560×1440 at 200% scale, 30 fps, high-bitrate local recording.
- Run a second backup recorder. Mark each take in `takes.md` (NAS time and GMT), and show the NAS clock once per take.
- Take order: G0 shots → Take A (decline) → T10 and T30 → Take B → Act 2 → Act 3 → pickups (reveals with info panel, File Manager, `-part2`). Get 2 clean passes per hero line.
- Back up hourly to laptop, external drive and private cloud.
- Download all outputs and the chat; check sha256 and run `score.py` off the NAS.
- **Final backup by 07:00 GMT D+1.** Nothing can be re-shot after the reset.

**Fallback cut**
- Room Recall fails: hook C, drop shot 7, give its 26 s to the holds, and the scorecard says "not run".
- No burglary hero by G3: use the T10 take and its C-line ("the photos you already had prove it").
- A cap is hit: show the partial "[k] of [n]" Tonight Check honestly.
- `-part2` strip won't render: hold "not seen in [month]".
- Minimum honest cut (about 2:05): shots 1C, 2, 3, 4, 5, 8, 9.

## Part 2 · UI/UX and simulated users
**First-time user.** The first proof arrives after 3 replies, which is good. Confusion points:
- (a) "4 checks now, 1 more at your first save" means nothing to a user.
- (b) "What can Still Home do?" is answered with a question.
- (c) The home question names a file (`IMG_0031`) the user can't see.
- (d) "…or I'll carry on" leaves the user unsure whether to reply.
- (e) Proof Score and SHA-256 are jargon.

**Judge skimming for 2 minutes.** On a small local model, they likely see only the opening and the first proof. The first proof carries value; the Tonight Check likely won't arrive.

| Path | Chat replies | NAS save prompts | Replies to first result |
|---|---|---|---|
| Tonight Check and save | 8 (9 with "show strip") | 6 | 3 |
| Burglary, with inventory | 4 | 11 (4 links-only) | 1 |
| Room Recall | 4–5 | 0 | 2 |

**Simulated user proxies (SIMULATED, not real people)**
- **[SIMULATED] Renter, burgled, no inventory.**
  - Works: fast lane, insurer deadline, "I won't send anything".
  - Confused by a home question mid-crisis, "value needed", 11 prompts, "links only".
- **[SIMULATED] Homeowner, yearly inventory.**
  - Unsure whether to type "carry on", and reads 83% against a payout.
  - Nothing reminds them next year.
- **[SIMULATED] Elderly, low tech confidence.**
  - Stalls at "Is that your home?" with no picture, and fears that "places" means tracking.
  - Save prompts appear outside the chat ("where do I press?").
  - A silent sweep reads as broken.
- **[SIMULATED] Judge on edge cases.**
  - Handled: sentimental template, declined save (E5), injected receipt, "where does my data go?".
  - Reads "found during this claim" as a fault until the cover note explains it.
  - Can't find "show strip".

**Trust**
- Strong: matched save sums, originals untouched, Photos reveals.
- Weak: "Nothing leaves your NAS" rests on the user's own word; file names instead of pictures.

**The one change that most raises User Value**
After the first batch of 4, **show the Tonight Check for those items automatically**, then: "Say 'more' to check the other [n−4]." This replaces "stop here / carry on".
- Every user and every judge re-test reaches the headline (provable £, over-limit items, 3 weekend actions, Proof Score) in about 5 replies, on any model speed.
- Ship it only if the package can change before D: re-run T1–T5 and `score.py transcript --kind tonight` on the mock harness, and keep no writes before a yes (the v3.3.0 lesson).
- If the package is frozen, put "say *stop here* after the first 4 for a quick Tonight Check" at the top of quick-start.

Smaller fixes: simpler probe line; "(open it in Photos to check)" on the home question.
