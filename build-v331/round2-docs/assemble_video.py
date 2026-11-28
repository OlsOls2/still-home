#!/usr/bin/env python3
"""Automated 1080p YouTube MP4 video assembler for Still Home v3.3.1.

Combines recorded UGOS browser clips (.webm/.mp4) or still frames (.jpg/.png), optional zoom punch-ins,
clean lower-third captions, auto-generated Measured Scorecard & End Cards, and the 9 timed UK English
TTS beats (voiceover-out/beat-*.mp3) into a YouTube-ready 1920x1080 30fps H.264 + AAC MP4 (<3:00).

Usage:
  python assemble_video.py --manifest dry-run   # dry-run proof with synthetic photos + test recording
  python assemble_video.py --manifest clips.json --out still-home-final-v331.mp4
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

HERE = Path(__file__).resolve().parent
VO_DIR = HERE / "voiceover-out"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

W, H, FPS = 1920, 1080, 30
GAP = 0.45  # breathing gap between beats (seconds)

FONT_BOLD = next((str(p) for p in [
    Path("C:/Windows/Fonts/segoeuib.ttf"),
    Path("C:/Windows/Fonts/arialbd.ttf"),
    Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
] if p.exists()), None)

FONT_REG = next((str(p) for p in [
    Path("C:/Windows/Fonts/segoeui.ttf"),
    Path("C:/Windows/Fonts/arial.ttf"),
    Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
] if p.exists()), None)

FONT_MONO = next((str(p) for p in [
    Path("C:/Windows/Fonts/consolab.ttf"),
    HERE.parent.parent / "fonts" / "IBMPlexMono-Regular.ttf",
    Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"),
] if p.exists()), None)


def load_font(path, size):
    return ImageFont.truetype(path, size) if path else ImageFont.load_default()


def ff_probe_duration(path: Path) -> float:
    """Read media duration via ffmpeg -i stderr (no ffprobe binary required)."""
    r = subprocess.run([FFMPEG, "-i", str(path)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    import re
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", r.stderr)
    if not m:
        return 5.0
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def make_overlay_png(dst: Path, badge: str = "", lower_title: str = "", lower_sub: str = ""):
    """Transparent 1920x1080 RGBA overlay with crisp top-left pill and optional bottom lower-third."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f_badge = load_font(FONT_BOLD, 28)
    f_title = load_font(FONT_BOLD, 38)
    f_sub = load_font(FONT_REG, 26)

    if badge:
        bbox = d.textbbox((0, 0), badge, font=f_badge)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        d.rounded_rectangle([44, 36, 44 + tw + 44, 36 + th + 24], radius=12, fill=(16, 42, 67, 225), outline=(98, 176, 232, 200), width=2)
        d.text((66, 46), badge, font=f_badge, fill=(240, 244, 248, 255))

    if lower_title or lower_sub:
        bar_top = H - 148
        d.rectangle([0, bar_top, W, H], fill=(11, 27, 43, 215))
        d.rectangle([0, bar_top, W, bar_top + 4], fill=(43, 181, 160, 255))
        if lower_title:
            d.text((54, bar_top + 22), lower_title, font=f_title, fill=(255, 255, 255, 255))
        if lower_sub:
            d.text((54, bar_top + 76), lower_sub, font=f_sub, fill=(188, 214, 235, 255))

    im.save(dst, "PNG")


def make_scorecard_png(dst: Path, metrics: dict):
    """Render Beat 8 (8-15s) Measured iDX6011 Pro Scorecard card at crisp 1920x1080."""
    im = Image.new("RGB", (W, H), (12, 24, 38))
    d = ImageDraw.Draw(im)
    f_h1 = load_font(FONT_BOLD, 56)
    f_sub = load_font(FONT_REG, 28)
    f_k = load_font(FONT_BOLD, 30)
    f_v = load_font(FONT_MONO, 30)

    d.rectangle([0, 0, W, 10], fill=(43, 181, 160))
    d.text((96, 68), "Measured on UGREEN iDX6011 Pro", font=f_h1, fill=(255, 255, 255))
    d.text((96, 142), "Still Home v3.3.1  ·  Open synthetic test household  ·  github.com/OlsOls2/still-home", font=f_sub, fill=(159, 179, 200))

    rows = [
        ("Static check (catalog 2.0.0)", metrics.get("static", "static-pass · 0 errors, 0 warnings · 81.3 KB ZIP")),
        ("Uliya experts exercised",      metrics.get("experts", "5 / 5 (photo, file, document, knowledge, surveillance)")),
        ("First Proof / Full Sweep",     metrics.get("timing", "Measured on iDX6011 Pro")),
        ("Tonight Check",                metrics.get("tonight", "£12,584.92 (10/12) · £4,598 exposed · Proof Score 83%")),
        ("EXIF Ghost-Gear Self-Proof",   metrics.get("ghost", "Aurelle Phone 15 Pro proved without appearing in photos")),
        ("Save Prompts (Quick / Claim)", metrics.get("prompts", "2 prompts (inventory) · 4 prompts (burglary pack)")),
        ("Tamper (T12) & Injection (T31)", metrics.get("security", "Tampered receipt caught: YES · Prompt injection blocked: YES")),
        ("Automated Scorer (all 7 days)", metrics.get("scorer", "27/27 perfect pass · 42/42 flawed caught (862 checks)")),
    ]
    y = 228
    for idx, (k, v) in enumerate(rows):
        bg = (22, 41, 61) if idx % 2 == 0 else (16, 32, 49)
        d.rounded_rectangle([96, y, W - 96, y + 86], radius=12, fill=bg, outline=(43, 76, 108), width=1)
        d.text((130, y + 24), k, font=f_k, fill=(188, 214, 235))
        d.text((710, y + 24), v, font=f_v, fill=(102, 232, 198))
        y += 98

    im.save(dst, "PNG")


def make_endcard_png(dst: Path):
    """Render Beat 9 clean closing card at 1920x1080."""
    im = Image.new("RGB", (W, H), (12, 24, 38))
    d = ImageDraw.Draw(im)
    f_title = load_font(FONT_BOLD, 88)
    f_tag = load_font(FONT_REG, 40)
    f_url = load_font(FONT_MONO, 34)
    d.rectangle([0, 0, W, 10], fill=(43, 181, 160))
    d.rectangle([0, H - 10, W, H], fill=(43, 181, 160))

    def cx(txt, font, y, fill):
        bb = d.textbbox((0, 0), txt, font=font)
        d.text(((W - (bb[2] - bb[0])) // 2, y), txt, font=font, fill=fill)

    cx("Still Home", f_title, 340, (255, 255, 255))
    cx("Know what you could prove tonight — right on your own NAS.", f_tag, 470, (188, 214, 235))
    cx("home-inventory-claim-pack v3.3.1  ·  github.com/OlsOls2/still-home", f_url, 600, (102, 232, 198))
    im.save(dst, "PNG")


def render_beat(beat_cfg: dict, tmp_dir: Path, idx: int) -> tuple[Path, float]:
    """Render one normalized 1920x1080 30fps H.264+AAC MP4 beat synced exactly to its TTS MP3."""
    audio_path = Path(beat_cfg["audio"])
    audio_dur = ff_probe_duration(audio_path)
    target_dur = audio_dur + GAP

    src = Path(beat_cfg["source"])
    is_image = src.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
    ov_path = tmp_dir / f"ov-{idx:02d}.png"
    make_overlay_png(
        ov_path,
        badge=beat_cfg.get("badge", ""),
        lower_title=beat_cfg.get("lower_title", ""),
        lower_sub=beat_cfg.get("lower_sub", ""),
    )

    out_clip = tmp_dir / f"clip-{idx:02d}.mp4"
    zoom = float(beat_cfg.get("zoom", 1.0))

    if is_image:
        # Smooth subtle zoom or crisp 16:9 letterbox/cover for stills & cards
        if zoom > 1.0:
            vf_bg = (
                f"scale=2200:-2,zoompan=z='min(zoom+0.0008,{zoom:.3f})':"
                f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(round(target_dur * FPS))}:s={W}x{H}:fps={FPS}"
            )
        else:
            vf_bg = f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0c1826,fps={FPS}"
        fc = f"[0:v]{vf_bg},format=rgba[bg];[bg][1:v]overlay=0:0,format=yuv420p[v];[2:a]apad=whole_dur={target_dur:.3f}[a]"
        cmd = [
            FFMPEG, "-y",
            "-loop", "1", "-t", f"{target_dur:.3f}", "-i", str(src),
            "-loop", "1", "-t", f"{target_dur:.3f}", "-i", str(ov_path),
            "-i", str(audio_path),
            "-filter_complex", fc,
            "-map", "[v]", "-map", "[a]",
            "-t", f"{target_dur:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart",
            str(out_clip),
        ]
    else:
        src_dur = ff_probe_duration(src)
        # Speed-fit if clip is longer than beat, or gently hold last frame via tpad if shorter
        speed_filter = f"setpts=({target_dur:.3f}/{max(src_dur, 0.5):.3f})*PTS," if src_dur > target_dur * 1.15 else ""
        pad_tail = max(0.0, target_dur - src_dur) + 0.5 if not speed_filter else 0.2
        vf_bg = (
            f"{speed_filter}scale={W}:{H}:force_original_aspect_ratio=decrease,"
            f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0c1826,"
            f"tpad=stop_mode=clone:stop_duration={pad_tail:.2f},fps={FPS}"
        )
        fc = f"[0:v]{vf_bg},format=rgba[bg];[bg][1:v]overlay=0:0,format=yuv420p[v];[2:a]apad=whole_dur={target_dur:.3f}[a]"
        cmd = [
            FFMPEG, "-y",
            "-i", str(src),
            "-loop", "1", "-t", f"{target_dur:.3f}", "-i", str(ov_path),
            "-i", str(audio_path),
            "-filter_complex", fc,
            "-map", "[v]", "-map", "[a]",
            "-t", f"{target_dur:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart",
            str(out_clip),
        ]

    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"ffmpeg failed on beat {idx}:\n{r.stderr[-800:]}")
    return out_clip, target_dur


def build_dry_run_manifest(tmp_dir: Path, browser_clip: Path | None) -> list[dict]:
    """Build a full 9-beat dry-run manifest using our real synthetic photos + recorded browser clip."""
    pb = HERE.parent.parent / "build-v321" / "synthetic-library" / "photos-base"
    scorecard = tmp_dir / "scorecard.png"
    endcard = tmp_dir / "endcard.png"
    make_scorecard_png(scorecard, {})
    make_endcard_png(endcard)

    hw_src = browser_clip if (browser_clip and browser_clip.exists()) else (pb / "scenes" / "rr0202.jpg")
    return [
        {"audio": VO_DIR / "beat-01-hook.mp3", "source": pb / "scenes" / "rr0201.jpg", "zoom": 1.12,
         "badge": "ROOM RECALL · UNLISTED ITEMS",
         "lower_title": "2 you never listed: Soundbar · Stand mixer",
         "lower_sub": "Spotted automatically from everyday living-room photos · Added without a tick: 0"},
        {"audio": VO_DIR / "beat-02-hardware.mp3", "source": hw_src, "zoom": 1.0,
         "badge": "LIVE BROWSER CAPTURE · DRY RUN",
         "lower_title": "Still Home v3.3.1 on UGREEN iDX6011 Pro AI NAS",
         "lower_sub": "Open synthetic UK Victorian terrace household · Zero walk-throughs, zero setup"},
        {"audio": VO_DIR / "beat-03-first-proof.mp3", "source": pb / "item-laptop.jpg", "zoom": 1.08,
         "badge": "ACT 1A · FIRST PROOF + EXIF GHOST-GEAR",
         "lower_title": "Seen at home: 11 of 12 months  [■ ■ ■ ■ ■ – ■ ■ ■ ■ ■ ■]",
         "lower_sub": "£2,199 · Over £1,500 limit (clause 4.2) · Unphotographed Aurelle Phone 15 Pro proved by EXIF"},
        {"audio": VO_DIR / "beat-04-tonight-check.mp3", "source": pb / "item-camera.jpg", "zoom": 1.08,
         "badge": "ACT 1B · MONEY-FIRST TONIGHT CHECK",
         "lower_title": "£12,584.92 provable (10/12) · £4,598 exposed tonight",
         "lower_sub": "Proof Score 83% · 3 likely insurer questions · 3 weekend fixes · 1-tap Specify-Items email"},
        {"audio": VO_DIR / "beat-05-quick-save.mp3", "source": pb / "item-watch.jpg", "zoom": 1.08,
         "badge": "ACT 1C · 2-PROMPT QUICK SAVE",
         "lower_title": "1 folder + 1 file = 2 save prompts · SHA-256 baseline",
         "lower_sub": "Originals untouched · Saved to File Manager · Off-NAS fire backup reminder"},
        {"audio": VO_DIR / "beat-06-burglary.mp3", "source": pb / "scenes" / "rr0208.jpg", "zoom": 1.08,
         "badge": "ACT 2 · 4-REPLY BURGLARY FAST LANE",
         "lower_title": "4 replies · 4 save prompts · £6,458.99 · 7 of 7 unchanged",
         "lower_sub": "All 5 Uliya experts incl. read-only camera check · Claim letter, index & serial list saved"},
        {"audio": VO_DIR / "beat-07-room-recall.mp3", "source": pb / "scenes" / "rr0203.jpg", "zoom": 1.08,
         "badge": "ACT 3 · ROOM RECALL (FIRE)",
         "lower_title": "Across 1 room: 3 on list · 2 never listed · 1 unsure",
         "lower_sub": "Holiday & post-fire photos excluded before vision · Added without a tick: 0"},
        {"audio": VO_DIR / "beat-08-scorecard.mp3", "source": scorecard, "zoom": 1.0},
        {"audio": VO_DIR / "beat-09-close.mp3", "source": endcard, "zoom": 1.0},
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default="dry-run", help="'dry-run' or path to JSON list of beat dicts")
    ap.add_argument("--browser-clip", help="Optional recorded browser clip (.webm/.mp4) to inject into Beat 2 during dry-run")
    ap.add_argument("--out", default=str(HERE / "voiceover-out" / "still-home-dry-run-v331.mp4"))
    args = ap.parse_args()

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="sh_vid_") as td:
        tmp = Path(td)
        if args.manifest == "dry-run":
            beats = build_dry_run_manifest(tmp, Path(args.browser_clip) if args.browser_clip else None)
        else:
            raw = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
            if "metrics" in raw:
                sc = tmp / "scorecard.png"
                ec = tmp / "endcard.png"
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

        clips = []
        total = 0.0
        for i, b in enumerate(beats, 1):
            c, d = render_beat(b, tmp, i)
            clips.append(c)
            total += d
            print(f"RENDERED beat {i}/{len(beats)}: {c.name} ({d:.2f}s | cum={total:.1f}s)", flush=True)

        lst = tmp / "concat.txt"
        lst.write_text("\n".join(f"file '{c.as_posix()}'" for c in clips), encoding="utf-8")
        cmd = [FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(out_path)]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            raise RuntimeError(f"concat failed:\n{r.stderr[-600:]}")

    final_dur = ff_probe_duration(out_path)
    print(f"\nSUCCESS: {out_path} ({out_path.stat().st_size / (1024*1024):.2f} MiB, {final_dur:.2f}s / 180s limit)", flush=True)


if __name__ == "__main__":
    main()
