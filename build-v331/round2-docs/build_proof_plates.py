#!/usr/bin/env python3
"""Generate crisp, tightly-cropped Braun/Leica Proof Plates from raw 1920x1080 iDX6011 Pro captures.
Eliminates blank whitespace and dev sidebars so Uliya text is 2.5x larger and legible inline on GitHub/Devpost.
"""
import base64
from io import BytesIO
from pathlib import Path
from PIL import Image
from design_system import HERE, font_face_css, TOKENS_CSS, render_html_to_png

HW = HERE.parent.parent / "docs" / "hardware-captures"
OUT = HERE.parent.parent / "docs" / "proof-plates"
OUT.mkdir(parents=True, exist_ok=True)


def b64_png(im: Image.Image) -> str:
    buf = BytesIO()
    im.save(buf, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def crop_uliya(src_name: str, box: tuple[int, int, int, int]) -> Image.Image:
    im = Image.open(HW / src_name).convert("RGB")
    return im.crop(box)


def build_collapsed_perm() -> Image.Image:
    """Crop 09-save-permission-prompt-1080p.png collapsing the 340px vertical whitespace gap."""
    im = Image.open(HW / "09-save-permission-prompt-1080p.png").convert("RGB")
    # Top part: Task header + mkdir tool summary (x=540..1520, y=260..470)
    top = im.crop((540, 260, 1520, 470))
    # Bottom part: Please confirm this action [Decline] [Allow once] + Qwen 3.5 35B Ask each time (x=540..1520, y=795..1055)
    bot = im.crop((540, 795, 1520, 1055))
    combined = Image.new("RGB", (top.width, top.height + 6 + bot.height), (236, 236, 240))
    combined.paste(top, (0, 0))
    combined.paste(bot, (0, top.height + 6))
    return combined


def render_plate(dst: Path, badge: str, title: str, sub: str, img_uri: str, accent: str = "#E5942E"):
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    {font_face_css()}
    {TOKENS_CSS}
    html, body {{ width:1280px; height:720px; overflow:hidden; background:#0E0F11; color:#F2F0EB; }}
    .wrap {{ position:absolute; inset:0; display:flex; flex-direction:column; padding:24px 32px 26px; gap:16px; }}
    .hdr {{ display:flex; justify-content:space-between; align-items:flex-end; border-bottom:1px solid #2A2D34; padding-bottom:12px; }}
    .stage {{ flex:1; background:#FFFFFF; border:1px solid #3A3E46; overflow:hidden; display:flex; align-items:center; justify-content:center; }}
    .stage img {{ width:100%; height:100%; object-fit:contain; }}
    </style></head><body>
    <div class="wrap">
      <div class="hdr">
        <div>
          <div class="mono" style="font-size:13px;color:{accent};letter-spacing:.12em">{badge}</div>
          <div style="font-size:26px;font-weight:750;letter-spacing:-.02em;margin-top:3px">{title}</div>
        </div>
        <div class="mono" style="text-align:right;font-size:12px;color:#9DA1AA;line-height:1.45">
          UGREEN iDX6011 PRO · UGOS PRO 1.21.1.0016<br>{sub}
        </div>
      </div>
      <div class="stage"><img src="{img_uri}"></div>
    </div></body></html>"""
    render_html_to_png(html, dst, 1280, 720, transparent=False, scale=1)


def main():
    # 1. Burglary Fast Lane (tight crop around Policy Limits + Laptop Verdict + SHA-256 + Camera Status)
    im_burg = crop_uliya("06-burglary-fast-lane-live-1080p.png", (560, 290, 1540, 920))
    render_plate(
        OUT / "plate-01-burglary-fast-lane.png",
        "LIVE HARDWARE PROOF 01 // 3-EXPERT BURGLARY CHECK (2m 35s)",
        "Policy Limit Verdict (+£699 Over-Limit) + Native SHA-256 + Camera Check",
        "QWEN 3.5 35B ON-DEVICE · ZERO CLOUD UPLOADS",
        b64_png(im_burg),
        "#E5942E",
    )

    # 2. Room Recall VLM (tight crop around tick-list + Qwen 3.5 35B status bar)
    im_rr = crop_uliya("07-room-recall-live-1080p.png", (560, 240, 1540, 860))
    render_plate(
        OUT / "plate-02-room-recall-vlm.png",
        "LIVE HARDWARE PROOF 02 // ON-DEVICE VISION-VLM ROOM RECALL (1m 55s)",
        "Unlisted Item Tick-List from Everyday Room Photos (0 Files Written)",
        "UG-PHOTO VISION-VLM · 100% LOCAL · ASK EACH TIME",
        b64_png(im_rr),
        "#E5942E",
    )

    # 3. Zero-Trust Ask-each-time Write Gate + Verified knowledge-agent save-text
    im_perm = build_collapsed_perm()
    render_plate(
        OUT / "plate-03-zero-trust-write-gate.png",
        "LIVE HARDWARE PROOF 03 // ZERO-TRUST WRITE GATE (UGOS PRO)",
        "Every Write Pauses for Explicit [Decline] / [Allow once] Confirmation",
        "UG-FILESYSTEM MKDIR + UG-KNOWLEDGE SAVE-TEXT VERIFIED",
        b64_png(im_perm),
        "#34A867",
    )

    # 4. Verified 5th Expert: knowledge-agent save-text output (02-evidence-index.md)
    im_save = crop_uliya("10-knowledge-save-text-live-1080p.png", (560, 220, 1540, 1055))
    render_plate(
        OUT / "plate-04-knowledge-save-text.png",
        "LIVE HARDWARE PROOF 04 // 5TH EXPERT: KNOWLEDGE-AGENT SAVE-TEXT",
        "Verified Sealed Markdown Write (verified: true · sourceUnchanged: true)",
        "02-EVIDENCE-INDEX.MD WRITTEN AFTER [ALLOW ONCE]",
        b64_png(im_save),
        "#34A867",
    )

    # 5. v3.6.1 Adversarial Adjuster Simulator + scan-dedupe + mediainfo + Net Payout Waterfall
    im_rt = crop_uliya("12-v360-adjuster-redteam-live-1080p.png", (640, 95, 1500, 895))
    render_plate(
        OUT / "plate-05-adjuster-redteam-v360.png",
        "LIVE HARDWARE PROOF 05 // ADVERSARIAL ADJUSTER SIMULATOR (v3.6.1)",
        "Duplicate Guard + mediainfo EXIF + True Net Payout Waterfall",
        "GROSS £2,199 -> CLAUSE 4.2 £1,500 -> EXCESS -£100 = £1,400 NET",
        b64_png(im_rt),
        "#D9381E",
    )

    # 6. v3.6.1 Pre-Trip Away-from-Home Bag Cover Check & Home-Office Business Trap
    im_trip = crop_uliya("13-v360-pretrip-homeoffice-live-1080p.png", (560, 200, 1540, 960))
    render_plate(
        OUT / "plate-06-pretrip-homeoffice-v360.png",
        "LIVE HARDWARE PROOF 06 // 365-DAY PRE-TRIP & HOME-OFFICE TRAP (v3.6.1)",
        "Away-from-Home Cap (+£199 Over Clause 4.8) & Verbatim Clause 4.9 Trap",
        "QWEN 3.5 35B LOCAL · READ_ERRORS: 0 · LOCAL_ONLY: TRUE",
        b64_png(im_trip),
        "#E5942E",
    )

    # 7. Native UGREEN Skill Hub Install Proof (v3.6.1 on iDX6011 Pro)
    install_src = HERE.parent.parent.parent / "testing-day-2026-12-02" / "captures" / "v361-live-install-chat.png"
    if install_src.exists():
        im_inst = Image.open(install_src).convert("RGB").crop((520, 70, 1560, 1055))
        render_plate(
            OUT / "plate-07-skill-hub-install-v361.png",
            "LIVE HARDWARE PROOF 07 // NATIVE SKILL HUB INSTALL (v3.6.1)",
            "10146894/home-inventory-claim-pack Installed Directly in Uliya (code: 0)",
            "ULIYA SKILL KIT v0.8.0 (0/0/0) · QWEN 3.5 35B LOCAL · ASK EACH TIME",
            b64_png(im_inst),
            "#34A867",
        )

    # 7. Full-width Hero Composite for README top (Burglary Fast Lane Left + Adjuster Red-Team Right)
    html_hero = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    {font_face_css()}
    {TOKENS_CSS}
    html, body {{ width:1280px; height:640px; overflow:hidden; background:#0E0F11; color:#F2F0EB; }}
    .wrap {{ position:absolute; inset:0; padding:22px 28px 24px; display:flex; flex-direction:column; gap:14px; }}
    .top {{ display:flex; justify-content:space-between; align-items:flex-end; border-bottom:1px solid #2A2D34; padding-bottom:10px; }}
    .grid {{ flex:1; display:grid; grid-template-columns:1.15fr 0.85fr; gap:16px; min-height:0; }}
    .card {{ display:flex; flex-direction:column; border:1px solid #3A3E46; background:#15171A; overflow:hidden; }}
    .ch {{ padding:8px 12px; border-bottom:1px solid #2A2D34; display:flex; justify-content:space-between; font-size:12px; }}
    .cb {{ flex:1; background:#FFFFFF; display:flex; align-items:center; justify-content:center; overflow:hidden; }}
    .cb img {{ width:100%; height:100%; object-fit:contain; }}
    </style></head><body>
    <div class="wrap">
      <div class="top">
        <div>
          <div class="mono" style="font-size:12px;color:#E5942E;letter-spacing:.12em">VERIFIED LIVE ON UGREEN iDX6011 PRO · 5 OF 5 ULIYA EXPERTS</div>
          <div style="font-size:26px;font-weight:750;letter-spacing:-.02em;margin-top:2px">Still Home v3.6.1 — Real On-Device Hardware Proof</div>
        </div>
        <div class="mono" style="text-align:right;font-size:12px;color:#9DA1AA;line-height:1.4">
          UGOS PRO 1.21.1.0016 · QWEN 3.5 35B LOCAL<br>38 CATALOG ACTIONS · ZERO CLOUD UPLOADS
        </div>
      </div>
      <div class="grid">
        <div class="card">
          <div class="ch mono"><span style="color:#E5942E">01 · ADVERSARIAL ADJUSTER RED-TEAM</span><span style="color:#9DA1AA">SCAN-DEDUPE + MEDIAINFO + WATERFALL</span></div>
          <div class="cb"><img src="{b64_png(im_rt)}"></div>
        </div>
        <div class="card">
          <div class="ch mono"><span style="color:#34A867">02 · ZERO-TRUST WRITE GATE</span><span style="color:#9DA1AA">EXPLICIT [ALLOW ONCE]</span></div>
          <div class="cb"><img src="{b64_png(im_perm)}"></div>
        </div>
      </div>
    </div></body></html>"""
    render_html_to_png(html_hero, OUT / "hero-composite-idx6011.png", 1280, 640, transparent=False, scale=1)
    print("GENERATED 7 PROOF PLATES IN:", OUT)


if __name__ == "__main__":
    main()
