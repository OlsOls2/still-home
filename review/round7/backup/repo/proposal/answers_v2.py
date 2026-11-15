# Proposal v2.2.2 content (5 November 2026), Skill v2.2.2. Display title "Still Home: Home Inventory Claim Pack" (Skill name and ZIP unchanged). Page 1 tells one synthetic household story: every card comes from the T1-T9 library. Single source for the PDF, answers-v2.txt and word counts.
# Every figure comes from repo/round2/synthetic-library/headline-numbers.json or score-results.txt.

TITLE = "Still Home: Home Inventory Claim Pack"
PROMISE = "After a burglary, fire or flood: proof of what you owned, what it cost and that it was still at home, from photos already on your NAS."
META = "UGREEN Hackathon 2026 on AI NAS \u00b7 Round 1 proposal \u00b7 Track: Automate Your Workflow \u00b7 Skill: home-inventory-claim-pack v2.2.2 \u00b7 5 November 2026"

STORY_LABEL = "One household \u00b7 synthetic test data"
# Story cards (not answers): (caps label, big figure, body, note)
CARDS = [
    ("BEFORE ANY LOSS", "83%", "proof found for 10 of 12 items, \u00a312,584.92 in all",
     "! Laptop and camera (\u00a34,598) are over your policy\u2019s \u00a31,500 per-item limit and not listed on it."),
    ("STILL AT HOME", "11 of 12", "months the stolen laptop was photographed at home", "Nov 2025 \u2013 Oct 2026"),
    ("THE MORNING AFTER", "\u00a36,458.99", "burglary claim \u00b7 7 proof files, all unchanged since your inventory \u00b7 letter ready",
     "Tell your insurer by 27 Nov"),
]
STRIP = "NDJFMAMJJASO"   # stolen laptop at home Nov 2025 to Oct 2026; April 2026 missing (headline-numbers.json incidents.burglary_with_inventory.seen_at_home_before_loss)
STRIP_GAP = 5
RIBBON = ["Files stay on your NAS", "Originals never moved", "You approve every save", "Quotes, never advises"]

Q = [
 "1. One sentence: what does the Skill do?",
 "2. Who is the target user and problem?",
 "3. What is your proposed solution?",
 "4. What is the core user flow?",
 "5. What substantive difference does it offer compared with existing tools or conventional AI?",
 "6. Which UGREEN AI NAS capabilities are used, and at which step?",
 "7. What was your technical approach?",
 "8. What is the current development status?",
 "9. What is your final validation plan?",
 "10. Are there any known limitations?",
]

A1 = ('It turns photos and receipts already on your NAS into a fingerprinted home inventory and, after a burglary, flood or fire, an insurer-ready claim pack.')

A2 = ('Insured households. After a break-in, the insurer asks: can you prove you owned it, and what did it cost? Most of us took that proof years ago in photos and receipts. Nobody can find it that morning.')

A3 = ('Inventory mode matches photographed valuables to receipts or statement lines, keeps ownership and value proof apart, quotes policy limits and fingerprints every proof file. Incident mode re-checks them and builds a theft or damage pack.')

# Q4 as an exchange: (speaker, text)
A4 = [
 ("You", "Make a list of my valuables for insurance."),
 ("Skill", "You could prove \u00a312,584.92 for 10 of 12 items. Laptop and camera: over your policy\u2019s \u00a31,500 per-item limit and not listed on it."),
 ("You", "We were burgled last night: laptop, wristwatch, console."),
 ("Skill", "Between 18:00 and 08:00? I\u2019ll copy 7 proof files, all unchanged since your inventory: \u00a36,458.99. You approve each save."),
]

A5 = ('Proof it was still at home, not just bought: each item gets a 12-month strip of at-home photos (positions never saved). After a fire, Room Recall spots unlisted items in everyday photos from the year before; only ticked items are added. Per-item and valuables limits, quoted from your policy, are checked before a loss and at each renewal (Renewal Watch). Inventory apps need typing; chat AIs can\u2019t see your files.')

# Q6 as a table, grouped by expert agent so each CLI is attributed correctly: (agent and CLI, steps, actions)
A6_HEAD = ("Agent (CLI)", "Phase", "Actions")
A6 = [
 ("photo-agent (ug-photo)", "finding items, seen at home, Room Recall", "search-classify, search-picture, search-screen, meta, vision-vlm, vision-ocr, create-album, create-album-condition"),
 ("document-agent (ug-document)", "receipts, limits, letter", "extract, qa, reconcile, writing"),
 ("file-agent (ug-filesystem, ug-filemgr)", "fingerprints, copies", "sha256sum, tag-add-file, mkdir, cpmv"),
 ("knowledge-agent (ug-knowledge)", "inventory, voice note", "save-text, audio-transcription"),
 ("security-monitor-agent (ug-surveillance)", "camera events", "cameras, event-timeline, event-evidence"),
]

A7 = ('Pure-orchestration SKILL.md (Uliya standard) delegating to five registered experts. UGOS asks before each write; I tell you the count first. Files are copied, never moved. A run budget caps model calls. No face recognition. All 33 actions: references/capability-map.md.')

# Q8 as status lines: (status, text)
A8 = [
 ("done", "Implemented:", "SKILL.md v2.2.2, twelve references. Checker: 0 errors, 0 warnings. Scorer: 114/114 checks pass; all 11 flawed fixtures caught."),
 ("not", "Not yet implemented:", "replacement-cost lookup, mailbox import; no NAS run yet."),
 ("pending", "Pending NAS validation:", "OCR, photo place data, Room Recall vision, album updates, approval counts, snapshot export."),
]

# Q9 as three tests: (name, text)
A9 = [
 ("Core 1, inventory:", "proof found for 10 of 12 items (83%), one receipt only by text; 30 fingerprints."),
 ("Core 2, burglary:", "7 files, all unchanged; 12 save prompts announced first; letter \u00a36,458.99."),
 ("Edge, Room Recall:", "4 photos checked; unlisted soundbar and stand mixer found; none added unticked."),
]

A10 = ('Needs clear, indexed photos. Unphotographed items can\u2019t be found; emailed receipts must be saved first. If the NAS is stolen or burnt, only an off-site copy survives.')

def answer_texts():
    """Plain-text version of each of the ten answers (used for counting and answers-v2.txt)."""
    a4 = " ".join(f"{s}: {t}" for s, t in A4)
    a6 = " ".join(" | ".join(r) for r in [A6_HEAD] + A6)
    a8 = " ".join(l + " " + t for _, l, t in A8)
    a9 = " ".join(f"{n} {t}" for n, t in A9)
    return [A1, A2, A3, a4, A5, a6, A7, a8, a9, A10]

def figure_texts():
    """Page-1 text outside the ten answers (reported separately, not part of the answer count)."""
    return {
        "Header subtitle": PROMISE,
        "Story cards": STORY_LABEL + " " + " ".join(" ".join(c) for c in CARDS),
        "Trust ribbon": " ".join(RIBBON),
    }

ENTRANT = "Olly McBride (individual entrant, United Kingdom)."
LICENCES = ("The Skill package contains only original Markdown (SKILL.md and references/), with no third-party code, libraries or content. "
            "It was checked with the official UGOS Skill Creation Tool (uliya-skill-kit, capability catalog 2.0.0) under UGREEN\u2019s Skill Developer Package terms. "
            "Outside the package, used only for this PDF and the mock-up images: ReportLab (BSD licence, reportlab.com); Pillow (HPND licence, python-pillow.org); DejaVu fonts (DejaVu Fonts licence, dejavu-fonts.github.io).")
DATAFLOWS = ("The Skill itself calls no outside service. It delegates to the NAS\u2019s registered experts. Vision, document and writing steps run on whichever model the NAS assistant is set to use: "
             "with the on-device model nothing leaves the NAS; if the user has chosen a cloud model, the images and documents sent to it go to that provider. All test data is synthetic.")
AI_DISCLOSURE = ("I used Hark, an AI assistant that routes to several large language models, under my direction: to research the rules and capability catalog, "
                 "for drafting and review assistance on SKILL.md, the references and this proposal, to run simulated judge and user reviews, "
                 "to write the synthetic test generator and scorer, to generate the synthetic test photos, and to write the Pillow script that draws the illustrative mock-ups. "
                 "I reviewed and approved every submitted file. No AI output contains real personal data.")
DECLARATION = ("I confirm this Skill and its core workflow were newly developed during the Hackathon Period, and I agree to the Official Rules.")
SIGNED = "Signed: Olly McBride \u00b7 Date: 5 November 2026"
