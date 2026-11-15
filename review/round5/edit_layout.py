p='claim-pack-layout.md'; t=open(p).read()
def rep(old,new):
    global t
    assert t.count(old)==1,old[:70]; t=t.replace(old,new)
rep("| `evidence/` | Copies of the evidence files, original names unchanged |",
    "| `evidence/` | Copies of the evidence files, original names unchanged; a file whose name repeats an earlier one sits in `evidence/[exhibit number]/` |")
rep("Files are copied with cpmv type copy and overwrite false, one file per call (one prompt each); existing files are never overwritten.",
    "Files are copied with cpmv type copy and overwrite false, one file per call (one prompt each); existing files are never overwritten. **Name clash**: when two evidence files share a name (two `IMG_0412.jpg` from different phones, two `receipt.pdf`), the parent marks the later one before announcing; its folder `evidence/[exhibit number]` is made with mkdir (one extra prompt) and the copy goes in there. The index lists its real path, for example `evidence/E05/receipt.pdf`, and the clash is reported in chat.")
rep("- Prompts = 1 folder + number of copies + number of saved files (3 or 4), plus 1 if the letter draft prompts. The exact number is stated once, before starting; the full-pack number is the alternative in the same message.",
    "- Prompts = 1 folder + number of copies + number of saved files (3 or 4), +1 per name clash, plus 1 if the letter draft prompts. The exact number is stated once, before starting, as a sum (\"1 folder + 7 copies + 4 documents = 12 taps, about a minute\"); the full-pack number is the alternative in the same message. Each prompt is then introduced as \"Approval [i] of [k] · [what]\" (templates in [conversation.md](conversation.md)).")
rep("- Language: the user's conversation language. Terms: UK-first (\"claim letter\", \"excess\", \"specified items\"); currency as printed.",
    "- Language: the user's conversation language. Terms: UK by default (\"claim letter\", \"excess\", \"specified items\", \"crime reference\"); US terms for US users (\"deductible\", \"scheduled items\", \"police report number\"), from the wording sets in [conversation.md](conversation.md); currency as printed.")
open(p,'w').write(t)
