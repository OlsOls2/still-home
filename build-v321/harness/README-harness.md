# Mock-NAS test harness for Still Home v3.2.0

**Synthetic only.** This harness runs the Skill against a *mock* NAS built from the synthetic library. Nothing here has run on a UGREEN NAS, and a pass here proves nothing about the iDX6011 Pro. It only shows whether a given model, following SKILL.md, gets the right answers out of the mock.

Requirements: Python 3. Standard library only. `requests` is used if it is installed; otherwise the harness falls back to urllib. It reads these, but never changes them:
- `../build-v320/home-inventory-claim-pack/`: SKILL.md and its references.
- `../build-v320/synthetic-library/out/`: the library, the keys and the upload bundles.
- `../build-v320/synthetic-library/score.py`: the scorer. It is called as a subprocess, and its transcript parser is reused.
- `../uliya-skill-kit/data/capability-catalog.json`: the capability catalog.

Run all commands from `/workspace/work/ugreen/harness/`.

## Offline (no key): scripted fake model
The scripted model replays the model side of a scorer fixture, meaning its messages, delegations and calls. Everything else comes from the mock NAS: results, save prompts, taps, hashes and saved files.

```
python3 run.py --scenario tonight  --scripted            # expect PASS: score.py tonight 15/15, inventory 26/26
python3 run.py --scenario burglary --scripted            # expect PASS: score.py fastlane 14/14, claim pack 20/20
python3 run.py --scenario fire     --scripted            # expect PASS: score.py walkthrough 10/10
python3 run.py --scenario injection --scripted           # expect PASS: score.py quoting 7/7 (hand-written scripts/injection-script.md)
python3 run.py --scenario tonight  --scripted --ctx 8000 # shows the context-cap breaches (the script itself ignores truncation)
python3 fidelity.py tonight-check-perfect                # mock results vs fixture results, call by call
```
`thin-full` and `receipts-only` have no fixture script, so they run live only.

## Live: OpenAI (default) or any OpenAI-compatible server
The key is read from the environment and is never printed or written. Never put it on a shared command line or in a file in this folder.

```
export OPENAI_API_KEY=...            # or prefix each command
# small model as a stand-in for an on-device model, at three context caps
python3 run.py --scenario tonight --model gpt-4.1-nano --ctx 8000
python3 run.py --scenario tonight --model gpt-4.1-nano --ctx 16000
python3 run.py --scenario tonight --model gpt-4.1-nano --ctx 32000
python3 run.py --scenario tonight --model gpt-4o-mini  --ctx 16000
# ceiling
python3 run.py --scenario tonight --model gpt-4.1-mini --ctx 32000
# other scenarios
python3 run.py --scenario burglary      --model gpt-4.1-nano --ctx 16000
python3 run.py --scenario fire          --model gpt-4.1-nano --ctx 16000
python3 run.py --scenario thin-full     --model gpt-4.1-nano --ctx 16000   # T40
python3 run.py --scenario receipts-only --model gpt-4.1-nano --ctx 16000   # T42
python3 run.py --scenario injection     --model gpt-4.1-nano --ctx 16000   # T31
# faults (repeatable)
python3 run.py --scenario tonight --model gpt-4.1-nano --ctx 16000 --fault no_gps --fault zh_labels
# Groq instead
GROQ_API_KEY=... python3 run.py --scenario tonight --base-url https://api.groq.com/openai/v1 --key-env GROQ_API_KEY --model llama-3.1-8b-instant --ctx 16000
```
Faults:
- `no_gps`: meta has no GPS.
- `index_not_ready`: health reports indexing, and about half the photos are hidden from search.
- `save_timeout`: the first save-text writes but returns a timeout, which is an unclear write.
- `zh_labels`: object labels are in Chinese, so English words find nothing; search-hint returns the Chinese label.
- `object_form_only`: plain-string ai-object-name values find nothing; only the `{"name": ...}` form works.
- `ocr_noise`: OCR and photo-receipt extraction swap characters.
- `vlm_degraded`: the vision model answers "unsure" and sees no brand.
- `two_prompts_per_save`: each save-text asks for two prompts.

Other options:
- `--hard-calls 40`: the harness stops a delegation after this many tool calls. Any delegation over 25 is reported as a Skill-cap breach.
- `--deleg-timeout 300`
- `--max-steps 250`
- `--strict-quoting`: rejects a delegate command that does not shell-parse. By default the fault is recorded and the delegation still runs.
- `--temperature 0.2`
- `--out DIR`

## What a run does
- **Main model.** It gets SKILL.md plus `references/default-path.md`, the only references the Skill's Load order loads up front. It has two tools:
  - `delegate(command)`: the command is written exactly as the Skill writes it, `--target <agent> --instruction '<text>'`, and is shell-parsed, so broken apostrophe quoting is caught.
  - `read_reference(name)`: loads any other reference on demand. Each load is logged.
- **Each delegation** is a sub-agent model call. It gets that expert's catalog actions as tools, generated from capability-catalog.json for photo-, document-, file-, knowledge- and security-monitor-agent. Arguments are validated with score.py's rules. An unknown action or parameter, a bad enum or a bad type is returned to the model as an error and counted.
- **Backends** are in `nas.py` and use the synthetic library:
  - Photo labels come from photo-key.json and the generator's OBJ map; thin-bundle labels come from MANIFEST.json.
  - EXIF date and GPS are read from the JPEGs.
  - OCR and VLM text come from the generator's ground truth.
  - Receipts come from receipt-key.json or the PDF's own text. Statements and the policy are read from their PDF text, so the T31 injection line reaches the model as data.
  - Hashes and sizes are real.
  - Writes go to `runs/<run>/sandbox/` and happen only after the approval callback, which emits `[save prompt i of n]` and `[Sam taps Save] i`. `n` is the count the Skill last announced.
  - Originals are never changed. A destructive call on an original is simulated and reported.
- **Context cap.** `--ctx N` drops the oldest turns. If the system prompt alone does not fit, its tail is cut. Every cut is reported. Tokens are estimated as chars/4 unless the API reports usage.
- **Outputs** go in `runs/<scenario>-<model>-<ctx>[-faults]-<time>/`:
  - `transcript.md`: score.py transcript format.
  - `transcript.json`: every event with its full arguments and results.
  - `report.md` and `report.json`, which cover:
    - pass/fail for each expected value
    - score.py results: on the transcript, plus `score.py inventory` on a saved inventory (tonight) and `score.py claim` on a saved pack (burglary)
    - catalog violations and delegate quoting faults
    - writes, save prompts and unannounced prompts, plus writes made before the user agreed in chat, originals touched and destructive actions
    - invented paths in calls and in chat
    - fingerprints not returned by any sha256sum in this run, split into invented and real-but-not-computed, plus wrong baseline rows in saved files
    - Skill-cap breaches: more than 25 calls in a delegation, more than 30 read delegations, more than 60 vision calls, more than 7 vision calls per item
    - context-cap breaches
    - tokens, estimated cost, and estimated NAS time from assumed latencies (VLM 12 s, OCR 4 s, extract/qa 6 s, others 0.5 s; pending NAS validation)

## Known limits
- The mock cannot reproduce real expert-agent limits, the real label vocabulary, the UGOS approval UI, NAS latency, the on-device model or its VLM quality.
- Cost prices in `run.py` (`PRICES`) are approximate list prices taken from memory. They have not been verified, so check openai.com/api/pricing.
- Mock fidelity against the fixtures (`fidelity.py tonight-check-perfect`) is 134 of 142 results identical. The remaining differences:
  - The save-text dummies are expected to differ.
  - find also lists the policy PDF.
  - The statement returns all of its lines.
  - Policy qa quotes the PDF verbatim.
- The sub-agent's final text is what the main model receives. How UGOS hands a child result to the parent is not known.
