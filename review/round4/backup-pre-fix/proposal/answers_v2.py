# Proposal v2 content, updated for Skill v2.1.0 (4 November 2026). Single source for the PDF, answers-v2.txt and word counts.
# Every figure comes from repo/round2/synthetic-library/headline-numbers.json or score-results.txt.

TITLE = "Home Inventory Claim Pack"
PROMISE = "Prove what you owned, what it cost and that it was still at home, from your own photos."
META = "UGREEN Hackathon 2026 on AI NAS \u00b7 Round 1 proposal \u00b7 Track: Automate Your Workflow \u00b7 Skill: home-inventory-claim-pack v2.1.0 \u00b7 4 November 2026"

TILE_LABEL = "Synthetic data"
TILES = [
    ("\u00a34,598", "over the single-item limit, not specified"),
    ("11 of 12", "months the red bike was seen at home"),
    ("+2 items", "Room Recall found you never listed"),
    ("7 of 7", "files unchanged since the inventory"),
]

# Figure 1 text (counted)
FIG = {
    "src_t": "On your NAS",
    "src_b": ["photos, receipts,", "policy, cameras"],
    "inv_t": "Inventory mode",
    "inv_b": "match, seen at home, limits",
    "chk1": "You check",
    "out1_t": "Home Inventory",
    "out1_b": "+ proof baseline",
    "down": "after a loss",
    "inc_t": "Incident mode",
    "inc_b": "Room Recall, re-verify",
    "chk2": "You approve",
    "out2_t": "Claim Pack",
    "out2_b": "letter, E01\u2026 evidence index",
}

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

A3 = ('Inventory mode matches valuables in photos to receipts or statement lines, keeps ownership and value proof apart, quotes policy limits and fingerprints every proof file. Incident mode re-checks those fingerprints and builds a theft or damage pack.')

# Q4 as an exchange: (speaker, text)
A4 = [
 ("You", "Make a list of my valuables for insurance."),
 ("Skill", "You could prove \u00a312,584.92 for 10 of 12 items. Laptop and camera: over your \u00a31,500 limit, not specified."),
 ("You", "We were burgled last night: laptop, wristwatch, console."),
 ("Skill", "18:00 to 08:00? Slim pack: 7 files, 12 approvals, all unchanged since inventory. \u00a36,458.99."),
]

A5 = ('Proof it was still at home, not just bought: each item gets a 12-month strip of at-home photos (positions never saved). After a fire, Room Recall spots unlisted items in a year of everyday room photos; only ticked items are added. UK single-item and valuables limits are checked before a loss and at each renewal (Renewal Watch). Inventory apps need typing; chat AIs can\u2019t see your files.')

# Q6 as a table, grouped by expert agent so each CLI is attributed correctly: (agent and CLI, steps, actions)
A6_HEAD = ("Agent (CLI)", "Steps", "Actions")
A6 = [
 ("photo-agent (ug-photo)", "1\u20132b find, at\u00a0home; 3\u00a0receipts; 8\u00a0albums; 10b\u00a0Room Recall", "search-classify, search-picture, search-screen, meta, vision-vlm, vision-ocr, create-album, create-album-condition"),
 ("document-agent (ug-document)", "4\u20135b value, policy, renewal; 14\u00a0letter", "extract, qa, reconcile, writing"),
 ("file-agent (ug-filesystem, ug-filemgr)", "7, 11\u00a0baseline; 8\u00a0tag; 15\u00a0copies", "sha256sum, tag-add-file, mkdir, cpmv"),
 ("knowledge-agent (ug-knowledge)", "8, 15 save", "save-text"),
 ("security-monitor-agent (ug-surveillance)", "12a cameras", "cameras, event-timeline, event-evidence"),
]

A7 = ('Pure-orchestration SKILL.md (Uliya standard) delegating to five registered experts with real values from the previous step. Each write announces its approval count; files are copied, never moved. A run budget caps model calls. No face recognition.')

# Q8 as status lines: (status, text)
A8 = [
 ("done", "Implemented:", "SKILL.md v2.1.0, twelve references. Checker: 0 errors, 0 warnings. 33 catalog actions verified. Scorer: perfect fixtures pass all 112 checks; all 11 flawed fixtures caught."),
 ("not", "Not yet implemented:", "no NAS run yet. Out of scope: replacement-cost lookup, mailbox import."),
 ("pending", "Pending NAS validation:", "OCR, photo place data, Room Recall vision, smart-album updates, approval counts, snapshot export."),
]

# Q9 as three tests: (name, text)
A9 = [
 ("Core 1, inventory:", "\u226510/12 items; \u22658/10 receipts, one only by text; Proof Score 83%; 30 fingerprints."),
 ("Core 2, burglary:", "7 files, 12 approvals announced; all unchanged since inventory; letter \u00a36,458.99."),
 ("Edge, Room Recall:", "unlisted soundbar and stand mixer found in 4 photos; none added before a tick."),
]

A10 = ('Depends on photo quality and indexing. Unphotographed items can\u2019t be found; emailed receipts must be saved first. Purchase prices only. If the NAS itself is stolen or burnt, only your off-site copy survives.')

def answer_texts():
    """Plain-text version of each of the ten answers (used for counting and answers-v2.txt)."""
    a4 = " ".join(f"{s}: {t}" for s, t in A4)
    a6 = " ".join(" | ".join(r) for r in [A6_HEAD] + A6)
    a8 = " ".join(l + " " + t for _, l, t in A8)
    a9 = " ".join(f"{n} {t}" for n, t in A9)
    return [A1, A2, A3, a4, A5, a6, A7, a8, a9, A10]

def figure_texts():
    fig = []
    for k, v in FIG.items():
        fig += v if isinstance(v, list) else [v]
    return {
        "Header promise line": PROMISE,
        "At-a-glance tiles": TILE_LABEL + " " + " ".join(a + " " + b for a, b in TILES),
        "Figure 1 (flow diagram)": " ".join(fig) + "",
    }

ENTRANT = "Olly McBride (individual entrant, United Kingdom)."
LICENCES = ("The Skill package contains only original Markdown (SKILL.md and references/), with no third-party code, libraries or content. "
            "It was checked with the official UGOS Skill Creation Tool (uliya-skill-kit, capability catalog 2.0.0) under UGREEN\u2019s Skill Developer Package terms. "
            "Outside the package, used only for this PDF and the mock-up images: ReportLab (BSD licence, reportlab.com); Pillow (HPND licence, python-pillow.org); DejaVu fonts (DejaVu Fonts licence, dejavu-fonts.github.io).")
DATAFLOWS = ("The Skill contacts no outside service and uploads nothing. It delegates to the NAS\u2019s registered experts. Vision, document and writing steps run on whichever model the NAS assistant is set to use: "
             "with the on-device model nothing leaves the NAS; if the user has chosen a cloud model, the images and documents sent to it go to that provider. All test data is synthetic.")
AI_DISCLOSURE = ("I used Hark, an AI assistant that routes to several large language models, under my direction: to research the rules and capability catalog, "
                 "for drafting and review assistance on SKILL.md, the references and this proposal, to run simulated judge and user reviews, "
                 "to write the synthetic test generator and scorer, to generate the synthetic test photos, and to write the Pillow script that draws the illustrative mock-ups. "
                 "I reviewed and approved every submitted file. No AI output contains real personal data.")
DECLARATION = ("I confirm this Skill and its core workflow were newly developed during the Hackathon Period, and I agree to the Official Rules.")
SIGNED = "Signed: Olly McBride \u00b7 Date: 4 November 2026"
