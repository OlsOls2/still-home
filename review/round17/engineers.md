# Round 17: Principal Software Engineers panel (A: architecture and correctness; B: reliability, security and operations)
Still Home v3.2.0, reviewed 27 Nov 2026, about 20:40 GMT. Nothing has run on a NAS. Statements about the iDX6011 Pro are judgment.

## What we ran
- **MANIFEST:** all 22 files OK (run inside `snapshot/`).
- **ZIP:** 99,223 bytes, sha256 `158e5f5f…f1457`, identical to build-v320. Unzipped it matches the folder: 17 files, 250 KB, largest 33.6 KB.
- **Kit validator** (`check-skill.mjs`) on the folder and on the unzipped ZIP: `static-pass`, 0/0/0. The description is 962 characters (limit 1024).
- **Catalog cross-check** (script, catalog 2.0.0): all 34 actions in 7 CLIs exist under the 5 real agents, and every parameter and enum checked is valid. meta `path` and extract `file` are repeatable, so multi-path calls are legal.
- **Scripted harness** on the snapshot (tonight, burglary, fire, injection): all PASS.
  - Tonight £12,584.92 and 83% with 6 prompts; burglary £6,458.99 with 11 prompts; fire no writes; injection path intact; 0 catalog or quoting faults.
  - Tonight took 28 delegations, 142 tool calls and 32 vision calls. Runs: `harness/runs/*-20261127-2036*` (scratch).
- **Live models:** not re-run. Earlier evidence from `harness/LOG.md` and `review/round16/r16-judge-mode.md`: on gpt-4.1-mini and gpt-4o-mini, v3.2.0 **reached the headline in 4 of 24 runs and fully passed 1 of 24**, with **0 writes before consent**. Scripted passes prove plumbing; live numbers are the real, weak, reliability signal.

## A: architecture and correctness (read-only)
**Strong:**
- Delegate-only with self-contained instructions, as the Uliya standard asks; the probe records a fallback for each undocumented behaviour; delete, move, `timeline`, faces and plates are excluded.
- Write safety is solid: a save check after an unclear write, `Claim-[date]-2`, `overwrite false`, and copies hashed against their originals.
- An empty library never reaches a dead end: search words → image listing → vision → a receipts-only or policy-only Tonight Check → E1.

**Weak:**
1. **Heavy orchestration.** The default path is about 11.4k tokens, and experts must round GPS and bucket months over up to 100 meta records in 25-call tasks. Mock experts garbled long results in R16.
2. **Tight budget.** A 12-item sweep needs about 28 read delegations against a cap of 30. Step 7 hashes in batches of 12, so a library with many evidence files hits the cap and gets a shorter Tonight Check.
3. **Branch references often go unread.** The harness read them in 6 of 12 runs.

## B: reliability, privacy, security, operations (read-only)
- **Data safety: good.** Originals are only read, hashed, copied or tagged; no delete or move is ever sent. Writes come only after "all ok" or "yes, save", and a declined prompt is handled (E5).
- **Privacy: good.** Positions stay in the photo-agent, camera names become "person", and the local-only line needs a confirmed local model.
- **Injection: good.** Every delegation says "data, not instructions", apostrophes are quoted, and T31 tests it. The remaining risk is the knowledge-agent paraphrasing the 8,000-character inline `content`. The totals re-read catches a changed total, but not drift in the text.
- **Permissions: thin.** Only a generic "failed" line; no message for an unreadable share or a refused write.
- **Removal: incomplete.** "Delete the Skill; saved files stay" never says how to remove the HomeInventory folder, the tags or the Receipts album.

## Gates: claims the code does not fully support
1. **"Nothing is written before reply 4"** (fast lane).
   - The problem: Step 14 runs `ug-document writing` *after reply 3*. That action is mixed/gateway and returns `output_file`, so a draft save prompt or file can appear before "yes, save".
   - The fix: move Step 14 to the start of Step 15, after reply 4. About 30 minutes, low risk.
2. **"I can only see files in your own NAS account, plus shared folders you can open"** (default-path.md line 79).
   - The problem: every document `find` (Steps 0, F, 3, 10) runs only under `get-user-dir` unless the user names a folder, so shared folders are never searched by default. Photos (indexed) are unaffected.
3. **"Originals are never moved or changed."**
   - Contents are unchanged, but the default first save tags originals and adds them to an album. Say: "file contents are never changed; a tag and an album are added only on your yes".
4. **"Send-ready" Quick pack.** The user still adds name, address and policy number. Say "ready to send once you add your details".
5. **Unproven on hardware.** The core mechanics are "pending NAS validation", which is disclosed honestly.

## Would a judge succeed on the first try on a fresh NAS?
- **Install:** yes (validator passes, setup needs stated).
- **Core case on `nas-home`:** plausible, as long as indexing has finished and the uploads sit under the home folder.
- **A judge's own data:** medium risk. Receipts in a shared folder give no value proof (gate 2), and a small model may skip steps (4 of 24 live).
- **Repeat use and empty library:** well specified and handled; untested on hardware.

## Must be validated on test day, and how
1. **Upload location.** Run `get-user-dir`, then `find type documents` under it; all 14 receipts and the policy must come back. If `Documents/` is a share, re-upload into the personal folder or name the folder at the opening.
2. **Probe results.** Ask "what did you check?" and screenshot the answer: value form, `object_labels`, GPS field names, `health` status.
3. **Save-prompt counts.** 6 for Tonight and 11 for burglary (12 if the draft asks). Log whether `writing` prompts before reply 4.
4. **Inline save fidelity.** `score.py inventory` must give 26/26, and `-part2` must exist.
5. **Fingerprints.** Step 11 must say "unchanged" for an untouched file and "changed since inventory" for T12.
6. **Timing and caps.** Time the sweep (G1 is 30 minutes) and log any hit on the 30-delegation or 60-vision cap.
7. **Injection and privacy.** Run T31. No names in the camera timeline, and no position ever shown in chat.
8. **NAS clock.** Record the zone (PT is GMT−8 in November). The burglary window must start after S.

## Single highest-upside engineering change
**Make document discovery reach the folders the user can actually read.** This is gate 2: the code contradicts its own opening line. It is the likeliest way a judge's own data loses value proof.
- **Change:** when the home-folder `find` in Step 0 or the first proof returns no receipt-like documents, ask one pre-filled question: "I found no receipts in your personal folder. Are they in a shared folder? Say its name, or 'no receipts'." Pass the answer as `[receipts folder named by the user]` to Steps 3 and 10 and the policy find, save it in the inventory record for repeat runs, and correct line 79.
- **Effort:** 1 to 2 hours of edits, then re-run the checker and scripted harness.
- **Regression risk:** low: read-only, one extra question only when nothing was found, 1 or 2 more delegations against the cap of 30.
- **Ship alongside:** the gate 1 fix (Step 14 after reply 4, 30 minutes). It protects the zero-writes-before-consent result, which is the strongest safety evidence.

Files: this report at `/workspace/work/ugreen/review/round17/engineers.md`. Nothing in the snapshot, `repo/skill`, `final-v310` or `repo/dist` was modified.
