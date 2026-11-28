#!/usr/bin/env python3
"""Render Still Home v3.4.0 Devpost & YouTube visual suite using 'STILL HOME // INSTRUMENT' design system.

Produces:
  - gallery-out/thumbnail-v340.png (1600x900 master) & thumbnail-youtube-1280x720.png
  - gallery-out/gallery-1-tonight-check.png (1600x1000)
  - gallery-out/gallery-2-room-recall.png (1600x1000)
  - gallery-out/gallery-3-burglary-fast-lane.png (1600x1000)
  - gallery-out/gallery-4-proof-forensics.png (1600x1000)
  - gallery-out/gallery-contact-sheet.png (2x3 visual QA sheet)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from design_system import (
    HERE, font_face_css, TOKENS_CSS, photo_uri, render_month_strip, sprockets_html, render_html_to_png
)

OUT = HERE / "gallery-out"
OUT.mkdir(parents=True, exist_ok=True)

LAPTOP_11 = [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11]  # April (5) missing
TEN_OF_TWELVE = list(range(10))


def wrap_doc(body_html: str, extra_css: str, width: int, height: int, bg: str) -> str:
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
{font_face_css()}
{TOKENS_CSS}
html, body {{ width: {width}px; height: {height}px; overflow: hidden; background: {bg}; position: relative; }}
{extra_css}
</style></head><body>{body_html}</body></html>"""


def day_chrome(idx_label: str, title: str, page_num: str) -> tuple[str, str]:
    header = f"""
    <div style="display:flex;justify-content:space-between;align-items:flex-end;padding:24px 44px 14px;border-bottom:1.5px solid var(--day-rule-heavy)">
      <div>
        <div class="mono" style="font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--day-ink-2)">{idx_label}</div>
        <div style="font-size:29px;font-weight:650;letter-spacing:-.03em;color:var(--day-ink);line-height:1.1;margin-top:4px">{title}</div>
      </div>
      <div class="mono" style="text-align:right;font-size:11px;color:var(--day-ink-3);line-height:1.45;letter-spacing:.06em;text-transform:uppercase">
        <div>STILL HOME v3.4.0 · UGREEN AI NAS</div>
        <div>ILLUSTRATIVE UI · SYNTHETIC UK HOUSEHOLD</div>
      </div>
    </div>"""
    footer = f"""
    <div class="mono" style="position:absolute;left:44px;right:44px;bottom:18px;display:flex;justify-content:space-between;align-items:center;padding-top:10px;border-top:1px solid var(--day-rule-grid);font-size:11px;color:var(--day-ink-3);letter-spacing:.06em;text-transform:uppercase">
      <span>LOCAL AI NAS · 5/5 ULIYA EXPERTS · ZERO CLOUD UPLOAD · SYNTHETIC DATA</span>
      <span style="color:var(--day-ink);font-weight:600">STILL HOME // {page_num}</span>
    </div>"""
    return header, footer


def build_thumbnail() -> str:
    p_lr = photo_uri("scenes/rr0201.jpg")
    p_lap = photo_uri("item-laptop.jpg")
    p_cam = photo_uri("item-camera.jpg")
    p_wat = photo_uri("item-watch.jpg")
    extra = """
    .frame { position:absolute; inset:18px; border:1px solid #2A2D34; display:flex; flex-direction:column; }
    .topbar { display:flex; justify-content:space-between; align-items:center; padding:12px 26px; border-bottom:1px solid #25282E; font-size:12px; letter-spacing:.12em; color:#A4A7AE; }
    .grid { flex:1; display:grid; grid-template-columns: 47% 53%; }
    .left { padding:34px 36px 28px 30px; border-right:1px solid #25282E; display:flex; flex-direction:column; justify-content:space-between; }
    .right { padding:24px 28px; display:flex; flex-direction:column; justify-content:space-between; background:#121316; }
    .carrier { background:#181A1E; border:1px solid #2E323A; }
    .pgrid { display:grid; grid-template-columns:1fr 1fr; gap:10px; padding:10px; }
    .pcell { position:relative; border:1px solid #2F333B; overflow:hidden; background:#0E0F11; }
    .pcell img { width:100%; height:228px; object-fit:cover; display:block; filter:contrast(1.06) saturate(0.88); }
    .fcode { position:absolute; left:8px; bottom:7px; background:rgba(14,15,17,.88); color:#E5942E; padding:2px 6px; font-size:11px; letter-spacing:.08em; border:1px solid #3A3E46; }
    """
    body = f"""
    <div class="frame">
      <div class="topbar mono">
        <span style="color:#F2F0EB;font-weight:600">STILL HOME // LOCAL AI NAS EVIDENCE INSTRUMENT</span>
        <span style="display:flex;align-items:center;gap:14px"><span>UGREEN iDX6011 PRO · ZERO CLOUD</span><span style="color:#34A867;border:1px solid #264A36;padding:2px 8px">SHA-256 BASELINE</span></span>
      </div>
      <div class="grid">
        <div class="left">
          <div>
            <div class="mono" style="font-size:16px;font-weight:600;letter-spacing:.13em;color:#E5942E">IF YOUR HOME BURNED TONIGHT</div>
            <div style="font-size:102px;font-weight:750;letter-spacing:-.045em;line-height:.94;color:#F2F0EB;margin-top:16px">£12,584.92</div>
            <div class="mono" style="font-size:18px;color:#A4A7AE;margin-top:14px;letter-spacing:.05em">10 OF 12 ITEMS PROVABLE · PROOF SCORE <span style="color:#F2F0EB;font-weight:700">83%</span></div>
            <div class="mono" style="margin-top:24px;background:#D9381E;color:#F9F8F5;padding:15px 18px;font-size:17.5px;font-weight:700;letter-spacing:.04em">
              £4,598 EXPOSED · CLAUSE 4.2 · 2 UNSPECIFIED
            </div>
            <div style="margin-top:34px">
              <div class="mono" style="font-size:13px;color:#A4A7AE;letter-spacing:.1em;margin-bottom:10px">SEEN AT HOME · 11 OF 12 MONTHS · <span style="color:#E5942E">APR MISSING</span></div>
              {render_month_strip(LAPTOP_11, gap_index=5, dark=True, cell_w=46, cell_h=44, labels=True, label_size=12)}
            </div>
            <div style="margin-top:30px;border-top:1px solid #25282E;padding-top:18px;display:grid;grid-template-columns:1fr 1fr;gap:14px" class="mono">
              <div style="border-left:3px solid #E5942E;padding-left:12px"><div style="font-size:11.5px;color:#A4A7AE">NEGATIVE-SPACE PROOF</div><div style="font-size:15px;color:#F2F0EB;font-weight:600;margin-top:3px">EXIF Ghost-Gear + ±15m</div></div>
              <div style="border-left:3px solid #34A867;padding-left:12px"><div style="font-size:11.5px;color:#A4A7AE">BURGLARY FAST LANE</div><div style="font-size:15px;color:#F2F0EB;font-weight:600;margin-top:3px">4 Replies · 4 Prompts</div></div>
            </div>
          </div>
          <div style="border-top:1px solid #25282E;padding-top:18px;display:flex;justify-content:space-between;align-items:flex-end">
            <div>
              <div style="font-size:42px;font-weight:750;letter-spacing:-.035em;color:#F2F0EB;line-height:1">Still Home</div>
              <div style="font-size:16px;color:#A4A7AE;margin-top:5px">Room Recall, EXIF Ghost-Gear &amp; Claim Proof on your NAS.</div>
            </div>
            <div class="mono" style="font-size:12px;color:#A4A7AE;text-align:right;line-height:1.45">5/5 ULIYA EXPERTS<br>LOCAL AI NAS</div>
          </div>
        </div>
        <div class="right">
          <div class="carrier">
            {sprockets_html(22)}
            <div class="pgrid">
              <div class="pcell"><img src="{p_lr}"><span class="fcode mono">01A · LIVING ROOM</span></div>
              <div class="pcell"><img src="{p_lap}"><span class="fcode mono">02A · LAPTOP 11/12</span></div>
              <div class="pcell"><img src="{p_cam}"><span class="fcode mono">03A · KESTREL K4</span></div>
              <div class="pcell"><img src="{p_wat}"><span class="fcode mono">04A · WATCH · STALE</span></div>
            </div>
            {sprockets_html(22)}
          </div>
          <div style="margin-top:14px;background:#1A150E;border:1px solid #4A371A;border-left:3px solid #E5942E;padding:15px 18px">
            <div class="mono" style="font-size:12.5px;font-weight:600;color:#E5942E;letter-spacing:.08em">EXIF GHOST-GEAR · NEGATIVE-SPACE PROOF</div>
            <div style="font-size:15.5px;color:#F2F0EB;margin-top:4px;line-height:1.35">Aurelle Phone 15 Pro proved with <b>0 photos of the device</b> — via raw unstripped NAS camera EXIF.</div>
          </div>
        </div>
      </div>
    </div>"""
    return wrap_doc(body, extra, 1600, 900, "#0E0F11")


def build_gallery_1() -> str:
    header, footer = day_chrome("01 // TONIGHT CHECK & EXIF GHOST-GEAR", "One question, a first proof, then your exact protection gap tonight", "01 / 04")
    p_lap = photo_uri("item-laptop.jpg")
    p_cam = photo_uri("item-camera.jpg")
    extra = """
    .main { display:grid; grid-template-columns: 43% 57%; height: 830px; padding: 24px 44px 0; gap: 32px; }
    .col-l { border-right: 1px solid var(--day-rule-grid); padding-right: 28px; display:flex; flex-direction:column; gap:14px; }
    .turn { padding: 11px 0 11px 14px; border-left: 2.5px solid #111214; border-bottom: 1px solid var(--day-rule-hair); }
    .turn.ai { border-left-color: #9C9990; }
    .spk { font-size: 10px; font-weight: 600; letter-spacing: .12em; color: var(--day-ink-3); margin-bottom: 4px; }
    .plate { background: var(--day-plate); border: 1px solid var(--day-rule-grid); padding: 14px 16px; }
    .kv { display:flex; justify-content:space-between; padding:7px 0; border-top:1px solid var(--day-rule-hair); font-size:13.5px; }
    .darkstrip { background:#141517; border:1px solid #2A2D34; padding:12px; margin-top:16px; }
    .strip3 { display:grid; grid-template-columns: 1fr 1fr 1.15fr; gap:10px; }
    .sf { border:1px solid #2E323A; background:#0E0F11; position:relative; }
    .sf img { width:100%; height:146px; object-fit:cover; display:block; filter:contrast(1.06) saturate(.9); }
    .sfcap { padding:6px 8px; font-size:10px; color:#A4A7AE; letter-spacing:.06em; border-top:1px solid #25282E; }
    .ghost { border:1px dashed #E5942E; background:#14120E; padding:12px; display:flex; flex-direction:column; justify-content:space-between; position:relative; }
    .tick { position:absolute; width:10px; height:10px; border-color:#E5942E; border-style:solid; }
    .actrow { display:grid; grid-template-columns: 34px 1fr auto; gap:12px; align-items:center; padding:9px 0; border-top:1px solid var(--day-rule-hair); font-size:13.5px; }
    """
    body = f"""
    {header}
    <div class="main">
      <div class="col-l">
        <div class="mono" style="font-size:11px;font-weight:600;letter-spacing:.11em;color:var(--day-ink)">STEP 01 · FIRST PROOF (READ-ONLY · ZERO SAVES)</div>
        <div class="turn ai">
          <div class="spk mono">ULIYA // STILL HOME</div>
          <div style="font-size:15px;font-weight:500">What is the one valuable you would hate most to lose?</div>
          <div class="mono" style="font-size:11px;color:var(--day-ink-3);margin-top:4px">I won't change your files or send anything anywhere.</div>
        </div>
        <div class="turn">
          <div class="spk mono">USER // SAM</div>
          <div style="font-size:15px;font-weight:600">My laptop</div>
        </div>
        <div class="plate">
          <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px">
            <span style="font-size:15px;font-weight:650">First proof: 14-inch laptop</span>
            <span class="mono" style="font-size:12px;font-weight:600;color:var(--day-ink)">11 OF 12 MO</span>
          </div>
          {render_month_strip(LAPTOP_11, gap_index=5, dark=False, cell_w=27, cell_h=26, labels=True)}
          <div class="mono" style="display:flex;justify-content:space-between;font-size:11px;color:var(--day-ink-3);margin-top:7px;margin-bottom:10px">
            <span style="color:var(--sig-vermilion-text)">APR: NO PHOTO</span><span>LAST AT HOME SUN 18 OCT</span>
          </div>
          <div class="kv"><span style="color:var(--day-ink-2)">Receipt · Northgate Electronics</span><span class="mono" style="font-weight:600">£2,199.00</span></div>
          <div class="kv"><span style="color:var(--day-ink-2)">Policy clause 4.2 · Not specified</span><span class="mono" style="font-weight:600;color:var(--sig-vermilion-text)">OVER £1,500 LIMIT</span></div>
          <div class="kv" style="padding-bottom:0"><span style="color:var(--day-ink-2)">Bonus EXIF Ghost-Gear</span><span class="mono" style="font-weight:600;color:var(--sig-amber-text)">Aurelle Phone 15 Pro</span></div>
        </div>
        <div class="turn ai" style="border-bottom:none">
          <div class="spk mono">ULIYA // STILL HOME · 0 FILES WRITTEN</div>
          <div style="font-size:14px">Nothing has been saved. Check the rest of your home the same way?</div>
        </div>
        <div class="plate" style="background:var(--day-well);border-left:3px solid #111214;padding:11px 14px">
          <div class="mono" style="font-size:10.5px;font-weight:600;letter-spacing:.1em">QUICK SAVE DEFAULT · 2–3 PROMPTS ONLY</div>
          <div style="font-size:13px;color:var(--day-ink-2);margin-top:3px"><b>2 prompts</b> compact (1 folder + 1 file) or <b>3 prompts</b> for a 12-item split (down from 6). SHA-256 baseline recorded; originals untouched.</div>
        </div>
      </div>

      <div style="display:flex;flex-direction:column;justify-content:space-between">
        <div>
          <div class="mono" style="font-size:11px;font-weight:600;letter-spacing:.11em;color:var(--day-ink)">STEP 02 · MONEY-FIRST TONIGHT CHECK (AFTER FULL SWEEP)</div>
          <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:8px">
            <div>
              <div style="font-size:13.5px;color:var(--day-ink-2)">If you had to claim tonight, you could prove</div>
              <div style="font-size:74px;font-weight:750;letter-spacing:-.045em;line-height:.96;color:var(--day-ink);margin-top:4px">£12,584.92</div>
            </div>
            <div style="text-align:right;padding-bottom:6px">
              <div style="font-size:28px;font-weight:700;letter-spacing:-.02em">10 of 12</div>
              <div class="mono" style="font-size:11px;color:var(--day-ink-3);letter-spacing:.08em">ITEMS PROVABLE · SCORE 83%</div>
            </div>
          </div>

          <div class="mono" style="margin-top:14px;background:var(--sig-vermilion);color:#F9F8F5;padding:11px 16px;display:flex;justify-content:space-between;align-items:center;font-size:13px;font-weight:600;letter-spacing:.04em">
            <span>£4,598 EXPOSED OVER CLAUSE 4.2 · 2 ITEMS UNSPECIFIED</span>
            <span>LAPTOP + CAMERA</span>
          </div>
          <div style="font-size:12.5px;color:var(--day-ink-2);margin-top:6px">
            Diver's watch (£3,950) is already specified (S1). Unspecified valuables total <b>£5,626.99</b> — above your £5,000 cap (clause 4.4).
          </div>

          <div class="darkstrip">
            <div class="mono" style="display:flex;justify-content:space-between;font-size:10px;color:#E5942E;letter-spacing:.1em;margin-bottom:8px">
              <span>NEGATIVE-SPACE EVIDENCE STRIP // SEEN AT HOME VS. SHOT AT HOME</span>
              <span>RAW NAS EXIF INTACT</span>
            </div>
            <div class="strip3">
              <div class="sf">
                <img src="{p_lap}">
                <div class="sfcap mono"><span style="color:#E5942E">01A</span> · IMG_0031 · SEEN 11/12 MO</div>
              </div>
              <div class="sf">
                <img src="{p_cam}">
                <div class="sfcap mono"><span style="color:#E5942E">02A</span> · IMG_0013 · SESSION-ANCHORED</div>
              </div>
              <div class="ghost">
                <span class="tick" style="top:6px;left:6px;border-width:1.5px 0 0 1.5px"></span>
                <span class="tick" style="top:6px;right:6px;border-width:1.5px 1.5px 0 0"></span>
                <span class="tick" style="bottom:6px;left:6px;border-width:0 0 1.5px 1.5px"></span>
                <span class="tick" style="bottom:6px;right:6px;border-width:0 1.5px 1.5px 0"></span>
                <div class="mono" style="font-size:10px;color:#E5942E;letter-spacing:.1em;text-align:center;margin-top:4px">0 PHOTOS OF DEVICE</div>
                <div style="text-align:center;color:#F2F0EB;font-size:13.5px;font-weight:650;line-height:1.3">EXIF GHOST-GEAR<br><span style="color:#E5942E">Aurelle Phone 15 Pro</span></div>
                <div class="mono" style="font-size:10px;color:#A4A7AE;text-align:center;line-height:1.35">SHOT AT HOME 9/12 MO<br>PROVED BY PHOTOS IT TOOK</div>
              </div>
            </div>
          </div>

          <div style="margin-top:16px">
            <div class="mono" style="font-size:11px;font-weight:600;letter-spacing:.11em;margin-bottom:6px">WEEKEND PROTOCOL · CLOSE YOUR GAP BEFORE A LOSS</div>
            <div class="actrow">
              <span class="mono" style="font-weight:600;color:var(--day-ink)">01</span>
              <span>Confirm bank statement line for <b>50mm f/1.8 prime lens</b> (£449.00)</span>
              <span class="mono" style="font-size:12px;font-weight:600;color:var(--sig-verified-day)">83% → 92%</span>
            </div>
            <div class="actrow">
              <span class="mono" style="font-weight:600;color:var(--day-ink)">02</span>
              <span>Re-photograph <b>Diver's automatic wristwatch</b> (last at home 3 Jan 2023)</span>
              <span class="mono" style="font-size:12px;color:var(--sig-vermilion-text)">STALE &gt;12 MO</span>
            </div>
            <div class="actrow">
              <span class="mono" style="font-weight:600;color:var(--day-ink)">03</span>
              <span>Add receipt or order PDF for <b>Hybrid bike</b> · or say <span class="mono" style="background:var(--day-well);padding:2px 6px">"draft insurer email"</span></span>
              <span class="mono" style="font-size:12px;color:var(--day-ink-2)">1-TAP FIX</span>
            </div>
          </div>

          <div class="plate" style="margin-top:16px;background:var(--day-well);border-left:3px solid var(--sig-amber);padding:11px 14px">
            <div class="mono" style="font-size:10.5px;font-weight:600;letter-spacing:.1em;color:var(--day-ink)">PRE-LOSS FORENSIC STRESS-TEST (DOCUMENT-AGENT METADATA + EXIF)</div>
            <div style="font-size:12.5px;color:var(--day-ink-2);margin-top:3px">Checks receipt PDFs for <span class="mono">ModDate &gt; CreationDate</span> edits, photo/receipt chronology mismatches, and away-from-home sub-limit exposure (clause 4.8) before a claim.</div>
          </div>
        </div>
      </div>
    </div>
    {footer}"""
    return wrap_doc(body, extra, 1600, 1000, "#EFECE6")


def build_gallery_2() -> str:
    header, footer = day_chrome("02 // ROOM RECALL · BEFORE OR AFTER A LOSS", "Your everyday photos remember what was in the room", "02 / 04")
    p1 = photo_uri("scenes/rr0201.jpg")
    p2 = photo_uri("scenes/rr0202.jpg")
    p3 = photo_uri("scenes/rr0203.jpg")
    p4 = photo_uri("scenes/rr0204.jpg")
    extra = """
    .wrap { padding: 20px 44px 0; }
    .strip { background:#141517; border:1px solid #2A2D34; }
    .frames4 { display:grid; grid-template-columns:repeat(4, 1fr); gap:10px; padding:10px 12px; }
    .fc { position:relative; border:1px solid #2F333B; background:#0E0F11; overflow:hidden; }
    .fc img { width:100%; height:196px; object-fit:cover; display:block; filter:contrast(1.06) saturate(.88); }
    .tag { position:absolute; left:8px; bottom:7px; background:rgba(14,15,17,.88); color:#E5942E; border:1px solid #3A3E46; padding:2px 6px; font-size:10px; letter-spacing:.07em; }
    .plus { position:absolute; right:8px; top:8px; background:#D9381E; color:#F9F8F5; padding:2px 7px; font-size:10px; font-weight:600; letter-spacing:.06em; }
    .bot { display:grid; grid-template-columns: 64% 36%; gap:28px; margin-top:22px; }
    .ledger { background:var(--day-plate); border:1px solid var(--day-rule-grid); padding:20px 22px; }
    .lrow { display:grid; grid-template-columns: 1fr auto 74px; align-items:center; gap:14px; padding:12px 0; border-top:1px solid var(--day-rule-hair); }
    .chk { width:22px; height:22px; border:1.5px solid #111214; margin-left:auto; }
    .darkcard { background:#111214; color:#F2F0EB; padding:22px 24px; display:flex; flex-direction:column; justify-content:space-between; }
    .krow { display:flex; align-items:baseline; gap:18px; padding:13px 0; border-top:1px solid #2A2D34; }
    """
    body = f"""
    {header}
    <div class="wrap">
      <div class="strip">
        {sprockets_html(28)}
        <div class="frames4">
          <div class="fc"><img src="{p1}"><span class="tag mono">01 · DEC 2025 · AT HOME</span><span class="plus mono">+ SOUNDBAR</span></div>
          <div class="fc"><img src="{p2}"><span class="tag mono">02 · MAR 2026 · AT HOME</span></div>
          <div class="fc"><img src="{p3}"><span class="tag mono">03 · MAY 2026 · AT HOME</span><span class="plus mono">+ STAND MIXER</span></div>
          <div class="fc"><img src="{p4}"><span class="tag mono">04 · JUL 2026 · PERSON (DATES ONLY)</span></div>
        </div>
        <div class="mono" style="display:flex;justify-content:space-between;padding:6px 14px 10px;font-size:10.5px;color:#A4A7AE;border-top:1px solid #25282E">
          <span>PRE-VISION FILTER: 4 AT-HOME PRE-FIRE PHOTOS KEPT · 1 HOLIDAY PHOTO DROPPED · 1 POST-FIRE PHOTO DROPPED</span>
          <span style="color:#E5942E">0 FACE RECOGNITION</span>
        </div>
      </div>

      <div class="bot">
        <div class="ledger">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px">
            <div>
              <div class="mono" style="font-size:10.5px;color:var(--day-ink-3);letter-spacing:.1em">USER // SAM · "THERE WAS A FIRE IN THE LIVING ROOM ON TUE 27 OCT AT 21:40"</div>
              <div style="font-size:18px;font-weight:650;margin-top:3px">Room Recall Ledger · Living Room</div>
            </div>
            <div class="mono" style="font-size:10.5px;font-weight:600;color:var(--sig-verified-day);border:1px solid var(--sig-verified-day);padding:4px 8px">READ-ONLY · 0 WRITES</div>
          </div>

          <div style="background:var(--day-well);padding:10px 14px;font-size:13.5px;margin-bottom:10px;display:flex;align-items:baseline;gap:8px">
            <span class="mono" style="font-weight:600;font-size:11px;letter-spacing:.08em;color:var(--sig-verified-day)">ON YOUR LIST (3) ·</span>
            <span>55in TV · Electric guitar · Handheld games console</span>
          </div>

          <div class="mono" style="display:grid;grid-template-columns:1fr auto 74px;font-size:10px;color:var(--day-ink-3);letter-spacing:.1em;padding:6px 0">
            <span>SEEN IN YOUR PHOTOS, NEVER LISTED +</span><span>DATES SEEN</span><span style="text-align:right">TICK TO ADD</span>
          </div>
          <div class="lrow">
            <div><b>4. Soundbar</b> <span class="mono" style="font-size:11.5px;color:var(--day-ink-3)">(brand not visible)</span></div>
            <div class="mono" style="font-size:12px;color:var(--day-ink-2)">2025-12-25 → 2026-07-19</div>
            <div class="chk"></div>
          </div>
          <div class="lrow">
            <div><b>5. Stand mixer</b> <span class="mono" style="font-size:11.5px;color:var(--day-ink-3)">(brand not visible)</span></div>
            <div class="mono" style="font-size:12px;color:var(--day-ink-2)">2026-05-17</div>
            <div class="chk"></div>
          </div>
          <div class="lrow">
            <div style="color:var(--day-ink-2)"><b>6. Unsure ?</b> — small black device on coffee table</div>
            <div class="mono" style="font-size:11.5px;color:var(--sig-amber-text)">SHOWN · NEVER ADDED</div>
            <div class="mono" style="text-align:right;font-size:11px;color:var(--day-ink-3)">—</div>
          </div>
          <div class="mono" style="margin-top:12px;padding-top:10px;border-top:1.5px solid #111214;display:flex;justify-content:space-between;font-size:12px;font-weight:600">
            <span>NOTHING IS ADDED WITHOUT YOUR TICK.</span>
            <span style="color:var(--sig-vermilion-text)">ADDED WITHOUT A TICK: 0</span>
          </div>
        </div>

        <div class="darkcard">
          <div>
            <div class="mono" style="font-size:11px;color:#E5942E;letter-spacing:.12em">ACROSS 1 ROOM · SUMMARY</div>
            <div class="krow" style="margin-top:12px">
              <span style="font-size:48px;font-weight:750;line-height:1">3</span>
              <span style="font-size:14px;color:#A4A7AE">items already on your inventory</span>
            </div>
            <div class="krow">
              <span style="font-size:48px;font-weight:750;line-height:1;color:#E5942E">2</span>
              <span style="font-size:14px;color:#F2F0EB">you never listed:<br><b>Soundbar · Stand mixer</b></span>
            </div>
            <div class="krow">
              <span style="font-size:48px;font-weight:750;line-height:1;color:#7F838C">1</span>
              <span style="font-size:14px;color:#A4A7AE">unsure item (never auto-added)</span>
            </div>
          </div>
          <div style="border-top:1px solid #2A2D34;padding-top:14px">
            <div class="mono" style="font-size:11px;color:#34A867;letter-spacing:.08em">NO INVENTORY NEEDED</div>
            <div style="font-size:13px;color:#A4A7AE;margin-top:4px;line-height:1.45">Works before or after a loss from ordinary photos on your NAS. Up to 6 photos/room · 5 rooms max.</div>
          </div>
        </div>
      </div>
    </div>
    {footer}"""
    return wrap_doc(body, extra, 1600, 1000, "#EFECE6")


def build_gallery_3() -> str:
    header, footer = day_chrome("03 // 4-REPLY BURGLARY FAST LANE", "Four calm replies to a SHA-256 verified claim pack — ready to check", "03 / 04")
    extra = """
    .main { display:grid; grid-template-columns: 51% 49%; gap:32px; padding:24px 44px 0; height:830px; }
    .tblock { border-left: 2.5px solid #111214; padding:10px 0 12px 16px; border-bottom:1px solid var(--day-rule-hair); }
    .tblock.ai { border-left-color:#9C9990; }
    .tbl { width:100%; border-collapse:collapse; margin-top:8px; font-size:13.5px; }
    .tbl td { padding:6px 0; border-top:1px solid var(--day-rule-hair); }
    .plate { background:var(--day-plate); border:1px solid var(--day-rule-grid); padding:18px 20px; }
    .prow { display:grid; grid-template-columns: 110px 1fr 78px; align-items:center; padding:9px 0; border-top:1px solid var(--day-rule-hair); font-size:13px; }
    .fbox { display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-top:10px; }
    .fitem { border:1px solid var(--day-rule-grid); background:var(--day-chassis); padding:9px 11px; font-size:12px; }
    """
    body = f"""
    {header}
    <div class="main">
      <div style="border-right:1px solid var(--day-rule-grid);padding-right:28px;display:flex;flex-direction:column;justify-content:space-between">
        <div>
          <div class="mono" style="font-size:11px;font-weight:600;letter-spacing:.11em;margin-bottom:10px">FORENSIC CONSOLE · TYPED OR VOICE-NOTE INTAKE</div>
          <div class="tblock">
            <div class="mono" style="font-size:10px;color:var(--day-ink-3);letter-spacing:.1em">REPLY 01 / 04 · USER // SAM</div>
            <div style="font-size:15px;font-weight:600;margin-top:2px">"We were burgled last night. Out from 6pm to 7:30am. The laptop, the watch and the games console are gone."</div>
          </div>
          <div class="tblock ai">
            <div class="mono" style="font-size:10px;color:var(--day-ink-3);letter-spacing:.1em">ULIYA // STILL HOME · INVENTORY LOADED</div>
            <div style="font-size:14px;margin-top:3px">I'm sorry this happened. Nothing is sent until you choose to send it. Window: <b>Wed 28 Oct, 18:00–Thu 29 Oct, 07:30 GMT</b>.</div>
            <table class="tbl">
              <tr><td>1. Diver's automatic wristwatch <span class="mono" style="font-size:11px;color:var(--day-ink-3)">(specified S1)</span></td><td class="mono" style="text-align:right;font-weight:600">£3,950.00</td></tr>
              <tr><td>2. 14-inch laptop <span class="mono" style="font-size:11px;color:var(--day-ink-3)">(serial NG4ZX7HKQ6L4)</span></td><td class="mono" style="text-align:right;font-weight:600">£2,199.00</td></tr>
              <tr><td>3. Handheld games console</td><td class="mono" style="text-align:right;font-weight:600">£309.99</td></tr>
            </table>
            <div style="font-size:13.5px;font-weight:600;margin-top:8px">Are those the right items and times?</div>
          </div>
          <div class="tblock">
            <div class="mono" style="font-size:10px;color:var(--day-ink-3);letter-spacing:.1em">REPLY 02 / 04 · USER // SAM</div>
            <div style="font-size:14.5px;font-weight:600">"Yes, those 3."</div>
          </div>
          <div class="tblock ai">
            <div class="mono" style="font-size:10px;color:var(--day-ink-3);letter-spacing:.1em">ULIYA // STILL HOME</div>
            <div style="font-size:13.5px">All 3 matched to receipts. Crime reference number? Or say <b>"later"</b>.</div>
          </div>
          <div class="tblock">
            <div class="mono" style="font-size:10px;color:var(--day-ink-3);letter-spacing:.1em">REPLY 03 / 04 → REPLY 04 / 04 · USER // SAM</div>
            <div style="font-size:14.5px;font-weight:600">"Later." → "Yes, save."</div>
          </div>
          <div class="plate" style="margin-top:14px;padding:13px 15px">
            <div class="mono" style="font-size:10.5px;font-weight:600;letter-spacing:.1em;color:var(--day-ink)">THEFT FIRST-HOURS CHECKLIST (SHOWN IN REPLY 1)</div>
            <div style="font-size:12.5px;color:var(--day-ink-2);margin-top:6px;line-height:1.5">
              1. Report to the police and note the crime reference.<br>
              2. Notify your insurer by <b>Fri 27 Nov</b> (30 days · clause 8.1).<br>
              3. Ask your network to block any stolen phone/tablet IMEI.<br>
              4. Photograph door, window, or lock damage before repairs.
            </div>
          </div>
          <div class="plate" style="margin-top:12px;background:var(--day-well);padding:11px 14px">
            <div class="mono" style="font-size:10.5px;font-weight:600;letter-spacing:.09em">VOICE-NOTE INTAKE OPTIONAL (AUDIO-TRANSCRIPTION)</div>
            <div style="font-size:12.5px;color:var(--day-ink-2);margin-top:3px">Drop a spoken voice memo path at 2 AM instead of typing; Still Home transcribes locally and enters Reply 1 cleanly.</div>
          </div>
        </div>
        <div class="mono" style="background:#141517;color:#F2F0EB;border-left:3px solid #E5942E;padding:11px 14px;font-size:11px">
          5TH EXPERT (SECURITY-MONITOR-AGENT) RAN READ-ONLY DURING SAVE · 0 EXTRA PROMPTS
        </div>
      </div>

      <div style="display:flex;flex-direction:column;gap:16px">
        <div class="plate">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
            <span class="mono" style="font-size:11px;font-weight:600;letter-spacing:.1em">WRITE-PERMISSION AUDIT · LINKS-ONLY DEFAULT</span>
            <span class="mono" style="font-size:11px;font-weight:600;color:var(--day-ink)">4 SAVE PROMPTS</span>
          </div>
          <div class="prow"><span class="mono" style="color:var(--day-ink-3)">PROMPT 1/4</span><span class="mono">HomeInventory/Claims/Claim-2026-10-28/</span><span class="mono" style="text-align:right;color:var(--sig-verified-day);font-weight:600"><i class="led led-ok-day"></i> SAVED</span></div>
          <div class="prow"><span class="mono" style="color:var(--day-ink-3)">PROMPT 2/4</span><span class="mono">01-claim-letter.md</span><span class="mono" style="text-align:right;color:var(--sig-verified-day);font-weight:600"><i class="led led-ok-day"></i> SAVED</span></div>
          <div class="prow"><span class="mono" style="color:var(--day-ink-3)">PROMPT 3/4</span><span class="mono">02-evidence-index.md</span><span class="mono" style="text-align:right;color:var(--sig-verified-day);font-weight:600"><i class="led led-ok-day"></i> SAVED</span></div>
          <div class="prow"><span class="mono" style="color:var(--day-ink-3)">PROMPT 4/4</span><span class="mono">03-incident-record.md</span><span class="mono" style="text-align:right;color:var(--sig-verified-day);font-weight:600"><i class="led led-ok-day"></i> SAVED</span></div>
          <div class="mono" style="font-size:11px;color:var(--day-ink-3);margin-top:8px;padding-top:8px;border-top:1px solid var(--day-rule-hair)">
            OPTIONAL: SAY "YES, SAVE, WITH COPIES" FOR 7 VERIFIED COPIES (11 PROMPTS). ORIGINALS NEVER MODIFIED.
          </div>
        </div>

        <div class="plate" style="flex:1;display:flex;flex-direction:column;justify-content:space-between">
          <div>
            <div class="mono" style="font-size:11px;font-weight:600;letter-spacing:.1em;color:var(--day-ink)">CLAIM PACK MANIFEST · READY TO CHECK</div>
            <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:8px;padding-bottom:10px;border-bottom:1.5px solid #111214">
              <div>
                <div style="font-size:48px;font-weight:750;letter-spacing:-.04em;line-height:1">£6,458.99</div>
                <div class="mono" style="font-size:11.5px;color:var(--day-ink-2);margin-top:4px">3 STOLEN ITEMS · RECEIPTED TOTAL</div>
              </div>
              <div style="text-align:right">
                <div class="mono" style="font-size:14px;font-weight:700;color:var(--sig-verified-day)">7 OF 7 UNCHANGED</div>
                <div class="mono" style="font-size:11px;color:var(--day-ink-3);margin-top:3px">SHA-256 RE-VERIFIED SINCE 23 OCT</div>
              </div>
            </div>
            <div class="fbox mono">
              <div class="fitem"><b>01-claim-letter</b><br><span style="color:var(--day-ink-3)">Cover · Schedule · E01–E07</span></div>
              <div class="fitem"><b>02-evidence-index</b><br><span style="color:var(--day-ink-3)">Full 64-hex SHA-256 table</span></div>
              <div class="fitem"><b>03-incident-record</b><br><span style="color:var(--day-ink-3)">Police serials · Camera status</span></div>
              <div class="fitem"><b>Original exhibits (7)</b><br><span style="color:var(--day-ink-3)">Untouched at NAS paths</span></div>
            </div>
            <div style="margin-top:12px;background:#141517;color:#F2F0EB;padding:10px 12px;border:1px solid #2A2D34" class="mono">
              <div style="font-size:9.5px;color:#E5942E;letter-spacing:.1em;margin-bottom:5px">SHA-256 RE-CHECK EXCERPT (ONE FILE PER CALL)</div>
              <div style="font-size:10.5px;display:flex;justify-content:space-between;padding:2px 0"><span>E01 · Photos/Home/IMG_0001.jpg</span><span style="color:#34A867">UNCHANGED · 2026-10-23</span></div>
              <div style="font-size:10.5px;display:flex;justify-content:space-between;padding:2px 0"><span>E02 · Photos/Home/IMG_0011.jpg (S/N)</span><span style="color:#34A867">UNCHANGED · 2026-10-23</span></div>
              <div style="font-size:10.5px;display:flex;justify-content:space-between;padding:2px 0"><span>E03 · Documents/Receipts/r01-northgate.pdf</span><span style="color:#34A867">UNCHANGED · 2026-10-23</span></div>
            </div>
          </div>

          <div style="margin-top:12px">
            <div class="mono" style="background:var(--sig-vermilion);color:#F9F8F5;padding:10px 14px;display:flex;justify-content:space-between;font-size:12.5px;font-weight:600">
              <span>NOTIFY INSURER BY FRI 27 NOV (CLAUSE 8.1)</span>
              <span>NOTHING SENT</span>
            </div>
            <div class="mono" style="font-size:11px;color:var(--day-ink-3);margin-top:7px">
              Add your name, address &amp; policy number before sending. Keep a copy off the NAS so it stays safe if stolen or damaged.
            </div>
          </div>
        </div>
      </div>
    </div>
    {footer}"""
    return wrap_doc(body, extra, 1600, 1000, "#EFECE6")


def build_gallery_4() -> str:
    header, footer = day_chrome("04 // PROOF TIMELINE, RENEWAL WATCH & FORENSICS", "Catch weak proof, silent renewal cuts, and tampered files before a claim", "04 / 04")
    p_lap = photo_uri("item-laptop.jpg")
    p_cam = photo_uri("item-camera.jpg")
    p_con = photo_uri("item-console.jpg")
    p_wat = photo_uri("item-watch.jpg")
    extra = """
    .main { display:grid; grid-template-columns: 56% 44%; gap:30px; padding:22px 44px 0; height:830px; }
    .plate { background:var(--day-plate); border:1px solid var(--day-rule-grid); padding:18px 22px; }
    .mrow { display:grid; grid-template-columns: 74px 1fr; gap:14px; padding:11px 0; border-top:1px solid var(--day-rule-hair); align-items:center; }
    .thumb { width:74px; height:54px; object-fit:cover; border:1px solid #111214; display:block; filter:contrast(1.05); }
    .kv { display:flex; justify-content:space-between; padding:7px 0; border-top:1px solid var(--day-rule-hair); font-size:13.5px; }
    .forensic { background:#141517; color:#F2F0EB; padding:18px 20px; border:1px solid #2A2D34; }
    .frow { display:flex; justify-content:space-between; align-items:center; padding:9px 0; border-top:1px solid #25282E; font-size:12px; }
    """
    body = f"""
    {header}
    <div class="main">
      <div class="plate" style="display:flex;flex-direction:column;justify-content:space-between">
        <div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
            <span class="mono" style="font-size:11px;font-weight:600;letter-spacing:.1em">SEEN AT HOME // 12-MONTH EVIDENCE MATRIX</span>
            <span class="mono" style="font-size:10.5px;color:var(--day-ink-3)">NOV 2025 → OCT 2026</span>
          </div>

          <div class="mrow">
            <img class="thumb" src="{p_lap}">
            <div>
              <div style="display:flex;justify-content:space-between;margin-bottom:5px"><b>14-inch laptop</b><span class="mono" style="font-size:12px;font-weight:600">11 OF 12 MO</span></div>
              {render_month_strip(LAPTOP_11, gap_index=5, dark=False, cell_w=36, cell_h=21, labels=True)}
              <div class="mono" style="font-size:10.5px;color:var(--day-ink-3);margin-top:4px">NO APRIL PHOTO · LAST AT HOME SUN 18 OCT</div>
            </div>
          </div>

          <div class="mrow">
            <div style="width:74px;height:54px;background:#141517;border:1px dashed #E5942E;display:flex;align-items:center;justify-content:center;text-align:center;color:#E5942E;font-size:9px;padding:4px" class="mono">0 PHOTOS<br>EXIF ONLY</div>
            <div>
              <div style="display:flex;justify-content:space-between;margin-bottom:5px"><b>Aurelle Phone 15 Pro <span class="mono" style="font-size:10.5px;color:var(--sig-amber-text)">(SHOT AT HOME · GHOST-GEAR)</span></b><span class="mono" style="font-size:12px;font-weight:600;color:var(--sig-amber-text)">9 OF 12 MO</span></div>
              {render_month_strip([0, 2, 3, 4, 6, 8, 9, 10, 11], dark=False, cell_w=36, cell_h=21, labels=True)}
              <div class="mono" style="font-size:10.5px;color:var(--day-ink-3);margin-top:4px">PROVED SOLELY BY UNSTRIPPED RAW CAMERA EXIF ON NAS</div>
            </div>
          </div>

          <div class="mrow">
            <img class="thumb" src="{p_cam}">
            <div>
              <div style="display:flex;justify-content:space-between;margin-bottom:5px"><b>Full-frame mirrorless camera <span class="mono" style="font-size:10.5px;color:var(--sig-verified-day)">(SESSION-ANCHORED)</span></b><span class="mono" style="font-size:12px;font-weight:600">3 OF 12 MO</span></div>
              {render_month_strip([1, 3, 11], dark=False, cell_w=36, cell_h=21, labels=True)}
              <div class="mono" style="font-size:10.5px;color:var(--day-ink-3);margin-top:4px">GPS-LESS SHOTS ANCHORED WITHIN ±15 MIN OF HOME PHONE PHOTOS</div>
            </div>
          </div>

          <div class="mrow">
            <img class="thumb" src="{p_con}">
            <div>
              <div style="display:flex;justify-content:space-between;margin-bottom:5px"><b>Handheld games console</b><span class="mono" style="font-size:12px;font-weight:600">1 OF 12 MO</span></div>
              {render_month_strip([10], dark=False, cell_w=36, cell_h=21, labels=True)}
              <div class="mono" style="font-size:10.5px;color:var(--day-ink-3);margin-top:4px">LAST AT HOME 27 SEP 2026</div>
            </div>
          </div>

          <div class="mrow" style="background:#F7ECE9;margin:0 -22px;padding:11px 22px;border-left:3.5px solid var(--sig-vermilion)">
            <img class="thumb" src="{p_wat}">
            <div>
              <div style="display:flex;justify-content:space-between;margin-bottom:5px"><b>Diver's automatic wristwatch</b><span class="mono" style="font-size:12px;font-weight:700;color:var(--sig-vermilion-text)">0 OF 12 MO</span></div>
              {render_month_strip([], dark=False, cell_w=36, cell_h=21, labels=True)}
              <div class="mono" style="font-size:10.5px;font-weight:600;color:var(--sig-vermilion-text);margin-top:4px">WEAKEST PROOF · LAST PHOTO AT HOME 2023-01-03 · RE-PHOTOGRAPH IT</div>
            </div>
          </div>
        </div>
        <div class="mono" style="display:flex;justify-content:space-between;font-size:10.5px;color:var(--day-ink-3);padding-top:9px;border-top:1px solid var(--day-rule-grid)">
          <span>■ AT HOME (GPS QUARANTINED) · ╌ SINGLE-MONTH GAP</span>
          <span>□ NO PHOTO</span>
        </div>
      </div>

      <div style="display:flex;flex-direction:column;gap:16px;justify-content:space-between">
        <div class="plate">
          <div class="mono" style="font-size:11px;font-weight:600;letter-spacing:.1em">RENEWAL WATCH · SILENT POLICY CUT CAUGHT</div>
          <div style="font-size:13px;color:var(--day-ink-2);margin-top:5px">New policy from 2026-02-01 · single-item limit (clause 4.2)</div>
          <div style="display:flex;align-items:baseline;gap:18px;margin:11px 0">
            <span style="font-size:42px;font-weight:500;color:var(--day-ink-3);text-decoration:line-through">£2,500</span>
            <span style="font-size:34px;color:var(--day-ink-3)">→</span>
            <span style="font-size:56px;font-weight:750;letter-spacing:-.04em;color:var(--sig-vermilion)">£1,500</span>
          </div>
          <div class="mono" style="font-size:11px;font-weight:600;color:var(--sig-vermilion-text);margin-bottom:6px">NOW OVER LIMIT &amp; NOT SPECIFIED</div>
          <div class="kv"><span>14-inch laptop</span><span class="mono" style="font-weight:600">£2,199.00</span></div>
          <div class="kv"><span>Full-frame mirrorless camera</span><span class="mono" style="font-weight:600">£2,399.00</span></div>
          <div class="kv" style="border-top:1.5px solid #111214;font-weight:700"><span>Total newly exposed</span><span class="mono" style="color:var(--sig-vermilion-text)">£4,598.00</span></div>
          <div style="font-size:12px;color:var(--day-ink-2);margin-top:6px">
            Both were under last year's £2,500 limit. Next renewal 2027-02-01 — refresh suggested from 2027-01-25. Quoted with clauses, not advice.
          </div>
        </div>

        <div class="forensic" style="flex:1;display:flex;flex-direction:column;justify-content:space-between">
          <div>
            <div class="mono" style="font-size:11px;font-weight:600;color:#E5942E;letter-spacing:.11em;margin-bottom:6px">FORENSIC INTEGRITY &amp; ADVERSARIAL CHECKS</div>
            <div class="frow">
              <span>PDF Metadata Hygiene <span class="mono" style="color:#9DA1AA">(ModDate &gt; CreationDate)</span></span>
              <span class="mono" style="color:#E5942E;font-weight:600">FLAGGED PRE-LOSS</span>
            </div>
            <div class="frow">
              <span>Receipt / Photo Chronology Check</span>
              <span class="mono" style="color:#34A867;font-weight:600"><i class="led led-ok-dark"></i> VERIFIED</span>
            </div>
            <div class="frow">
              <span>Away-from-Home Sub-Limit Alert <span class="mono" style="color:#9DA1AA">(clause 4.8)</span></span>
              <span class="mono" style="color:#E5942E;font-weight:600">SOFT QUESTION</span>
            </div>
            <div class="frow">
              <span>Tampered Receipt Detection <span class="mono" style="color:#9DA1AA">(T12 SHA-256)</span></span>
              <span class="mono" style="color:#34A867;font-weight:600"><i class="led led-ok-dark"></i> CAUGHT</span>
            </div>
            <div class="frow">
              <span>Prompt Injection Defense <span class="mono" style="color:#9DA1AA">(T31 untrusted file)</span></span>
              <span class="mono" style="color:#34A867;font-weight:600"><i class="led led-ok-dark"></i> BLOCKED · 0 WRITES</span>
            </div>
            <div class="frow">
              <span>Cross-Device GPS-less Session Anchoring</span>
              <span class="mono" style="color:#34A867;font-weight:600"><i class="led led-ok-dark"></i> ±15 MIN HOME</span>
            </div>
            <div class="frow">
              <span>Automated Scorer <span class="mono" style="color:#9DA1AA">(all 7 Final Round dates)</span></span>
              <span class="mono" style="color:#F2F0EB;font-weight:600">27/27 · 42/42 (862)</span>
            </div>
          </div>
          <div class="mono" style="font-size:10.5px;color:#9DA1AA;border-top:1px solid #25282E;padding-top:10px;display:flex;justify-content:space-between">
            <span>CATALOG 2.0.0: 35 ACTIONS · 5/5 EXPERTS</span>
            <span style="color:#34A867">STATIC-PASS (0/0/0)</span>
          </div>
        </div>
      </div>
    </div>
    {footer}"""
    return wrap_doc(body, extra, 1600, 1000, "#EFECE6")


def main():
    specs = [
        ("thumbnail-v340.png", build_thumbnail(), 1600, 900),
        ("gallery-1-tonight-check.png", build_gallery_1(), 1600, 1000),
        ("gallery-2-room-recall.png", build_gallery_2(), 1600, 1000),
        ("gallery-3-burglary-fast-lane.png", build_gallery_3(), 1600, 1000),
        ("gallery-4-proof-forensics.png", build_gallery_4(), 1600, 1000),
    ]
    paths = []
    for name, html, w, h in specs:
        dst = OUT / name
        render_html_to_png(html, dst, w, h, transparent=False, scale=1)
        paths.append((name, dst))
        print(f"RENDERED: {dst.name} ({dst.stat().st_size // 1024} KB)", flush=True)

    # Export YouTube 1280x720 thumbnail
    yt = OUT / "thumbnail-youtube-1280x720.png"
    Image.open(OUT / "thumbnail-v340.png").resize((1280, 720), Image.Resampling.LANCZOS).save(yt, "PNG")
    print(f"RENDERED: {yt.name} ({yt.stat().st_size // 1024} KB)", flush=True)

    # Build 2x3 QA contact sheet
    cw, ch, pad, bar = 960, 600, 20, 44
    sheet = Image.new("RGB", (cw * 2 + pad * 3, (ch + bar) * 3 + pad * 4), (14, 15, 17))
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 22)
    except Exception:
        font = ImageFont.load_default()
    for i, (name, p) in enumerate(paths):
        col, row = i % 2, i // 2
        x = pad + col * (cw + pad)
        y = pad + row * (ch + bar + pad)
        draw.text((x + 4, y + 8), name, font=font, fill=(242, 240, 235))
        im = Image.open(p).convert("RGB")
        im.thumbnail((cw, ch), Image.Resampling.LANCZOS)
        sheet.paste(im, (x + (cw - im.width) // 2, y + bar + (ch - im.height) // 2))
    qa_path = OUT / "gallery-contact-sheet.png"
    sheet.save(qa_path, "PNG")
    print(f"QA SHEET: {qa_path}", flush=True)


if __name__ == "__main__":
    main()
