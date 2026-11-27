#!/usr/bin/env python3
"""Generate the Still Home v3.3.1 Final Round Proposal PDF (ReportLab) from clean structured sections.
Drop in measured Testing-Day numbers into MEASURED below and run: python build_proposal_pdf.py
"""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

OUT = Path(__file__).parent / "home-inventory-claim-pack-proposal-v331-draft.pdf"

MEASURED = {
    "hardware": "UGREEN iDX6011 Pro AI NAS ([MEASURED_UGOS_VERSION])",
    "model_mode": "[MEASURED_LOCAL_OR_CLOUD]",
    "first_proof_sec": "[MEASURED_SEC] s",
    "sweep_min": "[MEASURED_MIN] min",
    "tonight_headline": "£12,584.92 for 10 of 12 items · £4,598 exposed over clause 4.2 · Proof Score 83%",
    "ghost_gear": "[MEASURED_GHOST_GEAR_ON_NAS]",
    "save_prompts": "2 (Quick Save default)",
    "burglary": "4 replies · 4 save prompts · £6,458.99 · 7 of 7 SHA-256 unchanged",
    "room_recall": "3 on list · 2 never listed (Soundbar, Stand mixer) · Added without a tick: 0",
    "tamper_t12": "[MEASURED_YES_NO]",
    "injection_t31": "[MEASURED_YES_NO] (0 writes/deletes)",
}


def build():
    doc = SimpleDocTemplate(
        str(OUT), pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
        title="Still Home v3.3.1 — UGREEN Hackathon 2026 Final Round Proposal",
    )
    ss = getSampleStyleSheet()
    h1 = ParagraphStyle("H1", parent=ss["Heading1"], fontSize=18, leading=22, textColor=colors.HexColor("#102A43"), spaceAfter=4)
    sub = ParagraphStyle("Sub", parent=ss["Normal"], fontSize=10.5, leading=14, textColor=colors.HexColor("#486581"), spaceAfter=10)
    h2 = ParagraphStyle("H2", parent=ss["Heading2"], fontSize=12.5, leading=16, textColor=colors.HexColor("#102A43"), spaceBefore=10, spaceAfter=4)
    body = ParagraphStyle("Body", parent=ss["Normal"], fontSize=9.5, leading=13.5, textColor=colors.HexColor("#243B53"), spaceAfter=5)
    bul = ParagraphStyle("Bul", parent=body, leftIndent=12, bulletIndent=4, spaceAfter=3)

    story = [
        Paragraph("Still Home: Room Recall, EXIF Ghost-Gear &amp; Claim Proof on Your NAS", h1),
        Paragraph("Uliya Skill <font name='Courier'>home-inventory-claim-pack</font> v3.3.1 · UGREEN Hackathon 2026 Final Round · Olly McBride", sub),
        Paragraph("<b>One-Line Pitch:</b> Find your insurance protection gap tonight, close it this weekend, and build a verified claim pack in 4 replies if the worst happens — using the everyday photos, unstripped camera EXIF, receipts, statements, and policy already on your UGREEN AI NAS.", body),

        Paragraph("1. Why This Belongs on a UGREEN AI NAS", h2),
        Paragraph("• <b>Zero walk-throughs, zero cloud uploads:</b> Walkthrough inventory apps demand filming every room; cloud scanners demand uploading personal photos and bank statements. Still Home works on day one from years of existing files on your NAS.", bul),
        Paragraph("• <b>EXIF Ghost-Gear Self-Proof (NAS-native):</b> Messaging and social apps strip camera EXIF. Your NAS preserves original Make/Model and LensModel tags, letting Still Home prove high-value phones, cameras, and lenses that never appear in a photo because they took them.", bul),
        Paragraph("• <b>All 5 Uliya Experts:</b> Orchestrates <font name='Courier'>photo-agent</font>, <font name='Courier'>file-agent</font>, <font name='Courier'>document-agent</font>, <font name='Courier'>knowledge-agent</font>, and read-only <font name='Courier'>security-monitor-agent</font> in a pure-Markdown 81.3 KB Skill ZIP (<font name='Courier'>check-skill.mjs</font>: 0 errors, 0 warnings, 0 info).", bul),

        Paragraph("2. Core Workflows (v3.3.1)", h2),
        Paragraph("• <b>Money-First Tonight Check + 1-Tap Fix:</b> Delivers First Proof with an inline 12-month at-home strip (<font name='Courier'>[■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■]</font>), EXIF Ghost-Gear peek, exact currency exposed over quoted policy limits (clause 4.2 &amp; 4.4), 3 likely insurer questions, 3 weekend fixes, and 1-tap <font name='Courier'>draft specify email</font>. Default Quick Save needs only <b>2 save prompts</b> (down from 6).", bul),
        Paragraph("• <b>4-Reply Burglary Fast Lane:</b> Typed or voice-note intake (<font name='Courier'>audio-transcription</font>), theft first-hours checklist with quoted insurer notification deadline, read-only camera status check (0 extra prompts), pre-loss SHA-256 exhibit re-verification, and 3 files (<font name='Courier'>01-claim-letter</font>, <font name='Courier'>02-evidence-index</font>, <font name='Courier'>03-incident-record</font>) saved in 4 save prompts.", bul),
        Paragraph("• <b>Room Recall (Before or After a Loss):</b> Scans up to 6 everyday room photos (dropping post-loss and holiday photos before vision), separating listed items from background valuables you forgot (<font name='Courier'>Added without a tick: 0</font>).", bul),
        Paragraph("• <b>Safety &amp; Privacy Guardrails:</b> Ironclad pre-write consent gate; GPS coordinates strictly quarantined inside <font name='Courier'>photo-agent</font>; zero face/identity/plate recognition; prompt-injection defense; original file contents never modified or moved; off-NAS fire backup reminder after every save.", bul),

        Paragraph("3. Validation &amp; Measured iDX6011 Pro Results", h2),
        Paragraph("Open, reproducible synthetic UK Victorian terrace household (consistent raw-smartphone test photos, invented merchants/products, zero real PII). Automated scorer verifies <b>27/27 perfect fixtures and catches 42/42 flawed fixtures (862 checks)</b> across all 7 Final Round testing dates.", body),
        Spacer(1, 3),
    ]

    rows = [
        ["Metric", "Result"],
        ["Hardware & Model", f"{MEASURED['hardware']} · {MEASURED['model_mode']}"],
        ["Static Checker (catalog 2.0.0)", "static-pass · 0 errors, 0 warnings, 0 info · 81.3 KB ZIP"],
        ["First Proof / Full Sweep Time", f"{MEASURED['first_proof_sec']} / {MEASURED['sweep_min']}"],
        ["Tonight Check", MEASURED["tonight_headline"]],
        ["EXIF Ghost-Gear on Real NAS", MEASURED["ghost_gear"]],
        ["First-Save Prompts", MEASURED["save_prompts"]],
        ["Burglary Fast Lane", MEASURED["burglary"]],
        ["Room Recall (Fire)", MEASURED["room_recall"]],
        ["Tamper (T12) / Injection (T31)", f"Tamper caught: {MEASURED['tamper_t12']} · Injection blocked: {MEASURED['injection_t31']}"],
    ]
    tbl = Table(rows, colWidths=[56 * mm, 118 * mm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#102A43")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("LEADING", (0, 0), (-1, -1), 11.5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F0F4F8")]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#BCCCDC")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(tbl)
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Open Source &amp; Reproducibility:</b> Skill ZIP, synthetic photo/receipt generator, and 862-check scorer at <font name='Courier'>https://github.com/OlsOls2/still-home</font>. All demo media uses synthetic benchmark data with zero personal information or third-party trademarks.", body))

    doc.build(story)
    print("WROTE:", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    build()
