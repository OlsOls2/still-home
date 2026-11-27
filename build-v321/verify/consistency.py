"""Cross-artifact consistency check for v3.2.1: counts, dates and wording across SKILL.md, references, quick-start and Round 2 docs."""
import re, glob, json, os
B = "/workspace/work/ugreen/build-v321"
files = {os.path.relpath(f, B): open(f).read() for f in [B + "/home-inventory-claim-pack/SKILL.md"] + sorted(glob.glob(B + "/home-inventory-claim-pack/references/*.md")) + sorted(glob.glob(B + "/round2-docs/*.md"))}
hl = json.load(open(B + "/synthetic-library/headline-numbers.json"))
res = []
def chk(name, ok, detail=""):
    res.append((name, bool(ok), detail))
def where(pat, flags=0):
    return [f for f, t in files.items() if re.search(pat, t, flags)]
# wording
chk("no 'send-ready' anywhere", not where(r"send-ready", re.I), where(r"send-ready", re.I))
chk("no 'ready to send' anywhere", not where(r"ready to send", re.I), where(r"ready to send", re.I))
chk("no 'Originals are never moved or changed' (old wording)", not where(r"never moved or changed"), where(r"never moved or changed"))
chk("'ready for you to check and send' in SKILL description, conversation, incident-paths, video", all(f in where(r"ready for (you|them|the user) to check and send") for f in
    ["home-inventory-claim-pack/SKILL.md", "home-inventory-claim-pack/references/conversation.md", "home-inventory-claim-pack/references/incident-paths.md", "round2-docs/demo-video-script.md"]))
chk("contents never changed + tag/album only on yes (SKILL scope)", re.search(r"contents are never changed; a tag and an album are added to them only on the user's yes", files["home-inventory-claim-pack/SKILL.md"]))
# counts: burglary default 4, letter 5, copies 11, with letter 12
burg = {f: t for f, t in files.items()}
bad11 = [f for f, t in files.items() if re.search(r"burglary[^.\n]{0,80}\b11 save prompts", t, re.I) and not re.search(r"with copies|copies:", t, re.I)]
chk("burglary 11 only ever stated as the with-copies count", not bad11, bad11)
need4 = ["home-inventory-claim-pack/SKILL.md", "home-inventory-claim-pack/references/incident-paths.md", "home-inventory-claim-pack/references/claim-pack-layout.md",
         "home-inventory-claim-pack/references/conversation.md", "home-inventory-claim-pack/references/validation.md", "home-inventory-claim-pack/references/quick-start.md",
         "round2-docs/run-sheet.md", "round2-docs/test-plan.md", "round2-docs/demo-video-script.md", "home-inventory-claim-pack/references/capability-map.md", "home-inventory-claim-pack/references/edge-cases.md"]
miss4 = [f for f in need4 if not re.search(r"(= ?|\b)4 save prompts|\(1 folder \+ 3 documents|1 folder \+ 3 documents = 4|\*\*4\*\* \(links only|4 by default|is links only by default \(1 folder \+ 3 documents = 4\)|\[N: 4\] save prompts", files[f])]
chk("burglary default 4 save prompts stated in every doc that gives a burglary count", not miss4, miss4)
chk("headline-numbers: burglary 4 / 5 / 11 / 12", (hl["fast_lane"]["save_prompts"], hl["fast_lane"]["save_prompts_if_letter_draft_prompts"], hl["fast_lane"]["save_prompts_with_copies"], hl["fast_lane"]["save_prompts_with_copies_if_letter_draft_prompts"]) == (4, 5, 11, 12))
chk("inventory first save 6 everywhere it is stated", all(re.search(r"\b6 save prompts|\[N: 6\] save prompts|= \[N: 6\]|\*\*6 save prompts\*\*|first save 6|Inventory 6", files[f]) for f in
    ["home-inventory-claim-pack/references/default-path.md", "home-inventory-claim-pack/references/validation.md", "round2-docs/run-sheet.md", "round2-docs/test-plan.md", "round2-docs/demo-video-script.md"]))
# letter after reply 4
chk("letter drafted after reply 4 (SKILL, incident-paths, capability-map, claim-pack-layout, conversation)", all(re.search(r"after reply 4|after the yes|after \"yes, save\"|after the user's \"yes, save\"|right after it|Only after the user's", files[f]) for f in
    ["home-inventory-claim-pack/SKILL.md", "home-inventory-claim-pack/references/incident-paths.md", "home-inventory-claim-pack/references/capability-map.md", "home-inventory-claim-pack/references/claim-pack-layout.md", "home-inventory-claim-pack/references/conversation.md"]))
chk("no 'After reply 3, the letter' left", not where(r"After reply 3, the letter"), where(r"After reply 3, the letter"))
# first 4 then more
f4 = 'Say "more" to check the other'
chk("first-4 'Say \"more\"…' line in SKILL, default-path, conversation, tonight-check, quick-start, test-plan, video",
    all(f4 in files[f] for f in ["home-inventory-claim-pack/SKILL.md", "home-inventory-claim-pack/references/default-path.md", "home-inventory-claim-pack/references/tonight-check.md",
                                 "home-inventory-claim-pack/references/quick-start.md", "round2-docs/test-plan.md", "round2-docs/run-sheet.md", "round2-docs/demo-video-script.md"]))
chk("no old 'or I'll carry on' batch line", not where(r"Tonight Check now, or I'll carry on"), where(r"Tonight Check now, or I'll carry on"))
rr = "What's in my living room that I never listed?"
chk("Room Recall before-loss trigger identical in SKILL, default-path, conversation, room-recall, quick-start, test-plan, video",
    all(rr in files[f] for f in ["home-inventory-claim-pack/SKILL.md", "home-inventory-claim-pack/references/default-path.md", "home-inventory-claim-pack/references/conversation.md",
                                 "home-inventory-claim-pack/references/room-recall.md", "home-inventory-claim-pack/references/quick-start.md", "round2-docs/test-plan.md", "round2-docs/demo-video-script.md"]))
# first prompt
fp = "If my home burned tonight, what could I prove?"
chk("first prompt identical in quick-start, test-plan, run-sheet, video", all(fp in files[f] for f in ["home-inventory-claim-pack/references/quick-start.md", "round2-docs/test-plan.md", "round2-docs/run-sheet.md", "round2-docs/demo-video-script.md"]))
chk("no 'What can Still Home do?' as the video/test prompt", not [f for f in where(r"What can Still Home do\?") if f.startswith("round2-docs")], where(r"What can Still Home do\?"))
# dates
for f in ["round2-docs/run-sheet.md", "round2-docs/test-plan.md", "round2-docs/demo-video-script.md"]:
    t = files[f]
    chk(f"{f}: window 28 Nov to 4 Dec 2026 and deadline 6 Dec 23:45 PT / 07:45 GMT 7 Dec",
        re.search(r"28 Nov(ember)? (and|to) 4 Dec 2026", t) and re.search(r"6 Dec 2026, 23:45 PT \(07:45 GMT, Mon 7 Dec\)", t))
chk("no stale test-day dates (22–28 Nov, 30 Nov, Tue 24 Nov, 1 Dec 07:45)", not where(r"22 and 28 Nov|22–28 Nov|30 Nov 23:45|Tue 24 Nov|1 Dec 07:45"), where(r"22 and 28 Nov|22–28 Nov|30 Nov 23:45|Tue 24 Nov|1 Dec 07:45"))
# internal paths
chk("no internal review/build paths in docs or Skill", not where(r"review/round|build-v3|/workspace/|r1[0-9]-[a-z-]+\.md"), where(r"review/round|build-v3|/workspace/|r1[0-9]-[a-z-]+\.md"))
# version
chk("version 3.2.1 in SKILL.md and all three docs", "Version 3.2.1" in files["home-inventory-claim-pack/SKILL.md"] and all("v3.2.1" in files[f] for f in ["round2-docs/run-sheet.md", "round2-docs/test-plan.md", "round2-docs/demo-video-script.md"]))
# shared folder
chk("shared-folder question in SKILL, default-path, incident-paths, validation, quick-start", all(re.search(r"shared folder", files[f]) for f in ["home-inventory-claim-pack/SKILL.md", "home-inventory-claim-pack/references/default-path.md", "home-inventory-claim-pack/references/incident-paths.md", "home-inventory-claim-pack/references/validation.md", "home-inventory-claim-pack/references/quick-start.md"]))
chk("old scope line removed ('plus shared folders you can open')", not where(r"plus shared folders you can open"), where(r"plus shared folders you can open"))
# removal
chk("removal steps (HomeInventory, insured-item tag, Home Inventory album) in SKILL and quick-start", all(all(w in files[f].replace("**", "") for w in ("HomeInventory", "insured-item", "Home Inventory album")) for f in ["home-inventory-claim-pack/SKILL.md", "home-inventory-claim-pack/references/quick-start.md"]))
# money
for m in ("£12,584.92", "£6,458.99"):
    chk(f"{m} in quick-start/run-sheet/video", all(m in files[f] or m.replace("£", "£[N: ") in files[f] for f in ["round2-docs/run-sheet.md", "round2-docs/demo-video-script.md"]))
ok = all(r[1] for r in res)
for n, o, d in res:
    print(("PASS " if o else "FAIL ") + n + (f"  -> {d}" if d and not o else ""))
print(f"\n{sum(r[1] for r in res)}/{len(res)} consistency checks pass")
