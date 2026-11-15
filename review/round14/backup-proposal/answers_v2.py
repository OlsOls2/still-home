# Proposal v3.0.0 content (7 November 2026), Skill v3.0.0. Display title "Still Home: Room Recall and Claim Proof on your NAS"
# (Skill folder and slug stay home-inventory-claim-pack). Binding spec: review/round12/spec-v3.md.
# Page 1 tells one synthetic household story (persona "Sam"): every figure comes from
# repo/round2/synthetic-library/headline-numbers.json. Single source for the PDF, answers-v2.txt and word counts.

TITLE = "Still Home: Room Recall and Claim Proof on your NAS"
PROMISE = "If your home burned tonight, what could you prove?"
META = ("UGREEN Hackathon 2026 on AI NAS \u00b7 Round 1 proposal \u00b7 Track: Automate Your Workflow \u00b7 "
        "Skill: home-inventory-claim-pack v3.0.0 (shown as \u201cStill Home\u201d) \u00b7 7 November 2026")

STORY_LABEL = "Sam\u2019s synthetic household"
# Story cards (not answers): (caps label, big figure, body, note)
CARDS = [
    ("TONIGHT CHECK", "\u00a312,584.92", "provable \u00b7 10 of 12 items", "Proof Score 83%"),
    ("ROOM RECALL", "2 items", "never listed, found in photos", "Soundbar \u00b7 Stand mixer"),
    ("CLAIM PACK", "4 replies", "+ 4 save prompts, burglary", "Letter \u00a36,458.99"),
]
ITEMS_PROVED, ITEMS_TOTAL = 10, 12          # inventory.receipt_matched / items_found
STRIP = "NDJFMAMJJASO"   # laptop at home Nov 2025 to Oct 2026; April 2026 missing (incidents.burglary_with_inventory.seen_at_home_before_loss)
STRIP_GAP = 5
RIBBON = ["Reads before saving", "Originals never moved", "Quotes, never advises"]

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

A1 = ('A Tonight Check shows what your NAS photos and receipts could prove; after a fire, Room Recall lists '
      'each room; then it builds the claim pack. Owners and renters, UK and US.')

# Olly's own words, kept verbatim.
A2 = ('Insured households. After a break-in, the insurer asks: can you prove you owned it, and what did it cost? '
      'Most of us took that proof years ago in photos and receipts. Nobody can find it that morning.')

A3 = ('Tonight Check matches valuables to receipts, checks limits and scores your proof, '
      'with three weekend jobs. Room Recall lists a lost room from everyday photos. The claim pack re-checks the proof. '
      'Monthly checks report changes.')

# Q4 as an exchange: (speaker, text). The bubble at STRIP_BUBBLE also draws the laptop's 12-month strip.
A4 = [
 ("Skill", "What\u2019s the one thing you\u2019d hate most to lose?"),
 ("You", "Laptop."),
 ("Skill", "Seen at home 11 of 12 months. Receipt \u00a32,199.00, over your \u00a31,500 limit, not specified. Check the rest?"),
 ("You", "Yes."),
 ("Skill", "Tonight you could prove \u00a312,584.92 for 10 of 12 items. Proof Score 83%."),
]
STRIP_BUBBLE = 2
A4_NOTE = "First proof before any save."

A5 = 'Inventory apps need typing, and chat AIs can’t see your files. Still Home reads the photos you already took, finds things you never listed, and shows each item at home month by month.'

# Q6 as a table, grouped by expert agent so each CLI is attributed correctly: (agent and CLI, phase, main actions)
A6_CAP = "33 actions across 7 CLIs; main ones shown."
A6_HEAD = ("Expert (CLI)", "Phase", "Actions")
A6 = [
 ("photo (ug-photo)", "Probe, items, Room Recall", "search-picture, search-classify, meta, vision-vlm"),
 ("document (ug-document)", "receipts, limits, letter", "extract, qa, reconcile, writing"),
 ("file (ug-filesystem, file-workflow)", "fingerprints", "get-user-dir, sha256sum, mkdir"),
 ("knowledge (ug-knowledge)", "inventory", "save-text"),
 ("security (ug-surveillance)", "camera events", "event-timeline, event-evidence"),
]

A7 = ('SKILL.md orchestrates five registered experts. '
      'Probe: 5 checks on first run, reads only, picks fallbacks per NAS. '
      'Save prompts are counted first; originals never move; failures are reported, never guessed. '
      'Uses the NAS assistant\u2019s selected model; a local model keeps photos on the NAS.')

# Q8 as status lines: (status, label, text)
A8 = [
 ("done", "Implemented:", "SKILL.md v3.0.0, references; checker 0 errors, 0 warnings."),
 ("not", "Not yet implemented:", "renter move-in record, replacement-cost lookup; no NAS run yet."),
 ("pending", "Pending NAS validation:", "Probe, Room Recall vision, first-proof timing, save-prompt counts."),
]

# Q9 as the rules ask: two core test cases and one edge case (validation.md: Core 1 = T23-T25, Core 2 = T9 + T27, Edge = T30)
A9_INTRO = "iDX6011 Pro: two core tests, one edge case; pass if these match."
A9 = [
 ("Core 1, Tonight Check:", "laptop proof, no writes; \u00a312,584.92, 10 of 12, Proof Score 83%."),
 ("Core 2, burglary fast lane:", "4 replies + 4 save prompts (5 if the letter draft asks); letter \u00a36,458.99; 7 files unchanged."),
 ("Edge, fire with no inventory:", "Room Recall from everyday photos: 5 items seen, 1 unsure; none added unticked."),
]

A10 = ('Needs clear, indexed photos. A laptop photo may not be this laptop; you confirm each match. '
       'A fingerprint (SHA-256) shows a file unchanged since the inventory date, not proof alone; keep an off-NAS copy.')

def answer_texts():
    """Plain-text version of each of the ten answers (used for counting and answers-v2.txt)."""
    a4 = " ".join(f"{s}: {t}" for s, t in A4) + " " + A4_NOTE
    a6 = A6_CAP + " " + " ".join(" | ".join(r) for r in [A6_HEAD] + A6)
    a8 = " ".join(l + " " + t for _, l, t in A8)
    a9 = A9_INTRO + " " + " ".join(f"{n} {t}" for n, t in A9)
    return [A1, A2, A3, a4, A5, a6, A7, a8, a9, A10]

def figure_texts():
    """Page-1 text outside the ten answers: counted with them against the 490-word cap."""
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
SIGNED = "Signed: Olly McBride \u00b7 Date: 7 November 2026"
