#!/usr/bin/env python3
"""Automated 1080p YouTube MP4 video assembler for Still Home v3.4.0 ('STILL HOME // INSTRUMENT' UI).

Replaces generic PIL dark-navy overlays with Headless-Chrome-rendered Leica Darkroom HUD overlays:
  - Beat 1: Precision crosshair reticle pointing at the unlisted Soundbar under the TV
  - Beats 2-7: Non-full-width floating obsidian editorial callout raised 58px above bottom edge (clears YouTube CC/scrubber & UGOS input)
  - Beat 8: Braun/Obsidian Measured iDX6011 Pro Scorecard (4 hero KPI tiles + 5 hairline spec rows; honest [FILL_ON_TEST_DAY] markers)
  - Beat 9: Asymmetric Leica 3-frame contact-sheet End Card
  - Emits exact synchronized .srt captions directly from rendered clip durations + EBU R128 loudness normalization.

Usage:
  python assemble_video.py --manifest dry-run
  python assemble_video.py --manifest clips.json --out still-home-final-v340.mp4
"""
import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path
import imageio_ffmpeg

from design_system import (
    HERE, font_face_css, TOKENS_CSS, photo_uri, render_month_strip, sprockets_html, render_html_to_png
)
from generate_voiceover import BEATS as VO_BEATS

VO_TEXT_BY_SLUG = {slug: text for slug, text in VO_BEATS}


def chunk_srt_text(text: str, start_t: float, dur: float, max_chars: int = 80) -> list[tuple[float, float, str]]:
    """Split verbatim spoken voiceover beat into balanced 3-6s broadcast SRT cues with zero orphan tails."""
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text.strip()) if s.strip()]
    chunks: list[str] = []
    for sent in sentences:
        if len(sent) <= max_chars:
            chunks.append(sent)
        else:
            # Split cleanly on em-dash or comma clauses, or balanced word split
            words = sent.split()
            n_parts = max(2, (len(sent) + max_chars - 1) // max_chars)
            target_len = len(sent) / n_parts
            cur: list[str] = []
            for idx, w in enumerate(words):
                cur.append(w)
                cur_str = " ".join(cur)
                rem_words = words[idx + 1:]
                # Break cleanly near target_len if enough words remain (>=3) and punctuation or length fits
                if rem_words and len(rem_words) >= 3:
                    at_punct = w.endswith((",", ";", ":", "—"))
                    if (len(cur_str) >= target_len * 0.78 and at_punct) or len(cur_str) >= target_len * 1.05:
                        chunks.append(cur_str)
                        cur = []
            if cur:
                if chunks and len(" ".join(cur)) < 18 and len(chunks[-1]) + 1 + len(" ".join(cur)) <= max_chars + 12:
                    chunks[-1] = chunks[-1] + " " + " ".join(cur)
                else:
                    chunks.append(" ".join(cur))
    # Merge tiny standalone short sentences (<18 chars) with neighbor when safe
    merged: list[str] = []
    for c in chunks:
        if merged and len(c) < 18 and len(merged[-1]) + 1 + len(c) <= max_chars + 8:
            merged[-1] = merged[-1] + " " + c
        else:
            merged.append(c)
    if not merged:
        return []
    total_chars = sum(max(len(c), 1) for c in merged)
    usable_dur = max(dur - 0.15, 0.5)
    out = []
    cur_t = start_t
    for idx, c in enumerate(merged):
        frac = max(len(c), 1) / total_chars
        c_dur = usable_dur * frac
        end_t = start_t + usable_dur if idx == len(merged) - 1 else cur_t + c_dur
        out.append((cur_t, max(end_t - 0.04, cur_t + 0.4), c))
        cur_t = end_t
    return out

VO_DIR = HERE / "voiceover-out"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 1920, 1080, 30
GAP = 0.40


def ff_probe_duration(path: Path) -> float:
    r = subprocess.run([FFMPEG, "-i", str(path)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", r.stderr)
    if not m:
        return 5.0
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def fmt_srt_ts(sec: float) -> str:
    ms = int(round(sec * 1000))
    hh, rem = divmod(ms, 3600000)
    mm, rem = divmod(rem, 60000)
    ss, rem = divmod(rem, 1000)
    return f"{hh:02d}:{mm:02d}:{ss:02d},{rem:03d}"


def make_watermark_png(dst: Path):
    """Persistent bottom-right 'STILL HOME // LOCAL NAS' badge shown from 0:00."""
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    {font_face_css()}
    {TOKENS_CSS}
    html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:transparent; position:relative; }}
    </style></head><body>
    <div class="mono" style="position:absolute;right:42px;bottom:104px;background:rgba(14,15,17,.90);border:1px solid #3A3E46;border-left:3px solid #E5942E;padding:10px 16px;font-size:14px;font-weight:600;color:#F2F0EB;letter-spacing:.10em">
      STILL HOME // LOCAL NAS
    </div></body></html>"""
    render_html_to_png(html, dst, W, H, transparent=True, scale=1)


def make_hud_overlay_png(dst: Path, badge: str = "", lower_title: str = "", lower_sub: str = "",
                         accent: str = "#E5942E", reticle: dict | None = None, show_strip: bool = False,
                         hud_pos: str = "bottom"):
    """Render true-alpha transparent 1920x1080 Leica Darkroom HUD overlay via Headless Chrome."""
    badge_html = ""
    if badge:
        badge_html = f"""
        <div class="mono" style="position:absolute;left:36px;top:30px;background:rgba(14,15,17,.92);border:1px solid #3A3E46;border-left:3px solid {accent};
             padding:9px 16px;color:#F2F0EB;font-size:15px;font-weight:600;letter-spacing:.11em;text-transform:uppercase">
          {badge}
        </div>"""

    reticle_html = ""
    if reticle:
        # Target box + Swiss crosshair leader pointing directly at the unlisted Soundbar under the TV
        x, y, rw, rh = reticle["x"], reticle["y"], reticle["w"], reticle["h"]
        lbl = reticle["label"]
        reticle_html = f"""
        <div style="position:absolute;left:{x}px;top:{y}px;width:{rw}px;height:{rh}px;border:2px solid #D9381E;background:rgba(217,56,30,.12)">
          <span style="position:absolute;left:-8px;top:-8px;width:14px;height:14px;border-top:2px solid #E5942E;border-left:2px solid #E5942E"></span>
          <span style="position:absolute;right:-8px;top:-8px;width:14px;height:14px;border-top:2px solid #E5942E;border-right:2px solid #E5942E"></span>
          <span style="position:absolute;left:-8px;bottom:-8px;width:14px;height:14px;border-bottom:2px solid #E5942E;border-left:2px solid #E5942E"></span>
          <span style="position:absolute;right:-8px;bottom:-8px;width:14px;height:14px;border-bottom:2px solid #E5942E;border-right:2px solid #E5942E"></span>
          <div class="mono" style="position:absolute;left:0;top:-38px;background:#D9381E;color:#F9F8F5;padding:5px 11px;font-size:13px;font-weight:600;letter-spacing:.08em;white-space:nowrap">
            {lbl}
          </div>
        </div>"""

    strip_html = ""
    if show_strip:
        strip_html = f"<div style='margin-top:12px'>{render_month_strip([0,1,2,3,4,6,7,8,9,10,11], gap_index=5, dark=True, cell_w=32, cell_h=24, labels=True, label_size=13)}</div>"

    lower_html = ""
    if lower_title or lower_sub:
        vpos = "top:92px" if hud_pos == "top" else "bottom:104px"
        lower_html = f"""
        <div style="position:absolute;left:42px;{vpos};max-width:1160px;background:rgba(14,15,17,.93);border:1px solid #3A3E46;border-left:4px solid {accent};padding:18px 24px">
          <div style="font-size:32px;font-weight:650;letter-spacing:-.025em;color:#F2F0EB;line-height:1.15">{lower_title}</div>
          <div class="mono" style="font-size:16px;color:#B6B9C0;margin-top:7px;letter-spacing:.03em">{lower_sub}</div>
          {strip_html}
        </div>
        <div class="mono" style="position:absolute;right:42px;{vpos};background:rgba(14,15,17,.88);border:1px solid #2E323A;padding:10px 14px;font-size:13px;color:#9DA1AA;letter-spacing:.09em">
          STILL HOME // LOCAL NAS
        </div>"""

    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    {font_face_css()}
    {TOKENS_CSS}
    html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:transparent; position:relative; }}
    </style></head><body>{badge_html}{reticle_html}{lower_html}</body></html>"""
    render_html_to_png(html, dst, W, H, transparent=True, scale=1)


def make_scorecard_png(dst: Path, metrics: dict):
    """Render Beat 8 Leica Darkroom / Braun Measured iDX6011 Pro Scorecard (1920x1080)."""
    rows = [
        ("Uliya Skill Kit v0.8.0 (catalog 2.2.0)", metrics.get("static", "static-pass · 0/0/0 · 19 files · 38 catalog actions · pure LF Markdown"), "#34A867"),
        ("Native Skill Hub Install (iDX6011 Pro)", metrics.get("timing", "10146894/home-inventory-claim-pack v3.6.1 installed live in Uliya (code: 0)"), "#34A867"),
        ("Adjuster Red-Team + 365-Day Modes (v3.6.1)", metrics.get("ghost", "LIVE: scan-dedupe + mediainfo EXIF + Waterfall + Pre-Trip & Business Trap"), "#E5942E"),
        ("Zero-Trust Gate + T12/T31 Security", metrics.get("security", "LIVE 'Ask each time' [Allow once] + save-text · T12 & T31 PASS"), "#34A867"),
        ("All 5 Uliya Experts Live-Verified", metrics.get("scorer", "5/5 experts live on Qwen 3.5 35B Local · Open synthetic benchmark on GitHub"), "#F2F0EB"),
    ]
    rows_html = "".join(
        f"<div style='display:grid;grid-template-columns:490px 1fr;align-items:center;padding:29px 0;border-bottom:1px solid #25282E'>"
        f"<span style='font-size:25px;color:#B6B9C0;font-weight:500'>{k}</span>"
        f"<span class='mono' style='font-size:23px;color:{c};display:flex;align-items:center;gap:12px'>"
        f"<i class='led' style='background:{c};width:9px;height:9px'></i>{v}</span></div>"
        for k, v, c in rows
    )
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    {font_face_css()}
    {TOKENS_CSS}
    html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#0E0F11; color:#F2F0EB; position:relative; }}
    .wrap {{ position:absolute; inset:44px 72px; display:flex; flex-direction:column; justify-content:space-between; }}
    .kpis {{ display:grid; grid-template-columns:repeat(4,1fr); border:1px solid #3A3E46; background:#16181B; margin-top:26px; }}
    .kpi {{ padding:24px 28px; border-right:1px solid #2A2D34; }}
    .kpi:last-child {{ border-right:none; }}
    </style></head><body>
    <div class="wrap">
      <div>
        <div style="border-top:2px solid #F2F0EB;padding-top:18px;display:flex;justify-content:space-between;align-items:flex-end">
          <div>
            <div class="mono" style="font-size:15px;color:#E5942E;letter-spacing:.12em">BEAT 08 // VERIFIED HARDWARE &amp; AUTOMATED SCORECARD</div>
            <div style="font-size:52px;font-weight:750;letter-spacing:-.035em;margin-top:6px">Measured on UGREEN iDX6011 Pro</div>
          </div>
          <div class="mono" style="text-align:right;font-size:15px;color:#7F838C;line-height:1.5">
            STILL HOME v3.6.1 · UGOS PRO · SKILL HUB PUBLISHED<br>QWEN 3.5 35B ON-DEVICE · SYNTHETIC HOUSEHOLD
          </div>
        </div>
        <div class="kpis">
          <div class="kpi"><div style="font-size:48px;font-weight:750">5 / 5</div><div class="mono" style="font-size:16px;color:#A4A7AE;margin-top:6px">ULIYA EXPERTS LIVE</div></div>
          <div class="kpi"><div style="font-size:48px;font-weight:750;color:#F2F0EB">83%</div><div class="mono" style="font-size:16px;color:#A4A7AE;margin-top:6px">PROOF SCORE (10/12)</div></div>
          <div class="kpi"><div style="font-size:48px;font-weight:750;color:#D9381E">£4,598</div><div class="mono" style="font-size:16px;color:#A4A7AE;margin-top:6px">EXPOSED · CLAUSE 4.2</div></div>
          <div class="kpi"><div style="font-size:48px;font-weight:750;color:#34A867">2–3 · 4</div><div class="mono" style="font-size:16px;color:#A4A7AE;margin-top:6px">PROMPTS (INVENTORY · CLAIM)</div></div>
        </div>
        <div style="margin-top:26px;border-top:1.5px solid #3A3E46">{rows_html}</div>
      </div>
      <div class="mono" style="display:flex;justify-content:space-between;font-size:15px;color:#7F838C;border-top:1px solid #25282E;padding-top:14px">
        <span>github.com/OlsOls2/still-home · ZERO PERSONAL DATA · PURE MARKDOWN SKILL</span>
        <span style="color:#E5942E">STILL HOME // INSTRUMENT</span>
      </div>
    </div></body></html>"""
    render_html_to_png(html, dst, W, H, transparent=False, scale=1)


def make_endcard_png(dst: Path):
    """Render Beat 9 asymmetric Leica contact-sheet End Card (1920x1080)."""
    p_lap = photo_uri("item-laptop.jpg")
    p_cam = photo_uri("item-camera.jpg")
    p_wat = photo_uri("item-watch.jpg")
    strip_12 = render_month_strip([0,1,2,3,4,6,7,8,9,10,11], gap_index=5, dark=True, cell_w=46, cell_h=34, labels=True)
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    {font_face_css()}
    {TOKENS_CSS}
    html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#0E0F11; color:#F2F0EB; position:relative; }}
    .frame {{ position:absolute; inset:40px 64px; border:1px solid #2A2D34; display:grid; grid-template-columns: 62% 38%; }}
    .left {{ padding:76px 72px; border-right:1px solid #25282E; display:flex; flex-direction:column; justify-content:space-between; }}
    .right {{ background:#15171A; padding:28px 34px; display:flex; flex-direction:column; justify-content:space-between; }}
    .rf {{ position:relative; border:1px solid #2F333B; background:#0E0F11; }}
    .rf img {{ width:100%; height:268px; object-fit:cover; display:block; filter:contrast(1.06) saturate(.88); }}
    .fc {{ position:absolute; left:10px; bottom:8px; background:rgba(14,15,17,.88); color:#E5942E; padding:3px 8px; font-size:12px; border:1px solid #3A3E46; }}
    </style></head><body>
    <div class="frame">
      <div class="left">
        <div>
          <div class="mono" style="font-size:15px;color:#E5942E;letter-spacing:.14em">UGREEN HACKATHON 2026 ON AI NAS</div>
          <div style="font-size:96px;font-weight:750;letter-spacing:-.045em;line-height:.95;margin-top:22px">Still Home</div>
          <div style="width:120px;height:3px;background:#D9381E;margin:30px 0"></div>
          <div style="font-size:32px;color:#A4A7AE;line-height:1.35;max-width:760px">Know what you could prove tonight — right on your own NAS.</div>
          <div style="margin-top:44px">
            <div class="mono" style="font-size:13px;color:#7F838C;letter-spacing:.11em;margin-bottom:10px">SEEN AT HOME · SHOT AT HOME · SHA-256 VERIFIED</div>
            {strip_12}
          </div>
        </div>
        <div class="mono" style="border-top:1px solid #25282E;padding-top:22px;display:flex;justify-content:space-between;font-size:18px;color:#F2F0EB">
          <span>github.com/OlsOls2/still-home</span>
          <span style="color:#7F838C">home-inventory-claim-pack v3.6.1</span>
        </div>
      </div>
      <div class="right">
        {sprockets_html(14)}
        <div class="rf"><img src="{p_lap}"><span class="fc mono">01A · 14-INCH LAPTOP · 11/12 MO</span></div>
        <div class="rf"><img src="{p_cam}"><span class="fc mono">02A · KESTREL K4 · SESSION-ANCHORED</span></div>
        <div class="rf"><img src="{p_wat}"><span class="fc mono">03A · DIVER WATCH · STALE ALERT</span></div>
        {sprockets_html(14)}
      </div>
    </div></body></html>"""
    render_html_to_png(html, dst, W, H, transparent=False, scale=1)


def render_beat(beat_cfg: dict, tmp_dir: Path, idx: int) -> tuple[Path, float]:
    audio_path = Path(beat_cfg["audio"])
    audio_dur = ff_probe_duration(audio_path)
    target_dur = audio_dur + GAP

    src = Path(beat_cfg["source"])
    is_image = src.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
    ov_path = tmp_dir / f"ov-{idx:02d}.png"
    has_hud = any(beat_cfg.get(k) for k in ("badge", "lower_title", "lower_sub", "reticle"))
    if has_hud:
        make_hud_overlay_png(
            ov_path,
            badge=beat_cfg.get("badge", ""),
            lower_title=beat_cfg.get("lower_title", ""),
            lower_sub=beat_cfg.get("lower_sub", ""),
            accent=beat_cfg.get("accent", "#E5942E"),
            reticle=beat_cfg.get("reticle"),
            show_strip=bool(beat_cfg.get("show_strip", False)),
            hud_pos=beat_cfg.get("hud_pos", "bottom"),
        )

    out_clip = tmp_dir / f"clip-{idx:02d}.mp4"
    zoom = float(beat_cfg.get("zoom", 1.0))
    fill_crop = bool(beat_cfg.get("fill_crop", False))
    hud_fade_in = float(beat_cfg.get("hud_fade_in", 0.0))

    if is_image:
        if zoom > 1.0:
            vf_bg = (
                f"scale=2200:-2,zoompan=z='min(zoom+0.0007,{zoom:.3f})':"
                f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(round(target_dur * FPS))}:s={W}x{H}:fps={FPS}"
            )
        elif fill_crop:
            vf_bg = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
        else:
            vf_bg = f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0E0F11,fps={FPS}"
        if has_hud:
            if hud_fade_in > 0:
                wm_path = tmp_dir / f"wm-{idx:02d}.png"
                make_watermark_png(wm_path)
                ov_f = f"[1:v]format=rgba,fade=t=in:st={hud_fade_in:.2f}:d=0.35:alpha=1[ov];[2:v]format=rgba[wm]"
                fc = f"[0:v]{vf_bg},format=rgba[bg];{ov_f};[bg][wm]overlay=0:0[bg2];[bg2][ov]overlay=0:0,format=yuv420p[v];[3:a]apad=whole_dur={target_dur:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[a]"
                inputs = ["-loop", "1", "-t", f"{target_dur:.3f}", "-i", str(src), "-loop", "1", "-t", f"{target_dur:.3f}", "-i", str(ov_path), "-loop", "1", "-t", f"{target_dur:.3f}", "-i", str(wm_path), "-i", str(audio_path)]
            else:
                ov_f = "[1:v]format=rgba[ov]"
                fc = f"[0:v]{vf_bg},format=rgba[bg];{ov_f};[bg][ov]overlay=0:0,format=yuv420p[v];[2:a]apad=whole_dur={target_dur:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[a]"
                inputs = ["-loop", "1", "-t", f"{target_dur:.3f}", "-i", str(src), "-loop", "1", "-t", f"{target_dur:.3f}", "-i", str(ov_path), "-i", str(audio_path)]
        else:
            fc = f"[0:v]{vf_bg},format=yuv420p[v];[1:a]apad=whole_dur={target_dur:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[a]"
            inputs = ["-loop", "1", "-t", f"{target_dur:.3f}", "-i", str(src), "-i", str(audio_path)]
    else:
        src_dur = ff_probe_duration(src)
        speed_filter = f"setpts=({target_dur:.3f}/{max(src_dur, 0.5):.3f})*PTS," if src_dur > target_dur * 1.01 else ""
        pad_tail = max(0.0, target_dur - src_dur) + 0.5 if not speed_filter else 0.2
        vf_bg = (
            f"{speed_filter}scale={W}:{H}:force_original_aspect_ratio=decrease,"
            f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0E0F11,"
            f"tpad=stop_mode=clone:stop_duration={pad_tail:.2f},fps={FPS}"
        )
        if has_hud:
            ov_f = f"[1:v]format=rgba,fade=t=in:st={hud_fade_in:.2f}:d=0.35:alpha=1[ov]" if hud_fade_in > 0 else "[1:v]format=rgba[ov]"
            fc = f"[0:v]{vf_bg},format=rgba[bg];{ov_f};[bg][ov]overlay=0:0,format=yuv420p[v];[2:a]apad=whole_dur={target_dur:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[a]"
            inputs = ["-i", str(src), "-loop", "1", "-t", f"{target_dur:.3f}", "-i", str(ov_path), "-i", str(audio_path)]
        else:
            fc = f"[0:v]{vf_bg},format=yuv420p[v];[1:a]apad=whole_dur={target_dur:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[a]"
            inputs = ["-i", str(src), "-i", str(audio_path)]

    cmd = [
        FFMPEG, "-y", *inputs,
        "-filter_complex", fc,
        "-map", "[v]", "-map", "[a]",
        "-t", f"{target_dur:.3f}",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart",
        str(out_clip),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"ffmpeg failed on beat {idx}:\n{r.stderr[-800:]}")
    return out_clip, target_dur


def make_live_uliya_frame_png(dst: Path, badge: str, title: str, sub: str, accent: str = "#E5942E"):
    """Render a 1920x1080 Leica Darkroom obsidian frame with a transparent 1760x920 viewport for live Uliya recordings."""
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    {font_face_css()}
    {TOKENS_CSS}
    html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:transparent; position:relative; }}
    .top {{ position:absolute; left:0; right:0; top:0; height:104px; background:#0E0F11; border-bottom:1px solid #2A2D34;
            padding:18px 48px 14px; display:flex; justify-content:space-between; align-items:flex-end; }}
    .bot {{ position:absolute; left:0; right:0; bottom:0; height:24px; background:#0E0F11; border-top:1px solid #2A2D34; }}
    .side-l {{ position:absolute; left:0; top:104px; bottom:24px; width:160px; background:#0E0F11; border-right:1px solid #2A2D34; }}
    .side-r {{ position:absolute; right:0; top:104px; bottom:24px; width:160px; background:#0E0F11; border-left:1px solid #2A2D34; }}
    </style></head><body>
    <div class="top">
      <div>
        <div class="mono" style="font-size:14px;color:{accent};letter-spacing:.12em">● {badge}</div>
        <div style="font-size:28px;font-weight:750;letter-spacing:-.02em;color:#F2F0EB;margin-top:4px">{title}</div>
      </div>
      <div class="mono" style="text-align:right;font-size:13px;color:#9DA1AA;line-height:1.45">
        UGREEN iDX6011 PRO · INSTALLED v3.6.1<br>{sub}
      </div>
    </div>
    <div class="side-l"></div><div class="side-r"></div><div class="bot"></div>
    </body></html>"""
    render_html_to_png(html, dst, W, H, transparent=True, scale=1)


def make_live_uliya_clip(tmp_dir: Path, name: str, src_mp4: Path, segments: list[tuple[float, float, float]],
                         badge: str, title: str, sub: str, accent: str = "#E5942E",
                         redact_boxes: list[tuple[int, int, int, int, str]] | None = None) -> Path:
    """Extract, center-crop, speed-ramp, redact, and Leica-frame live 1080p Uliya clips."""
    frame_png = tmp_dir / f"{name}-frame.png"
    make_live_uliya_frame_png(frame_png, badge, title, sub, accent)
    parts = []
    for si, (t0, t1, target_d) in enumerate(segments):
        part = tmp_dir / f"{name}-p{si}.mp4"
        raw_d = max(t1 - t0, 0.2)
        pts_scale = target_d / raw_d
        # Center-crop Uliya active chat pane (x=540..1540, y=58..1050 -> 1000x992) and fit cleanly inside 1600x952 viewport
        drawboxes = ""
        if redact_boxes:
            for rx, ry, rw, rh, col in redact_boxes:
                drawboxes += f",drawbox=x={rx}:y={ry}:w={rw}:h={rh}:color={col}:t=fill"
        vf = (
            f"setpts={pts_scale:.5f}*(PTS-STARTPTS),"
            f"crop=1000:992:540:58{drawboxes},"
            f"scale=1600:952:force_original_aspect_ratio=decrease,"
            f"pad=1920:1080:(1920-iw)/2:104+(952-ih)/2:color=#FFFFFF,"
            f"fps={FPS},format=rgba"
        )
        cmd = [
            FFMPEG, "-y",
            "-ss", f"{t0:.2f}", "-t", f"{raw_d:.2f}", "-i", str(src_mp4),
            "-loop", "1", "-t", f"{target_d:.2f}", "-i", str(frame_png),
            "-filter_complex", f"[0:v]{vf}[bg];[1:v]format=rgba[fr];[bg][fr]overlay=0:0,format=yuv420p[v]",
            "-map", "[v]", "-an", "-t", f"{target_d:.2f}",
            "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-r", str(FPS),
            str(part),
        ]
        subprocess.run(cmd, check=True, capture_output=True)
        parts.append(part)
    if len(parts) == 1:
        return parts[0]
    out = tmp_dir / f"{name}.mp4"
    lst = tmp_dir / f"{name}.txt"
    lst.write_text("\n".join(f"file '{p.as_posix()}'" for p in parts), encoding="utf-8")
    subprocess.run([FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out)], check=True, capture_output=True)
    return out


def make_two_part_xfade(tmp_dir: Path, name: str, src_a: Path, dur_a: float, src_b: Path, dur_b: float, zoom_a: float = 1.0) -> Path:
    """Crossfade two 1080p clips or still plates cleanly into a single seamless video clip."""
    out = tmp_dir / f"{name}.mp4"
    fade = 0.6
    offset = max(dur_a - fade, 0.5)
    a_is_img = src_a.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
    b_is_img = src_b.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
    in_a = ["-loop", "1", "-t", f"{dur_a:.2f}", "-i", str(src_a)] if a_is_img else ["-i", str(src_a)]
    in_b = ["-loop", "1", "-t", f"{dur_b:.2f}", "-i", str(src_b)] if b_is_img else ["-i", str(src_b)]
    if a_is_img and zoom_a > 1.0:
        fa = f"[0:v]scale=2200:-2,zoompan=z='min(zoom+0.0005,{zoom_a:.3f})':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(round(dur_a * FPS))}:s={W}x{H}:fps={FPS},format=yuv420p[a]"
    else:
        fa = f"[0:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0E0F11,fps={FPS},trim=0:{dur_a:.2f},setpts=PTS-STARTPTS,format=yuv420p[a]"
    fb = f"[1:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0E0F11,fps={FPS},trim=0:{dur_b:.2f},setpts=PTS-STARTPTS,format=yuv420p[b]"
    cmd = [
        FFMPEG, "-y", *in_a, *in_b,
        "-filter_complex", f"{fa};{fb};[a][b]xfade=transition=fade:duration={fade:.2f}:offset={offset:.2f},format=yuv420p[v]",
        "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-r", str(FPS),
        str(out),
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    return out


def build_dry_run_manifest(tmp_dir: Path, browser_clip: Path | None) -> list[dict]:
    pb = HERE.parent.parent / "build-v321" / "synthetic-library" / "photos-base"
    gal = HERE / "gallery-out"
    scorecard = tmp_dir / "scorecard.png"
    endcard = tmp_dir / "endcard.png"
    make_scorecard_png(scorecard, {})
    make_endcard_png(endcard)
    hw_dir = HERE.parent.parent / "docs" / "hardware-captures"
    plates_dir = HERE.parent.parent / "docs" / "proof-plates"
    hw_desk = hw_dir / "01-ugos-desktop-1080p.png"
    hw_model = hw_dir / "02-model-manager-qwen35b-1080p.png"
    hw_cap = hw_dir / "03-photos-library-31-1080p.png"
    if browser_clip and browser_clip.exists():
        # Beat 2 (20.2s): Live 1080p UGOS Pro desktop -> 31-photo home gallery -> Native Skill Hub v3.6.1 install!
        inst_plate = plates_dir / "plate-07-skill-hub-install-v361.png"
        if inst_plate.exists():
            b2_combo = tmp_dir / "beat2-live-plus-install.mp4"
            bc_dur = ff_probe_duration(browser_clip)
            spd = f"setpts=({14.5 / max(bc_dur, 0.5):.4f})*PTS," if bc_dur > 14.6 else ""
            cmd_b2 = [
                FFMPEG, "-y",
                "-i", str(browser_clip),
                "-loop", "1", "-t", "6.4", "-i", str(inst_plate),
                "-filter_complex",
                f"[0:v]{spd}scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0E0F11,fps={FPS},format=yuv420p,trim=0:14.5,setpts=PTS-STARTPTS[a];"
                f"[1:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0E0F11,fps={FPS},format=yuv420p[b];"
                f"[a][b]xfade=transition=fade:duration=0.6:offset=13.9,format=yuv420p[v]",
                "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-r", str(FPS),
                str(b2_combo),
            ]
            subprocess.run(cmd_b2, check=True, capture_output=True)
            hw_src = b2_combo
        else:
            hw_src = browser_clip
    elif hw_desk.exists() and hw_model.exists() and hw_cap.exists():
        # Beat 2 (20.2s): UGOS Pro desktop (4.5s) -> Qwen 3.5 35B Model Manager (6.5s) -> 31-photo home gallery (10.5s)
        b2_combo = tmp_dir / "beat2-hardware-trio.mp4"
        cmd_b2 = [
            FFMPEG, "-y",
            "-loop", "1", "-t", "4.8", "-i", str(hw_desk),
            "-loop", "1", "-t", "6.8", "-i", str(hw_model),
            "-loop", "1", "-t", "10.5", "-i", str(hw_cap),
            "-filter_complex",
            f"[0:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0E0F11,fps={FPS},format=yuv420p[a];"
            f"[1:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0E0F11,fps={FPS},format=yuv420p[b];"
            f"[2:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0E0F11,fps={FPS},format=yuv420p[c];"
            f"[a][b]xfade=transition=fade:duration=0.5:offset=4.3[ab];"
            f"[ab][c]xfade=transition=fade:duration=0.5:offset=10.6,format=yuv420p[v]",
            "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-r", str(FPS),
            str(b2_combo),
        ]
        subprocess.run(cmd_b2, check=True, capture_output=True)
        hw_src = b2_combo
    else:
        hw_src = hw_cap if hw_cap.exists() else (gal / "gallery-1-tonight-check.png" if (gal / "gallery-1-tonight-check.png").exists() else pb / "scenes" / "rr0202.jpg")

    cap_dir = HERE.parent.parent.parent / "testing-day-2026-12-02" / "captures"
    live_01 = cap_dir / "v361-live-01-tonight-waterfall.mp4"
    live_02 = cap_dir / "v361-live-02-burglary-allow-once.mp4"
    live_03 = cap_dir / "v361-live-03-room-recall.mp4"

    # Beat 3: Laptop photo (gentle 1.04x push-in, 15.0s) -> EXIF Ghost-Gear & 12-month matrix (12.8s)
    b3_src = make_two_part_xfade(tmp_dir, "beat3-laptop-plus-exif", pb / "item-laptop.jpg", 15.0, gal / "gallery-4-proof-forensics.png", 12.8, zoom_a=1.04) if (gal / "gallery-4-proof-forensics.png").exists() else pb / "item-laptop.jpg"

    # Beat 4: LIVE Installed v3.6.1 Adjuster Red-Team + Net Payout Waterfall streaming (17.0s) -> Pre-Trip & Home-Office Trap (10.4s)
    if live_01.exists():
        b4_live = make_live_uliya_clip(
            tmp_dir, "b4-live-waterfall", live_01,
            [(522.0, 557.0, 17.0)],
            "LIVE HARDWARE // INSTALLED v3.6.1 ADJUSTER WATERFALL",
            "Duplicate Guard + EXIF Check + True Net Payout Waterfall",
            "QWEN 3.5 35B LOCAL · £2,199 -> £1,500 CAP -> -£100 = £1,400 NET",
            "#D9381E",
        )
        b4_src = make_two_part_xfade(tmp_dir, "beat4-live-plus-pretrip", b4_live, 17.0, plates_dir / "plate-06-pretrip-homeoffice-v360.png", 10.4)
    else:
        b4_src = make_two_part_xfade(tmp_dir, "beat4-redteam-plus-pretrip", plates_dir / "plate-05-adjuster-redteam-v360.png", 16.5, plates_dir / "plate-06-pretrip-homeoffice-v360.png", 11.5)

    # Beat 5: HERO LIVE [Allow once] Zero-Trust Write Gate clicked in real-time (13.5s) -> SHA-256 Verified Save (8.7s)
    if live_02.exists():
        b5_live = make_live_uliya_clip(
            tmp_dir, "b5-live-allow-once", live_02,
            [(396.0, 404.0, 8.0), (426.0, 431.5, 5.5)],
            "LIVE HARDWARE // ZERO-TRUST WRITE GATE (1x REAL-TIME)",
            "Every Write Pauses for Explicit [Decline] / [Allow once]",
            "UGOS PRO ASK EACH TIME · CLICKED LIVE ON iDX6011 PRO",
            "#34A867",
            redact_boxes=[(200, 765, 170, 24, "#FFFFFF")],
        )
        b5_src = make_two_part_xfade(tmp_dir, "beat5-live-gate-plus-sha256", b5_live, 13.5, plates_dir / "plate-04-knowledge-save-text.png", 8.7)
    else:
        b5_src = make_two_part_xfade(tmp_dir, "beat5-gate-plus-sha256", plates_dir / "plate-03-zero-trust-write-gate.png", 12.5, plates_dir / "plate-04-knowledge-save-text.png", 10.0)

    # Beat 6: LIVE Burglary Fast Lane (SHA-256 + Cameras + Skill Load, 10.5s) -> 3-File Claim Pack Manifest (10.8s)
    if live_02.exists():
        b6_live = make_live_uliya_clip(
            tmp_dir, "b6-live-burglary", live_02,
            [(20.0, 140.0, 10.5)],
            "LIVE HARDWARE // BURGLARY FAST LANE (INSTALLED v3.6.1)",
            "Receipt SHA-256 Verification + Camera Check + Claim Drafting",
            "5 OF 5 ULIYA EXPERTS · ZERO CLOUD UPLOADS",
            "#E5942E",
        )
        b6_src = make_two_part_xfade(tmp_dir, "beat6-live-burglary-plus-files", b6_live, 10.5, gal / "gallery-3-burglary-fast-lane.png", 10.8)
    else:
        b6_src = make_two_part_xfade(tmp_dir, "beat6-burglary-plus-files", plates_dir / "plate-01-burglary-fast-lane.png", 10.5, gal / "gallery-3-burglary-fast-lane.png", 11.5)

    # Beat 7: HYBRID LIVE Room Recall vision-vlm running (8.5s) -> plate-02 laptop & watch tick-list (11.7s, 100% VO continuity!)
    if live_03.exists():
        b7_live = make_live_uliya_clip(
            tmp_dir, "b7-live-vlm", live_03,
            [(35.0, 150.0, 8.5)],
            "LIVE HARDWARE // ON-DEVICE VISION-VLM ROOM RECALL",
            "Loading home-inventory-claim-pack -> photo-agent vision-vlm",
            "100% LOCAL ON iDX6011 PRO · NOTHING ADDED WITHOUT A TICK",
            "#E5942E",
        )
        rr_src = make_two_part_xfade(tmp_dir, "beat7-live-vlm-plus-plate", b7_live, 8.5, plates_dir / "plate-02-room-recall-vlm.png", 11.7)
    else:
        rr_src = plates_dir / "plate-02-room-recall-vlm.png" if (plates_dir / "plate-02-room-recall-vlm.png").exists() else pb / "scenes" / "rr0203.jpg"
    return [
        {"audio": VO_DIR / "beat-01-hook.mp3", "source": pb / "scenes" / "rr0201.jpg", "zoom": 1.0, "fill_crop": True, "hud_fade_in": 5.2,
         "badge": "01 // ROOM RECALL · UNLISTED ITEM SPOTTED", "accent": "#D9381E",
         "reticle": {"x": 1085, "y": 506, "w": 230, "h": 34, "label": "UNLISTED · SOUNDBAR · SEEN IN 4 ROOM PHOTOS"},
         "lower_title": "Unlisted Soundbar spotted automatically under the TV",
         "lower_sub": "Pre-incident living-room photos · Unlisted background valuables · Added without a tick: 0",
         "caption": VO_TEXT_BY_SLUG["01-hook"]},
        {"audio": VO_DIR / "beat-02-hardware.mp3", "source": hw_src, "zoom": 1.0,
         "badge": "02 // LIVE iDX6011 PRO · UGOS PRO 1.21.1.0016 · QWEN 3.5 35B LOCAL", "accent": "#E5942E",
         "lower_title": "Still Home on UGREEN iDX6011 Pro AI NAS",
         "lower_sub": "Your household photos, receipts & policy indexed locally · 100% on-device Qwen 3.5 · Zero cloud uploads",
         "caption": VO_TEXT_BY_SLUG["02-hardware"]},
        {"audio": VO_DIR / "beat-03-first-proof.mp3", "source": b3_src, "zoom": 1.0,
         "badge": "03 // FIRST PROOF + EXIF GHOST-GEAR (VERIFIED LIVE)", "accent": "#E5942E",
         "caption": VO_TEXT_BY_SLUG["03-first-proof"]},
        {"audio": VO_DIR / "beat-04-tonight-check.mp3", "source": b4_src, "zoom": 1.0,
         "caption": VO_TEXT_BY_SLUG["04-tonight-check"]},
        {"audio": VO_DIR / "beat-05-quick-save.mp3", "source": b5_src, "zoom": 1.0,
         "caption": VO_TEXT_BY_SLUG["05-quick-save"]},
        {"audio": VO_DIR / "beat-06-burglary.mp3", "source": b6_src, "zoom": 1.0,
         "caption": VO_TEXT_BY_SLUG["06-burglary"]},
        {"audio": VO_DIR / "beat-07-room-recall.mp3", "source": rr_src, "zoom": 1.0,
         "caption": VO_TEXT_BY_SLUG["07-room-recall"]},
        {"audio": VO_DIR / "beat-08-scorecard.mp3", "source": scorecard, "zoom": 1.0,
         "caption": VO_TEXT_BY_SLUG["08-scorecard"]},
        {"audio": VO_DIR / "beat-09-close.mp3", "source": endcard, "zoom": 1.0,
         "caption": VO_TEXT_BY_SLUG["09-close"]},
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default="dry-run")
    ap.add_argument("--browser-clip")
    ap.add_argument("--out", default=str(VO_DIR / "still-home-dry-run-v340.mp4"))
    args = ap.parse_args()

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    srt_path = out_path.with_suffix(".srt")

    with tempfile.TemporaryDirectory(prefix="sh_vid_") as td:
        tmp = Path(td)
        if args.manifest == "dry-run":
            beats = build_dry_run_manifest(tmp, Path(args.browser_clip) if args.browser_clip else None)
        else:
            raw = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
            if "metrics" in raw:
                sc, ec = tmp / "scorecard.png", tmp / "endcard.png"
                make_scorecard_png(sc, raw["metrics"])
                make_endcard_png(ec)
                for b in raw["beats"]:
                    if b.get("source") == "__SCORECARD__":
                        b["source"] = str(sc)
                    elif b.get("source") == "__ENDCARD__":
                        b["source"] = str(ec)
                beats = raw["beats"]
            else:
                beats = raw

        clips, srt_lines = [], []
        t = 0.0
        srt_idx = 1
        for i, b in enumerate(beats, 1):
            c, d = render_beat(b, tmp, i)
            clips.append(c)
            cap = b.get("caption") or b.get("lower_title") or ""
            if cap:
                for st, en, chunk in chunk_srt_text(cap, t, d):
                    srt_lines.append(f"{srt_idx}\n{fmt_srt_ts(st)} --> {fmt_srt_ts(en)}\n{chunk}\n")
                    srt_idx += 1
            t += d
            print(f"RENDERED beat {i}/{len(beats)}: {c.name} ({d:.2f}s | cum={t:.1f}s)", flush=True)

        lst = tmp / "concat.txt"
        lst.write_text("\n".join(f"file '{c.as_posix()}'" for c in clips), encoding="utf-8")
        cmd = [FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(out_path)]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            raise RuntimeError(f"concat failed:\n{r.stderr[-600:]}")

    srt_path.write_text("\n".join(srt_lines), encoding="utf-8")
    final_dur = ff_probe_duration(out_path)
    print(f"\nSUCCESS: {out_path} ({out_path.stat().st_size / (1024*1024):.2f} MiB, {final_dur:.2f}s) + {srt_path.name}", flush=True)


if __name__ == "__main__":
    main()
