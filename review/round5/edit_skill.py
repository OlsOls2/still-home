import sys,re
p='SKILL.md'; t=open(p).read()
def rep(old,new):
    global t
    n=t.count(old)
    assert n==1,(n,old[:80])
    t=t.replace(old,new)

rep("- **Progress**: one line with real counts per read step. **Approvals**: before any write batch, one line per prompt and the exact count; keep a tally.",
"- **Progress**: one line with real counts per read step. Statuses are words first, symbols after. **Approvals**: before any write batch, the sum (\"1 folder + 7 copies + 4 documents = 12 taps\") and one line per prompt; before each prompt \"Approval [i] of [k] · [what]\"; if the NAS asks for more, say so with the new total ([references/conversation.md](references/conversation.md)).")

rep("whose name contains statement, invoice, receipt, order, valuation or policy.",
"whose name contains statement, invoice, receipt, order, valuation, policy, insurance or schedule.")

rep("Quote word for word, each with its clause or page, or write not stated: [the 16 policy questions from references/policy-check.md, written out]. Do not interpret or advise.'`\n\nApply",
"Quote word for word, each with its clause or page, or write not stated: [the 18 policy questions from references/policy-check.md, written out]. Do not interpret or advise.'`\n\nApply")
rep("or write not stated: [the 16 policy questions from references/policy-check.md, written out]. Do not interpret or advise.'`\n\nNo per-term",
"or write not stated: [the 18 policy questions from references/policy-check.md, written out]. Do not interpret or advise.'`\n\nNo per-term")

rep("Announce one line per prompt: up to 6 on a first run, 2 or 3 on a refresh.",
"Say first who on the NAS may see the album and tag (pending NAS validation) and offer \"file only\": the folder and the inventory file, no tag or album. Announce one line per prompt: up to 6 on a first run, 2 or 3 on a refresh. On \"file only\", run only the mkdir part of the next delegation and no album delegation.")

rep("filename-hint [home-inventory-YYYY-MM-DD, with -2 if that date exists; or specified-items-request-YYYY-MM-DD; or renewal-check-YYYY-MM-DD]",
"filename-hint [home-inventory-YYYY-MM-DD, with -2 if that date exists; or specified-items-request-YYYY-MM-DD; or renewal-check-YYYY-MM-DD; or home-inventory-summary-YYYY-MM-DD]")

rep("Finish with the inventory-saved template: email the inventory file to yourself (the code is the fallback) and the renewal nudge. The Skill cannot send email or write outside the NAS.",
"Finish with the inventory-saved template: the steps to email the inventory file to yourself, or a one-page printable summary (one more approval, on a yes), and the renewal nudge. The Skill cannot send email or write outside the NAS.")

rep("Infer type and window and confirm both in one line. Then:",
"Infer type and window and confirm both in one line; the loss type picks the opening message. Then:")

rep("list its files with tag-filter using the returned tag id. If there are no results, say so.'`",
"list its files with tag-filter using the returned tag id. Also run find under the home folder with type documents, max-depth 4 and limit 20 for each pattern *policy*, *insurance* and *schedule*, and return path and modification time. If there are no results, say so.'`")

rep("Without one: error E3, then Step 10.",
"Without one: error E3, then Step 10. A found policy is offered by name (Step 5 on a yes); never ask for a file name first.")

rep("search-picture with ai-object-name set to the object word and end-time [incident start as YYYY-MM-DD]. Keep at most 10 photos",
"search-picture with ai-object-name set to the object word, end-time [incident start as YYYY-MM-DD], page 1 and page-size 100. Keep at most 10 photos")

rep("Drop photos taken after the incident start. Run the Step 4 delegations on these files and match with [references/inventory-record.md](references/inventory-record.md).",
"Drop photos taken after the incident start. Run the Step 4 delegations on these files and match with [references/inventory-record.md](references/inventory-record.md). Then run the Step 2b delegation for these items with the window ending in the incident month and end-time the incident start, so every claimed item gets its seen-at-home line, with or without an inventory.")

rep("Ask which rooms (default: those already named) and state the cap, then per room ([references/room-recall.md](references/room-recall.md)):",
"Ask which rooms (default: those already named), state the cap and ask whether to use or skip photos with people, then per room ([references/room-recall.md](references/room-recall.md)):")

rep("Run search-screen with category scene and keyword [room word]; if that is empty, run search-classify with category file-image-recognition and keyword [room word]. [If the user named a folder instead: run search-picture with dir set to that folder and the same start-time and end-time.] Run meta on every result and return",
"Run search-screen with category scene, keyword [room word], page 1 and page-size 100; if that is empty, run search-classify with category file-image-recognition, keyword [room word], page 1 and page-size 100. If both are empty or return only categories, run search-picture with ai-object-name set to each of [the everyday objects for this room from references/room-recall.md], the same start-time and end-time, page 1 and page-size 100, and keep photos returned for at least 2 of them. [If the user named a folder instead: run search-picture with dir set to that folder and the same start-time and end-time.] Run meta on at most 100 results and return")

rep("Only ticked items go on, through Step 10; nothing unticked is written. Photos showing a person only date items and stay out of the pack.",
"Only ticked items go on, through Step 10; nothing unticked is written. Photos showing a person only date items and stay out of the pack; on \"skip\" they are dropped as soon as the image check reports a person.")

rep("Run search-picture with start-time [incident start as YYYY-MM-DD] and end-time [today as YYYY-MM-DD], at most 60 photos, as candidate damage photos. Run search-picture with ocr-contains TOTAL and the same start-time, as candidate receipt photos. Run search-screen with category scene and each room word as keyword: [rooms affected], keeping at most 10 photos per room taken before [incident start], as the before gallery. For every photo return",
"Run search-picture with start-time [incident start as YYYY-MM-DD], end-time [today as YYYY-MM-DD], page 1 and page-size 100, at most 60 photos, as candidate damage photos. Run search-picture with ocr-contains TOTAL, the same start-time, page 1 and page-size 100, as candidate receipt photos. Run search-screen with category scene, page 1, page-size 100 and each room word as keyword: [rooms affected], keeping at most 10 photos per room taken before [incident start], as the before gallery. For every photo, at most 100, return")

rep("Announce one folder, N copies and S saved files (N + S + 1 prompts), with the full-pack count as the alternative. Originals stay where they are.",
"Announce the sum: 1 folder + N copies + S documents, plus 1 per name clash (two evidence files with the same name), and about how long it takes; the full-pack count is the alternative. Before each prompt: \"Approval [i] of [k] · [what]\". Originals stay where they are.")

rep("Copy, never move, each of these files into that evidence folder with cpmv type copy and overwrite false, one file per call: [evidence paths in exhibit order, plus camera snapshot paths from Step 12a].",
"Copy, never move, each of these files into that evidence folder with cpmv type copy and overwrite false, one file per call: [evidence paths in exhibit order, plus camera snapshot paths from Step 12a]. For each file marked name clash: [exhibit numbers whose file name repeats an earlier one], first create evidence/[exhibit number] with mkdir and copy that file into it instead.")

rep("- **Version 2.1.0**: Room Recall, Possession Timeline, Renewal Watch, policy gaps, Receipts to file album, round-4 conversation fixes ([references/changelog.md](references/changelog.md)).",
"- **Version 2.2.0**: name clashes handled, search caps, an object fallback for Room Recall, words before symbols, approval tally, privacy and US wording ([references/changelog.md](references/changelog.md)).")
open(p,'w').write(t)
print(len(t.encode()))
