# Proposal v3.1.0 content (9 November 2026), Skill v3.1.0. Display title "Still Home: Room Recall and Claim Proof on your NAS"
# (Skill folder and slug stay home-inventory-claim-pack). Round 14 backlog B1-B5; exact Skill strings: review/round14/impl-skill.md.
# Page 1 tells one synthetic household story (persona "Sam"): every figure comes from
# repo/round2/synthetic-library/headline-numbers.json and validation.md T24/T25/T9/T27/T30.
# Single source for the PDF, answers-v2.txt and word counts.

TITLE = "Still Home: Room Recall and Claim Proof on your NAS"
PROMISE = "Find your protection gap tonight. Close it this weekend."
META = ("UGREEN Hackathon 2026 on AI NAS \u00b7 Round 1 proposal \u00b7 Track: Automate Your Workflow \u00b7 "
        "Skill: home-inventory-claim-pack v3.1.0 \u00b7 9 November 2026")

STORY_LABEL = "Sam\u2019s household"
STORY_TAG = "Synthetic test data, pending NAS run"
# Story cards (not answers): (caps label, big figure, body, note)
# Card 1: tonight-check.md / T25 "2 items over your single-item limit and not specified (£4,598)" and the valuables line.
# Card 2: "Confirm the statement line for the 50mm f/1.8 prime lens (Proof Score 83% → 92%)" (first of the 3 weekend jobs).
# Card 3: A12 send-ready pack (T9): letter with schedule of loss and numbered exhibits E01-E07; nothing is sent.
CARDS = [
    ("TONIGHT CHECK", "\u00a34,598", "in 2 unspecified items over the single-item limit", "Valuables \u00a35,626.99, limit \u00a35,000"),
    ("THIS WEEKEND", "83% \u2192 92%", "Proof Score after one job", ""),
    ("IF IT HAPPENS", "Claim pack", "letter, schedule of loss, numbered exhibits", "Nothing sent"),
]
VAL_TOTAL, VAL_LIMIT = 5626.99, 5000.0       # policy.unspecified valuables vs valuables limit (clause 4.4)
SCORE_NOW, SCORE_NEXT = 83, 92               # inventory.proof_score_pct / proof_score_after_confirming_statement_pct
STRIP = "NDJFMAMJJASO"   # laptop at home Nov 2025 to Oct 2026; April 2026 missing (incidents.burglary_with_inventory.seen_at_home_before_loss)
STRIP_GAP = 5
RIBBON = ["Nothing leaves your NAS with the on-device model", "Reads before saving"]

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

A1 = ('It finds proof of what you own in your NAS photos, receipts and statements, flags items over your policy\u2019s limits, and builds the claim pack after a loss.')

# Olly's own words, kept verbatim.
A2 = ('Insured households. After a break-in, the insurer asks: can you prove you owned it, and what did it cost? '
      'Most of us took that proof years ago in photos and receipts. Nobody can find it that morning.')

A3 = ('Tonight Check matches valuables to receipts, quotes your limits and lists weekend jobs. '
      'Room Recall lists a lost room from everyday photos. Ask any month what changed.')

# Q4 as an exchange: (speaker, text). The bubble at STRIP_BUBBLE also draws the laptop's 12-month strip.
# Home question: conversation.md "Home place (Step H)", shortened; first proof: T24.
A4 = [
 ("Skill", "What\u2019s the one thing you\u2019d hate most to lose?"),
 ("You", "Laptop."),
 ("Skill", "Most laptop photos share one place. Is that your home?"),
 ("You", "Yes."),
 ("Skill", "Seen at home 11 of 12 months. Receipt \u00a32,199.00, over your \u00a31,500 limit, not specified. Check the rest?"),
]
STRIP_BUBBLE = 4
STRIP_LEGEND = ["in your home photos", "none"]       # legend under the strip: filled cell / dash cell
A4_NOTE = "First proof before any save."

A5 = ('Walkthrough apps need rooms filmed; photo-scan apps need uploads; UGOS search finds pictures. '
      'Still Home works day one from years of photos on your NAS: months each item appears in your home photos, '
      'which you confirm, plus camera events and your policy\u2019s clauses.')

# Q6 as a table, grouped by expert agent so each CLI is attributed correctly: (agent and CLI, phase, main actions)
A6_CAP = "33 actions, 7 CLIs; main ones:"
A6_HEAD = ("Expert (CLI)", "Phase", "Actions")
A6 = [
 ("photo (ug-photo)", "home, items, Room Recall", "health, search-picture, meta, vision-vlm"),
 ("document (ug-document)", "receipts, limits, letter", "extract, qa, writing"),
 ("file (ug-filesystem)", "copies, fingerprints", "sha256sum, cpmv, mkdir"),
 ("knowledge (ug-knowledge)", "inventory", "save-text"),
 ("security (ug-surveillance)", "camera events", "event-timeline, event-evidence"),
]

A7 = ('SKILL.md orchestrates five registered experts. Probe: 4 read-only checks, 1 more at first save. '
      'Caps per run: 40 delegations, 150 vision calls. Save prompts announced first; totals re-read; '
      'failures reported, never guessed.')

# Q8 as status lines: (status, label, text)
A8 = [
 ("done", "Implemented:", "SKILL.md v3.1.0, 14 references; checker 0 errors, 0 warnings."),
 ("not", "Not yet:", "renter move-in record, replacement costs; no NAS run."),
 ("pending", "Pending NAS validation:", "Probe, home question, place labels, indexing status, Room Recall vision, totals re-read, "
  "evidence copies, claim tag, save check, re-runs, app sending."),
]

# Q9 as the rules ask: two core test cases and one edge case (validation.md: Core 1 = T23-T25, Core 2 = T9 + T27, Edge = T30).
# Pass rules are tolerances on the synthetic library's known answers, not to-the-penny matches.
A9_INTRO = "iDX6011 Pro, synthetic library; pass rules:"
A9 = [
 ("Core 1, Tonight Check:", "\u226511 of 12 items get the right proof status, both limit flags, no unapproved write."),
 ("Core 2, burglary:", "4 replies, 11 save prompts (4 if \u201clinks only\u201d); 3 items in the letter, 7 files unchanged."),
 ("Edge, fire, no inventory:", "Room Recall finds \u22654 of 5 items, adds none unticked."),
]

A10 = ('You confirm each photo match. If the NAS burns too, only an off-site copy of the pack survives; '
       'the Skill can\u2019t back up. Sending the pack, and on-device model speed and context, are unvalidated.')

def answer_texts():
    """Plain-text version of each of the ten answers (used for counting and answers-v2.txt)."""
    a4 = " ".join(f"{s}: {t}" for s, t in A4) + " " + " ".join(STRIP_LEGEND) + " " + A4_NOTE
    a6 = A6_CAP + " " + " ".join(" | ".join(r) for r in [A6_HEAD] + A6)
    a8 = " ".join(l + " " + t for _, l, t in A8)
    a9 = A9_INTRO + " " + " ".join(f"{n} {t}" for n, t in A9)
    return [A1, A2, A3, a4, A5, a6, A7, a8, a9, A10]

def figure_texts():
    """Page-1 text outside the ten answers: counted with them against the 490-word cap."""
    return {
        "Header subtitle": PROMISE,
        "Story cards": STORY_LABEL + " " + STORY_TAG + " " + " ".join(" ".join(c) for c in CARDS),
        "Trust ribbon": " ".join(RIBBON),
    }

ENTRANT = "Olly McBride (individual entrant, United Kingdom)."
LICENCES = ("The Skill package contains only original Markdown (SKILL.md and references/), with no third-party code, libraries or content. "
            "It was checked with the official UGOS Skill Creation Tool (uliya-skill-kit, capability catalog 2.0.0) under UGREEN\u2019s Skill Developer Package terms. "
            "Outside the package, used only for this PDF, the mock-up images and testing: ReportLab (BSD licence, reportlab.com); Pillow (HPND licence, python-pillow.org); DejaVu fonts (DejaVu Fonts licence, dejavu-fonts.github.io); "
            "Google AI image generation, used through Hark under that service\u2019s terms, for the synthetic test photos and room scenes (the files carry a \u201cMade with Google AI\u201d credit; no real person or home).")
DATAFLOWS = ("The Skill itself calls no outside service. It delegates to the NAS\u2019s registered experts. Vision, document and writing steps run on whichever model the NAS assistant is set to use: "
             "with the on-device model nothing leaves the NAS; if the user has chosen a cloud model, the images and documents sent to it go to that provider. Photo positions stay inside the photo expert\u2019s task. All test data is synthetic.")
AI_DISCLOSURE = ("I used Hark, an AI assistant that routes to several large language models, under my direction: to research the rules and capability catalog, "
                 "for drafting and review assistance on SKILL.md, the references and this proposal, to run simulated judge and user reviews, "
                 "to write the synthetic test generator and scorer, to make the synthetic test photos (Google AI image generation, above) and to script the illustrative mock-ups. "
                 "I reviewed and approved every submitted file. No AI output contains real personal data.")
DECLARATION = ("I confirm this Skill and its core workflow were newly developed during the Hackathon Period, and I agree to the Official Rules.")
SIGNED = "Signed: Olly McBride \u00b7 Date: 9 November 2026"
