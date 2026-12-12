#!/usr/bin/env python3
"""Generate Still Home v3.6.1 Final Round Proposal PDF (A4 Swiss Hardware Manual via Headless Chrome)."""
from pathlib import Path
from design_system import HERE, font_face_css, TOKENS_CSS, photo_uri, render_month_strip, render_html_to_pdf

OUT = HERE / "home-inventory-claim-pack-proposal-v361.pdf"

LIVE = '<span class="led led-ok-day" style="margin-right:5px"></span><b style="color:#1D6F42">LIVE</b> '

MEASURED = {
    "hardware": "UGREEN iDX6011 Pro AI NAS (UGOS Pro 1.21.1.0016)",
    "model_mode": "Qwen 3.5 35B · 100% On-Device Local (3.5 GB Photos AI)",
    "live_timings": LIVE + "2m 35s 3-expert Burglary check · 1m 55s 2-photo VLM Room Recall · ~50s PDF metadata",
    "experts_live": LIVE + "5 / 5 Uliya experts verified (photo, file, document, knowledge save-text, surveillance)",
    "tonight_headline": LIVE + "£2,199 laptop vs £1,500 limit (+£699 exposed) · Synthetic 12-item target: £12,584.92 (83%)",
    "ghost_gear": LIVE + "Aurelle Phone 15 Pro + Aurelle 24mm f/1.8 returned natively via ug-photo meta",
    "save_prompts": LIVE + "UGOS Pro 'Ask each time' [Decline / Allow once] + verified save-text (sourceUnchanged: true)",
    "burglary": LIVE + "Policy limits + £699 over-limit + SHA-256 4197824b... + ug-surveillance cameras (2m 35s)",
    "redteam": LIVE + "scan-dedupe (0 dupes) + mediainfo EXIF + Net Payout Waterfall (£2,199 -> £1,400 net, £799 gap)",
    "everyday": LIVE + "Pre-Trip Away-from-Home (+£199 over Clause 4.8) & Home-Office Business Trap (Clause 4.9)",
    "room_recall": LIVE + "On-device ug-photo vision-vlm spots watch/laptop/bike, filters clutter, 0 files written (1m 55s)",
    "security": LIVE + "stat+extract-text PDF hygiene + Ask-each-time write gate · Offline T12 tamper & T31 injection PASS",
}


def build_html() -> str:
    p_lr = photo_uri("scenes/rr0201.jpg")
    p_lap = photo_uri("item-laptop.jpg")
    p_cam = photo_uri("item-camera.jpg")
    p_wat = photo_uri("item-watch.jpg")
    lap_strip = render_month_strip([0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11], gap_index=5, dark=False, cell_w=13, cell_h=14, labels=False)
    ghost_strip = render_month_strip([0, 2, 3, 4, 6, 8, 9, 10, 11], dark=False, cell_w=13, cell_h=14, labels=False)

    return f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 8.2mm 11.5mm; }}
{font_face_css()}
{TOKENS_CSS}
body {{ background:#FFFFFF; color:#111214; font-size:8.3pt; line-height:1.33; }}
.page-break {{ page-break-before: always; }}
.hdr {{ border-top: 2px solid #111214; border-bottom: 1px solid #C9C6BD; padding: 6px 0 8px; display:flex; justify-content:space-between; align-items:flex-end; }}
.kpis {{ display:grid; grid-template-columns: repeat(4, 1fr); border:1px solid #111214; margin-top:8px; background:#F9F8F5; }}
.kpi {{ padding:7px 10px; border-right:1px solid #C9C6BD; }}
.kpi:last-child {{ border-right:none; }}
.kpi .v {{ font-size:14.5pt; font-weight:750; letter-spacing:-.03em; line-height:1.1; }}
.kpi .k {{ font-size:6.8pt; color:#6D7077; letter-spacing:.08em; text-transform:uppercase; margin-top:2px; }}
.sec {{ margin-top:10px; }}
.sh {{ font-size:7.6pt; font-weight:600; letter-spacing:.10em; text-transform:uppercase; border-bottom:1.5px solid #111214; padding-bottom:2.5px; margin-bottom:5px; display:flex; justify-content:space-between; }}
.two {{ display:grid; grid-template-columns: 1fr 1fr; gap:12px; }}
.box {{ background:#F9F8F5; border:1px solid #C9C6BD; padding:8px 10px; }}
.alert {{ background:#D9381E; color:#FFFFFF; padding:5px 9px; font-size:7.6pt; font-weight:600; letter-spacing:.04em; margin-top:7px; }}
.strip {{ background:#141517; padding:7px; display:grid; grid-template-columns: repeat(4, 1fr); gap:6px; margin-top:7px; }}
.sc img {{ width:100%; height:62px; object-fit:cover; display:block; border:1px solid #2F333B; }}
.sc .c {{ font-size:6.3pt; color:#E5942E; margin-top:3px; letter-spacing:.05em; }}
table {{ width:100%; border-collapse:collapse; font-size:7.6pt; line-height:1.32; }}
th {{ text-align:left; background:#111214; color:#F2F0EB; padding:4px 6px; font-family:'PlexMono',monospace; font-size:6.8pt; letter-spacing:.07em; text-transform:uppercase; }}
td {{ padding:3.6px 6px; border-bottom:1px solid #DDDAD2; vertical-align:top; }}
tr:nth-child(even) td {{ background:#F9F8F5; }}
.ul {{ padding-left:14px; }}
.ul li {{ margin-bottom:3.5px; }}
</style></head><body>

<div class="hdr">
  <div>
    <div class="mono" style="font-size:7.5pt;letter-spacing:.12em;color:#6D7077">UGREEN HACKATHON 2026 ON AI NAS · FINAL ROUND TECHNICAL BRIEF</div>
    <div style="font-size:21pt;font-weight:750;letter-spacing:-.035em;line-height:1.05;margin-top:3px">STILL HOME</div>
    <div style="font-size:8.7pt;color:#4A4C52;margin-top:2px">EXIF Ghost-Gear Proof, Room Recall &amp; 4-Reply Claim Packs on UGREEN AI NAS</div>
  </div>
  <div class="mono" style="text-align:right;font-size:7.3pt;color:#43454B;line-height:1.45;white-space:nowrap">
    <div><b>home-inventory-claim-pack</b> v3.6.1</div>
    <div>iDX6011 Pro · Qwen 3.5 35B Local · 5/5 Live</div>
    <div>Pure Markdown ZIP (100,521 B · 98.2 KiB) · 38 Actions · 0/0/0</div>
  </div>
</div>

<div class="kpis">
  <div class="kpi"><div class="v">£12,584.92</div><div class="k mono">Provable tonight · synthetic</div></div>
  <div class="kpi"><div class="v" style="color:#D9381E">£4,598</div><div class="k mono">Exposed clause 4.2 · synthetic</div></div>
  <div class="kpi"><div class="v">5 / 5</div><div class="k mono">Uliya experts orchestrated</div></div>
  <div class="kpi"><div class="v" style="color:#1D6F42">0 / 0 / 0</div><div class="k mono">Skill Kit v0.8.0 (Cat. 2.2.0)</div></div>
</div>

<div class="sec">
  <div class="sh mono"><span>01 // EXECUTIVE THESIS &amp; WHY ONLY A LOCAL AI NAS CAN DO THIS</span><span>ZERO WALK-THROUGHS · ZERO CLOUD</span></div>
  <p>Walk-through inventory apps fail because nobody films every drawer on a quiet Sunday; cloud scanners fail because people refuse to upload home interiors, bank statements, and policy schedules to third-party servers — and social/cloud photo backups strip original camera EXIF. <b>Still Home</b> works on day one from years of untouched files already on a UGREEN AI NAS: proving what you own, exposing silent policy shortfalls tonight, catching unphotographed devices via raw EXIF, and assembling a SHA-256 verified claim pack in 4 calm replies after burglary, fire, or flood.</p>
  <div class="strip">
    <div class="sc"><img src="{p_lr}"><div class="c mono">01A · ROOM RECALL (SOUNDBAR)</div></div>
    <div class="sc"><img src="{p_lap}"><div class="c mono">02A · SEEN AT HOME 11/12 MO</div></div>
    <div class="sc"><img src="{p_cam}"><div class="c mono">03A · GPS-LESS SESSION ANCHOR</div></div>
    <div class="sc"><img src="{p_wat}"><div class="c mono">04A · STALE PROOF ALERT (2023)</div></div>
  </div>
</div>

<div class="sec">
  <div class="sh mono"><span>02 // BREAKTHROUGH: NEGATIVE-SPACE FORENSIC PROOF GRAPH</span><span>NAS-NATIVE INNOVATION</span></div>
  <div class="two">
    <div class="box">
      <div class="mono" style="font-size:7.5pt;font-weight:600;color:#B82B14;margin-bottom:4px">A. EXIF GHOST-GEAR ("SHOT AT HOME" PROOF)</div>
      <p style="font-size:8.3pt">High-value smartphones, cameras, and prime lenses rarely appear <i>in</i> household photos because they <i>took</i> them. Because UGREEN NAS keeps raw unstripped EXIF (<span class="mono">Make/Model</span>, <span class="mono">LensModel</span>), Still Home surfaces unphotographed devices with their own 12-month <b>Shot-at-Home</b> strip and promotes confirmed items to first-class rows matched against policy limits.</p>
      <div style="margin-top:7px;display:flex;justify-content:space-between;align-items:center">
        <span class="mono" style="font-size:6.9pt;color:#43454B;white-space:nowrap">LAPTOP (11/12)</span>{lap_strip}
      </div>
      <div style="margin-top:5px;display:flex;justify-content:space-between;align-items:center">
        <span class="mono" style="font-size:6.9pt;color:#A85E08;white-space:nowrap">PHONE EXIF (9/12)</span>{ghost_strip}
      </div>
    </div>
    <div class="box">
      <div class="mono" style="font-size:7.5pt;font-weight:600;color:#111214;margin-bottom:4px">B. SESSION ANCHORING + FORENSIC STRESS-TEST</div>
      <ul class="ul" style="font-size:8.3pt">
        <li><b>Cross-Device ±15 Min Session Anchoring:</b> Proves GPS-less mirrorless cameras/indoor shots were <span class="mono">at home (session-anchored)</span> by matching EXIF timestamps to a GPS-tagged home photo within 15 min — while quarantining all raw coordinates inside <span class="mono">photo-agent</span>.</li>
        <li><b>Live-Adapted PDF Hygiene:</b> Uses <span class="mono">ug-document metadata</span> (<span class="mono">stat+extract-text</span>: <span class="mono">mtime</span>, <span class="mono">page_count</span>, <span class="mono">likely_scanned</span>, <span class="mono">ocr_needed</span>) + receipt/photo chronology checks — degrading cleanly when UGOS Pro omits PDF Info-dict keys rather than inventing forensic alerts.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec">
  <div class="sh mono"><span>03 // CORE WORKFLOWS &amp; SAFETY ARCHITECTURE</span><span>2–3 PROMPTS (INVENTORY) · 4 PROMPTS (CLAIM)</span></div>
  <div class="two">
    <div>
      <ul class="ul" style="font-size:8.4pt">
        <li><b>Adversarial Adjuster Simulator &amp; Fraud Shield (v3.6.1):</b> Runs native <span class="mono">ug-filemgr scan-dedupe</span> to block accidental duplicate-receipt inflation, computes a quote-only <b>True Net Payout Waterfall</b> (Gross → Caps → Excess → Net Tonight), and ranks fixes by £ recovered/min.</li>
        <li><b>365-Day Everyday Property OS (v3.6.1):</b> Extends beyond disaster day with <b>Pre-Trip Bag Cover Check</b> (Clause 4.8), <b>Home-Office Business Trap</b> (Clause 4.9), <b>Move-In/Move-Out Deposit Shield</b>, <b>Background Photobomb Witness</b>, <b>Anti-Lowball Spec-Lock</b> (<span class="mono">mediainfo</span>), <b>Warranty Radar</b>, and <b>Ready-to-Sell Provenance Cards</b>.</li>
      </ul>
    </div>
    <div>
      <ul class="ul" style="font-size:8.4pt">
        <li><b>4-Reply Burglary Fast Lane:</b> Typed or voice-note intake (<span class="mono">audio-transcription</span>), theft first-hours checklist with quoted notification date, read-only 5th-expert camera check, SHA-256 exhibit re-verification, and 3 files (<span class="mono">01-claim-letter</span>, <span class="mono">02-evidence-index</span>, <span class="mono">03-incident-record</span>) in <b>4 save prompts</b>.</li>
        <li><b>Ironclad Guardrails:</b> Zero writes without explicit <span class="mono">yes, save</span>; zero face/plate recognition; GPS quarantined inside <span class="mono">photo-agent</span>; prompt-injection defense; originals untouched; off-NAS backup reminder after every save.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec" style="margin-top:12px">
  <div style="background:#141517;color:#F2F0EB;padding:8px 12px;display:grid;grid-template-columns:1fr auto 1.18fr auto 1fr;align-items:center;gap:8px;border:1px solid #2A2D34" class="mono">
    <div><div style="font-size:6.4pt;color:#E5942E">01 · LOCAL ARCHIVE</div><div style="font-size:7.1pt;margin-top:1px;white-space:nowrap">Photos · Raw EXIF · PDFs · Policy</div></div>
    <div style="color:#E5942E">→</div>
    <div><div style="font-size:6.4pt;color:#E5942E">02 · 5 ULIYA EXPERTS (38 ACTIONS)</div><div style="font-size:7.1pt;margin-top:1px;white-space:nowrap">Photo · File · Doc · Knowledge · Cam</div></div>
    <div style="color:#E5942E">→</div>
    <div><div style="font-size:6.4pt;color:#34A867">03 · VERIFIED OUTPUTS</div><div style="font-size:7.1pt;margin-top:1px;white-space:nowrap">Markdown + 64-Hex SHA-256 Pack</div></div>
  </div>
  <div class="mono" style="display:flex;justify-content:space-between;font-size:7pt;color:#55585F;border-top:1px solid #C9C6BD;margin-top:10px;padding-top:5px">
    <span>STILL HOME v3.6.1 · PURE MARKDOWN ULIYA SKILL · ZERO CLOUD UPLOAD</span>
    <span>PAGE 01 / 02</span>
  </div>
</div>

<div class="page-break"></div>

<div class="hdr">
  <div>
    <div class="mono" style="font-size:7.5pt;letter-spacing:.12em;color:#6D7077">STILL HOME v3.6.1 // ARCHITECTURE, NAS FIT &amp; LIVE iDX6011 PRO VALIDATION</div>
    <div style="font-size:15pt;font-weight:700;letter-spacing:-.02em;margin-top:2px">5-Expert Orchestration &amp; Live iDX6011 Pro Hardware Validation</div>
  </div>
  <div class="mono" style="font-size:7.5pt;color:#6D7077">PAGE 02 / 02</div>
</div>

<div class="sec">
  <div class="sh mono"><span>04 // ALL 5 ULIYA EXPERTS ORCHESTRATED (PURE MARKDOWN · CATALOG 2.2.0)</span><span>0 SCRIPTS · 0 EXTERNAL APIS</span></div>
  <table>
    <thead><tr><th style="width:24%">Uliya Expert</th><th style="width:32%">Catalog 2.2.0 Actions Used</th><th>Role &amp; Privacy Boundary in Still Home</th></tr></thead>
    <tbody>
      <tr><td class="mono"><b>photo-agent</b></td><td class="mono">health, object-albums, search-picture, search-screen, meta, vision-vlm, vision-ocr</td><td>Finds items &amp; room scenes, extracts unstripped Make/Model/LensModel for EXIF Ghost-Gear, performs ±15 min session anchoring, and quarantines all GPS coordinates inside the sub-agent.</td></tr>
      <tr><td class="mono"><b>file-agent</b></td><td class="mono">get-user-dir, ls, find, cat, stat, sha256sum, scan-dedupe, mediainfo, mkdir, cpmv</td><td>Discovers receipts/policies, collapses duplicate receipts (<span class="mono">scan-dedupe</span>), reads EXIF/container telemetry (<span class="mono">mediainfo</span>), builds &amp; diffs SHA-256 integrity baselines (≤10 paths/batch). Originals untouched.</td></tr>
      <tr><td class="mono"><b>document-agent</b></td><td class="mono">extract, reconcile, qa, metadata</td><td>Extracts receipt prices/merchants/dates (1 PDF/delegation on local Qwen 3.5 35B), quotes policy clauses verbatim, checks <span class="mono">stat+extract-text</span> PDF hygiene (<span class="mono">mtime</span>, <span class="mono">likely_scanned</span>, <span class="mono">ocr_needed</span>), and re-reads saved totals.</td></tr>
      <tr><td class="mono"><b>knowledge-agent</b></td><td class="mono">save-text, collect-evidence, audio-transcription</td><td>Writes clean Markdown inventories and 3-file claim packs to File Manager (with explicit consent), provides voice-note incident intake, and offers read-only fallback discovery.</td></tr>
      <tr><td class="mono"><b>security-monitor-agent</b></td><td class="mono">cameras, event-timeline (post-pack opt-in)</td><td>Read-only burglary camera status check during save (0 extra prompts), plus optional post-pack burglary-window <span class="mono">04-camera-events</span> timeline with names/identities stripped.</td></tr>
    </tbody>
  </table>
</div>

<div class="sec">
  <div class="sh mono"><span>05 // WHY UGREEN AI NAS WINS OVER CLOUD APPS</span><span>LOCAL MOAT</span></div>
  <table>
    <thead><tr><th style="width:28%">Capability</th><th style="width:36%">Cloud Photo / Walkthrough Apps</th><th style="width:36%">Still Home on UGREEN AI NAS</th></tr></thead>
    <tbody>
      <tr><td><b>Day-1 Effort</b></td><td>Manual room-by-room filming &amp; data entry</td><td>Zero setup — reads existing NAS photo &amp; receipt archive</td></tr>
      <tr><td><b>Privacy of Interiors &amp; Bank PDFs</b></td><td>Uploaded to third-party cloud servers</td><td>Stays on your household NAS; GPS never leaves <span class="mono">photo-agent</span></td></tr>
      <tr><td><b>Unstripped Camera EXIF</b></td><td>Messaging &amp; social backups strip EXIF</td><td>Preserves raw Make/Model/LensModel → EXIF Ghost-Gear works</td></tr>
      <tr><td><b>Tamper-Evident Chain</b></td><td>Proprietary database locked to vendor</td><td>Open Markdown + standard SHA-256 baseline anyone can re-verify</td></tr>
    </tbody>
  </table>
</div>

<div class="sec">
  <div class="sh mono"><span>06 // LIVE iDX6011 PRO HARDWARE VALIDATION &amp; OPEN BENCHMARK</span><span>5 / 5 EXPERTS LIVE</span></div>
  <p style="margin-bottom:6px">Tested live on real <b>UGREEN iDX6011 Pro</b> hardware (<span class="mono">UGOS Pro 1.21.1.0016</span> · <span class="mono">Qwen 3.5 35B</span> 100% on-device + 3.5 GB Photos AI) using an open, reproducible synthetic UK household (31 photos in <span class="mono">Photos/Home/</span>, invented merchants/products, zero real PII), paired with our offline scripted harness and fixture scorer (<span class="mono">check-skill.mjs</span> 0/0/0).</p>
  <table>
    <thead><tr><th style="width:32%">Verification Metric</th><th>Measured Live on iDX6011 Pro &amp; Open Synthetic Benchmark</th></tr></thead>
    <tbody>
      <tr><td class="mono">Hardware &amp; Model Mode</td><td>{MEASURED['hardware']} · {MEASURED['model_mode']}</td></tr>
      <tr><td class="mono">Static Check &amp; Skill Hub</td><td><b>static-pass</b> (Kit v0.8.0 · 0/0/0, 19 pure-LF files, 38 actions) · Published &amp; <b>natively installed live in Uliya</b> (<span class="mono">10146894/home-inventory-claim-pack</span> v3.6.1 · 98.2 KiB)</td></tr>
      <tr><td class="mono">Uliya Experts Verified</td><td>{MEASURED['experts_live']}</td></tr>
      <tr><td class="mono">Measured On-Device Timings</td><td>{MEASURED['live_timings']}</td></tr>
      <tr><td class="mono">Adjuster Red-Team (v3.6.1)</td><td>{MEASURED['redteam']}</td></tr>
      <tr><td class="mono">365-Day Modes (v3.6.1)</td><td>{MEASURED['everyday']}</td></tr>
      <tr><td class="mono">EXIF Ghost-Gear Self-Proof</td><td>{MEASURED['ghost_gear']}</td></tr>
      <tr><td class="mono">Zero-Trust Write Gate</td><td>{MEASURED['save_prompts']}</td></tr>
      <tr><td class="mono">Burglary &amp; Room Recall</td><td>{MEASURED['burglary']} · {MEASURED['room_recall']}</td></tr>
      <tr><td class="mono">Hygiene &amp; Security</td><td>{MEASURED['security']}</td></tr>
    </tbody>
  </table>
  <div class="alert mono" style="font-size:7.1pt">OPEN SOURCE: github.com/OlsOls2/still-home · 100% SYNTHETIC HOUSEHOLD · ZERO REAL PII</div>
</div>

</body></html>"""


def main():
    render_html_to_pdf(build_html(), OUT)
    print(f"WROTE PDF: {OUT} ({OUT.stat().st_size // 1024} KB)", flush=True)


if __name__ == "__main__":
    main()
