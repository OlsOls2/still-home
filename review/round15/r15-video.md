# R15 videographer review: demo-video-script.md v5 (Round 2)
Reviewer: r15-video · 2026-11-15 · Scope: `repo/round2/demo-video-script.md` (v5), checked against `review/round14/final-v310/` (zip `references/validation.md` and `conversation.md`, proposal PDF) and `review/round14/RULES.md`. Nothing here has run on a NAS.

## 1. Verdict
The script is ready to shoot and meets every Round 2 video rule on paper. All the v3.1.0 figures match the copy (£12,584.92 for 10/12, 83%, £6,458.99, 4 replies, 11 save prompts, 2 never listed). What's left is test-day planning: a slow local model, gates that don't line up with the take order, and a trademark gap on the model-name shot.

## 2. Findings
| # | Sev | Where | Evidence | Conf |
|---|---|---|---|---|
| F1 | **high** | Shot 2 L path | Only the cloud path blurs the provider. An on-device model name in the setting page (e.g. a Qwen- or Llama-style brand) is a third-party mark. | high |
| F2 | **high** | Contingencies / take order | It says "Decide by 10:00 GMT", but the day opens at 08:00 GMT and indexing time is unknown. The first vision test (T30) is step 4 and the hero Act 3 is step 7. You can't decide by 10:00. There's no plan for *slow*, only for *failed*. | high |
| F3 | medium | Shot 1 hook, cloud path | "This NAS found…" is wrong if a cloud model did the vision step. | high |
| F4 | medium | Take order step 4 (T30) | It's still unknown whether deleted photos leave the index. If IMG_0201–0206 are still indexed during Take B, the soundbar or mixer could land in the inventory, and "2 never listed" (the hook) would drop. | medium |
| F5 | medium | Fallbacks | It doesn't use the existing tests as backup footage. T10 (burglary with no inventory) and T30 (fire with no inventory) are natural safety copies of Acts 2 and 3. | high |
| F6 | low | Shot 4 | "83% → 92%" appears only inside a 4 s scroll and the narration never says it. Hold the lens action line for 2 s. | high |
| F7 | low | Prep | `test-day/run-sheet.md` and `test-plan.md` are still on v3.0.0 (4 prompts, 1080p, `Claim-2026-10-28`). On the day, someone will read the wrong sheet. | high |
| F8 | low | Upload | The YouTube title, description, thumbnail and chapter names must follow the no-trademark rule too. Not in the checklist. | medium |

## 3. Single highest-upside feasible improvement
Build **a timed run-sheet v5** (one page, GMT and PT columns) that merges the script's take order with go/no-go gates and backup sources:
- **G0** System Info, model, clock and zone screenshots by 08:30 GMT.
- **G1** Indexing done.
- **G2** Take A timed. If the sweep takes over 30 min, skip T10 and T30 unless they're needed as backups.
- **G3** Take B saved by 16:00 GMT.
- **G4** Act 2 by 19:00.
- **G5** Act 3 by 22:00.
- **G6** Backup by 07:00 D+1.

About 2 h of work, low risk, can be done before 21 Nov with no NAS. It protects the only artefact judges watch.

## 4. Urgent fixes (before 21 Nov, no NAS needed)
1. **F1:** blur the model brand name on both paths and keep the words "on-device"/"local" (or "cloud") readable. Add a caption: "on-device model selected".
2. **F3:** cloud-path hook should say "Still Home found [N: two] things Sam never listed, in ordinary photos."
3. **F4:** after T30, search Photos for IMG_0201. If it's found, skip re-uploading before Take B and log it. The hook and scorecard use whatever Room Recall shows.
4. Fold in this **fallback matrix**. The rule is to cut, never fake: a cut feature isn't narrated, a backup take gets its own C-line, and every miss is said on the scorecard.

| Fails / slow | Footage source | Narration change |
|---|---|---|
| Slow (any act) | Same take, ×N labelled with real time ("×40 · 22 min real") | None. Also put "Run time per act" on the scorecard: honesty turns slowness into validation |
| Act 1 (Take B) | Take A for shots 3–4. Shot 5 only if some save worked | If nothing saved: drop shot 5 and give its time to the holds |
| Act 2 (hero) | T10 pack (no inventory) | Drop "unchanged since Sam's inventory… existed before the loss". Say "even with no inventory saved" |
| Act 3 (hero) | T30 take (ticked none) | Counts from that screen. Hook falls back to the over-limit line |
| Policy not parsed | As in v5 | As in v5 |
| Everything breaks | Show the failure lines (E-lines) plus the scorecard | Say plainly what didn't run. Never use slides instead of a run |

5. **Recording settings** (on top of v5): OBS on the laptop, 2560×1440 at 30 fps, CQP 16–18, MKV with auto-remux. Keep one continuous raw recording plus a marker per take, and archive it privately as proof the edit is honest. Voice-over in your own voice: 48 kHz, −16 LUFS, −1 dBTP, no music. Show the NAS clock in a 1 s pickup per act. Export H.264 1440p at 16–24 Mbps (YouTube serves VP9 at 1440p). Upload as Public and check the link signed out.

## 5. Shot list: capture priority (from v5, by take)
**Must have:** S2 System Info, model page and Skill listing (G0). From Take B: probe line, home question, the "Seen at home" line, the IMG_0031 reveal, Tonight Check hero line, the save split with File Manager. From Act 2: window line, wristwatch "weakest proof" line, Quick pack line, the 11-prompt sum, evidence-folder split, "7 of 7 unchanged", exhibit list. From Act 3: the "Seen in your photos, not on your inventory +" group, IMG_0201 reveal with info panel, walk-through total, "Added without a tick: 0". Plus terminal output of the three `score.py` runs.

**Backups:** Take A (shots 3–4), T10 pack, T30 list, E-lines if they appear.

**Nice to have:** IMG_0203 reveal, Renewal (T19) line, the 83%→92% lens action held.

**Honest editing rules:**
- Cutting waiting time is fine if it carries a ×N label with real elapsed time.
- Never reorder results within a take.
- Never put lines from one take next to another take without a hard cut and an act label.
- Every number is read off that take's frame into `takes.md`.
- Extra save prompts stay in.
- The scorecard shows misses.

Timing works: 297 words in 158 s (about 113 wpm), with 17 s of slack against the 2:55 cap.

## 6. Unknowns
These can only be settled on the day:
- How UGOS names the model and where its setting page is
- Indexing time
- On-device model speed and context window, which decide whether a full sweep finishes
- Whether File Manager refreshes live
- How the save prompts are grouped
- Maximum resolution of the remote client
- NAS time zone
- Whether a remote-access client shows third-party branding
