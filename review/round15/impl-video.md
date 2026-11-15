# Round 15 implementation: demo video script v5 → v5.1 (15 Nov 2026)

These are script and run-sheet edits only. Nothing has run on a NAS. I did not touch Devpost, review/round14/final-v310/, the Skill ZIP or the PDF. Every v3.1.0 figure is unchanged: £12,584.92 for 10 of 12, Proof Score 83% → 92%, £4,598, £5,626.99, £6,458.99, 4 replies, 5 and 11 save prompts (12 with the letter draft, 4 with links only), 2 items never listed, and T10 £2,508.99. A grep against v5 confirms them.

## Files
- `repo/round2/demo-video-script-v5.md`: backup of v5, byte-identical to the old file.
- `repo/round2/demo-video-script.md`: now v5.1. I wrote it to a temp file and moved it into place.
- `repo/round2/test-day/run-sheet.md`: matching edits, made through a temp file and a move. Backup of the pre-edit copy: `review/round15/backup/run-sheet-pre-impl-video.md`.

## Changes in v5.1
1. **Laptop through-line**
   - **Shot 3:** Sam replies "show strip", the trigger from conversation.md. The 12-cell strip is held for 4 s with the "–" missing month outlined.
     - Fallback 1: open the saved inventory file, which writes the strip after the words.
     - Fallback 2: the words alone, with a C-line ("It even names the one month with no photo.").
   - **Shot 6:** the exhibit-list scroll is replaced by the laptop's item block in `01-claim-letter`. It holds "Seen at home: [11] of the 12 months before the loss · not seen in [month] · last at home [date]" and "Value proof: E03 receipt", plus a callout from the same letter's summary line "… unchanged since inventory of [D]". After that comes 1 s on the E01 photo named in the block.
     - Fallback: the laptop's E03 row in `02-evidence-index`, which carries "unchanged since" and "k of 12 months".
   - Narration says "last seen at home". The close now ends on "The proof existed before the loss.", which I moved there from shot 6.
   - "Witness" and legal-evidence wording appear nowhere.
   - Dates are all [N:] placeholders. They are tied to the D build keys `first_proof.*` and `incidents.burglary_with_inventory.seen_at_home_before_loss["14-inch laptop"]`.
2. **Model brand blurred on both paths** (new hard rule 9, plus the shot 2 and AI-model sections). "On-device/local" or "cloud" stays readable. YouTube title, description, chapters (each ≥10 s) and thumbnail are specified with no third-party trademarks.
3. **Cloud hook:** "Still Home found [two] things Sam never listed, in ordinary photos." The script forbids "This NAS found" on the cloud path.
4. **Shot 4:** a 2 s pause on the "(Proof Score 83% → 92%)" action line.
5. **Fallback plan table**
   - T10 is the backup for Act 2. It gets its own act label and a C-line (55 words) that keeps the laptop's "last seen at home" line, which T10's letter also prints according to validation.md.
   - T30 is the backup for Act 3, with a C-line of 43 words. The hook then falls back to the over-limit line, because T30 has no "never listed" group.
   - Slow-act rule: keep the take and label it "×N · M min real". The scorecard gets a "Real run time" line.
   - A "never fake" list.
6. **Gates G0–G5 in GMT and PT** (PST, GMT−8, checked with convert_time for 22 Nov):

   | Gate | GMT | PT | Condition |
   |---|---|---|---|
   | G0 | 08:30 | 00:30 | Screenshots and model setting captured |
   | G1 | latest 11:00 | latest 03:00 | Indexing done, or skip T10/T30. Same if the Take A sweep takes over 30 min |
   | G2 | 16:00 | 08:00 | Hero inventory saved |
   | G3 | 19:00 | 11:00 | Act 2 done, with T9 typed by 18:30 GMT |
   | G4 | 22:00 | 14:00 | Act 3 done |
   | G5 | 07:00 D+1 | 23:00 D | Final backup |

   The take order is now a table keyed to the run-sheet steps and planned times. The old "decide by 10:00 GMT" rule is gone.
   - **Run sheet:** a gates paragraph is added under the table. Take A and Take B now use the script's replies ("The laptop", "show strip", "Yes, do the rest."). The old "my laptop" / "yes, check everything" wording is gone.
7. **Also folded in:**
   - The IMG_0201 "not found" check before Take B, with what to do if the photo is still indexed (r15-video F4).
   - The private continuous raw recording.
   - The v3.2.0 note: progress lines show as the same ×N scroll. The script says "It checks in batches." only if the take visibly pauses.

## Runtime
| Path | Time | Words | Speed |
|---|---|---|---|
| Expected (local model, no cameras) | 2:45 (165 s) | 312 | ~113 wpm |
| Cameras | 2:45 | 304 | — |
| Cloud | 2:45 | 319 | ~116 wpm |

- The expected path is 10 s under the 2:55 cap.
- The fastest shot is shot 6 at 125 wpm, apart from cloud shot 2 at 138 wpm, which is unchanged from v5.
- Worst stack (cloud + E9 + letter draft): about 327 words, still 2:45.
- Where the extra 7 s came from, against v5: +4 s strip, +2 s for the 83→92 pause, +1 s letter line.

## Open risks (need the NAS)
- Whether "show strip" is honoured at the first-proof step before the sweep. conversation.md lists that handler beside the draft-review templates. Fallbacks are scripted.
- Whether UGOS chat renders the strip legibly.
- How UGOS names the model, which decides what gets blurred.

## sha256
```
01399951c98734ddf3197e90b47b4fdcece9f81aa504984f24520cfd9a342ab5  repo/round2/demo-video-script.md (v5.1)
1b3fd638ebcb0648b447db25f51574411f55896355c1337e6666edf6b5ce7892  repo/round2/demo-video-script-v5.md (v5 backup = old file)
2a31d3b4790e01d1ea7d3ef8d2016a909c58d710287a2dea063bd1ca1e149830  repo/round2/test-day/run-sheet.md (was c558c67a…7929b)
c558c67a180cd3c4a167880e9920a577706c0a19af503d6b12aa771e11d7929b  review/round15/backup/run-sheet-pre-impl-video.md
```
