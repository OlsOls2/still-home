# R15 · PE · Round 2 reliability (iDX6011 Pro, on-device model, judges' data)

## 1. Verdict
Careful design, but it assumes a strong parent model and children that behave like programs. With a small local model and a sparse judge library, the likely result is a stall or an E1 stop. That costs Technical Quality and User Value; it is not a gate.
The fixes are a Lite profile, LLM-sized batches and no dead ends. All are wording or limit changes, harness-testable before 21 Nov.

## 2. Failure modes, ranked by likelihood × impact (all pending NAS validation)
| # | Sev | Failure · evidence | Conf |
|---|---|---|---|
| 1 | high | **Context overload.** Spine instructions are about 141 KB (~35k tokens): SKILL.md 21 KB, conversation.md 32 KB, capability-map.md 28 KB, plus 6 more refs. On top come ~20 delegation results. An 8–32k-context model will drop rules such as save-prompt numbering, quoting and "never return a position". | med-high |
| 2 | high | **Child batches sized for code.** Step 2b is 12 items × 60 meta (~720 calls in one delegation). Step H has 100 meta reads, plus up to 150 vision calls. Experts are LLM agents (kit `cli-usage-rules.md`), so expect timeouts, truncation or invented summaries. At 5–20 s per VLM call, that is 12–50 min (SKILL.md L66, L82, L114). | high |
| 3 | high | **Judge data ends at E1.** "No item photos: stop" (`edge-cases.md` L38). The index fallback fires only when health is "not ready" *and* every search is empty. Fresh uploads, no GPS or receipts-only libraries all hit E1. | high |
| 4 | high | **Object vocabulary.** `ai-object-name` is typed `object` with no example, and labels may be non-English. The Probe checks the format, not the words. A mismatch empties every search, which leads to #3. | med |
| 5 | med-high | **save-text payload.** An 8–15 KB inventory goes inline in one single-quoted instruction with `'"'"'` escapes, so truncation or a broken quote is likely. `content-ref` is unused (SKILL.md L146). | med |
| 6 | med | **Save-prompt friction.** The burglary pack needs 11 prompts and a first save 5–6, so a judge may stop tapping. Multi-prompt approvals would break the announced counts. | med |
| 7 | med | **Parent arithmetic.** Totals, Luhn, the 40-delegation cap and month buckets go wrong on small models. The provenance check exists only in score.py. | med |
| 8 | med | **GPS "cell" maths inside the child** (Step H, 1, 2b): miscounts or leaked positions. | med |
| 9 | low-med | **OCR/VLM serial and receipt quality.** Already hedged as "please check". | high |
| 10 | low | **Indexing lag.** Handled only if health reports progress. | low |

## 3. Highest-upside feasible improvement: Lite profile plus mock-NAS harness
**Package changes** (no new feature, effort 1–2 days, low risk once harness-tested, no NAS needed):
1. **Lite profile** as the default: 5 items, ≤10 meta and ≤2 VLM calls per item, Step H only if a GPS field exists, Tonight Check within ~8 delegations, then "more" in batches.
2. **One item per Step 2b delegation**, at most ~25 tool calls per delegation.
3. **Replace the E1 stop.** Run `find` type image, then `meta`, then VLM on ≤10 photos. A receipts-only library still gets a Tonight Check.
4. **Vocabulary probe** via `search-hint`/`search-classify`; record the label that hits.
5. **save-text**: use `content-ref` if the probe shows it works. Otherwise split into summary, items and fingerprints files, with the prompt count announced.
6. **Spine-only wording file** (~10 KB), so branch and validation refs never load by default.
7. **Reply 4 asks**: "copy 7 files (+7 prompts) or links only (4)".

**Mock-NAS harness: feasible before 21 Nov.** About 1,000 lines of Python, 2–3 days, under $10 of API spend on Olly's key.
- **Tools** are generated from `capability-catalog.json`, so enums and required parameters are validated.
- **Backend** is `synthetic-library/out/nas`: JPEGs with EXIF date and GPS, `photo-key.json` as the object/OCR index, real `stat`/`sha256sum`, and sandboxed writes with an approval counter.
- **Agents**: an LLM parent with SKILL.md plus `delegate`/`read_reference`, and LLM children with the catalog tools. Vision uses a real VLM or a stub.
- **Model sweep**: Groq Llama-3.1-8B capped at 8k, 16k and 32k, versus a 70B or GPT-4o-mini.
- **Faults injected**: object-form values, no GPS, foreign labels, unfinished index, write timeouts, 2 prompts per call, a sparse judge library.
- **Scoring**: emit score.py's `[call]`/`[result]` transcript and reuse `catalog_faults`, `provenance_faults`, `write_order` and the inventory/claim scorers.
- **Catches**: context loss, broken quoting, oversized batches, invented paths or SHA values, writes before approval, T31 injection, E1 dead ends.
- **Misses**: real expert limits, real vocabulary, the approval UI, NAS latency, on-device VLM quality.

## 4. Urgent fixes and the first hour of test day
- **Before 21 Nov**: build the harness, then make changes 1–7. Leave Round 1 untouched.
- **First hour, in order**:
  1. Model setting and any context limit.
  2. Skill installs and triggers on "make a list of my valuables for insurance".
  3. Timed single delegations: `health` output; `search-picture` "laptop" in plain vs object form and English vs the `search-hint` label; `meta` GPS fields; one `vision-vlm` latency.
  4. `save-text` with ~12 KB containing an apostrophe: prompts per call, `outputFile`, `qa` re-read of the Markdown.
  5. One `cpmv` and its prompt count; `extract` receipt on a PDF and a JPG.
  6. A delegation with 30+ calls to find the expert's limit, then set the Lite caps.
  7. Cold judge run: 5 fresh no-GPS photos and 2 PDFs, straight after upload.

## 5. Unknowns
- Judges' own data vs the assigned library.
- Model size and context window.
- Expert step and time limits.
- Label language.
- Whether `content-ref` works.
- Approval granularity.
- Whether UGOS loads refs lazily.

Sources: frozen ZIP; `uliya-skill-kit/data/capability-catalog.json` and refs; `repo/round2/` test-plan, preflight, `score.py`, `photo-key.json`, `make_photos.py`.
