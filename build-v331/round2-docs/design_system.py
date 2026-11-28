#!/usr/bin/env python3
"""Shared 'STILL HOME // INSTRUMENT' Design System (Daylight Braun Plate + Leica Darkroom Contact Sheet).

Zero AI-slop tropes: zero dark-navy/teal, zero beige+hunter-green wellness bubbles, zero Fraunces serif,
zero rounded pills, zero drop shadows. Uses bundled local Inter + IBM Plex Mono and real raw-smartphone
synthetic household photos rendered pixel-perfectly via Headless Chrome.
"""
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
FONTS_DIR = REPO_ROOT / "fonts"
PHOTOS_BASE = REPO_ROOT / "build-v321" / "synthetic-library" / "photos-base"

CHROME_CANDIDATES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
]
BROWSER_EXE = next((str(p) for p in CHROME_CANDIDATES if p.exists()), None)
if not BROWSER_EXE:
    raise RuntimeError("Neither Chrome nor Edge found for headless HTML rendering.")


def font_face_css() -> str:
    f = FONTS_DIR.as_uri()
    return f"""
@font-face {{ font-family: 'Inter'; src: url('{f}/Inter.ttf') format('truetype'); font-weight: 100 900; font-style: normal; }}
@font-face {{ font-family: 'PlexMono'; src: url('{f}/IBMPlexMono-Regular.ttf') format('truetype'); font-weight: 400; font-style: normal; }}
@font-face {{ font-family: 'PlexMono'; src: url('{f}/IBMPlexMono-Medium.ttf') format('truetype'); font-weight: 500; font-style: normal; }}
@font-face {{ font-family: 'PlexMono'; src: url('{f}/IBMPlexMono-SemiBold.ttf') format('truetype'); font-weight: 600; font-style: normal; }}
"""


TOKENS_CSS = """
:root {
  /* Daylight Hardware Instrument (Concept 1 — Braun / Swiss) */
  --day-chassis: #EFECE6;
  --day-plate: #F9F8F5;
  --day-well: #E6E3DC;
  --day-ink: #111214;
  --day-ink-2: #43454B;
  --day-ink-3: #55585F;
  --day-rule-heavy: #111214;
  --day-rule-grid: #C9C6BD;
  --day-rule-hair: #DDDAD2;

  /* Darkroom Contact Sheet (Concept 3 — Leica Obsidian + Safelight Amber) */
  --dark-obsidian: #0E0F11;
  --dark-plate: #16181B;
  --dark-carrier: #1F2226;
  --dark-ink: #F2F0EB;
  --dark-ink-2: #A4A7AE;
  --dark-ink-3: #7F838C;
  --dark-rule-strong: #3A3E46;
  --dark-rule-hair: #25282E;

  /* Calibrated Hardware Signals */
  --sig-vermilion: #D9381E;
  --sig-vermilion-text: #B82B14;
  --sig-crimson-bg: #4A1713;
  --sig-amber: #E5942E;
  --sig-amber-text: #A85E08;
  --sig-verified-day: #1D6F42;
  --sig-verified-dark: #34A867;
}

* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  font-variant-numeric: tabular-nums lining-nums;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
.mono { font-family: 'PlexMono', Consolas, monospace; font-variant-numeric: tabular-nums; }
.led { display: inline-block; width: 7px; height: 7px; flex: none; }
.led-ok-day { background: var(--sig-verified-day); }
.led-ok-dark { background: var(--sig-verified-dark); }
.led-warn { background: var(--sig-amber); }
.led-alert { background: var(--sig-vermilion); }
"""


def photo_uri(rel: str) -> str:
    p = PHOTOS_BASE / rel
    if not p.exists():
        raise FileNotFoundError(f"Photo not found: {p}")
    return p.as_uri()


def render_month_strip(filled_indices, gap_index=None, dark=False, cell_w=24, cell_h=30, labels=True, label_size=10) -> str:
    months = list("NDJFMAMJJASO")
    cells = []
    for i, m in enumerate(months):
        inner = ""
        if i in filled_indices:
            bg = "#E8E5DE" if dark else "#111214"
            bd = "none"
        elif gap_index is not None and i == gap_index:
            bg = "rgba(229,148,46,0.12)" if dark else "rgba(217,56,30,0.08)"
            bd = "1.5px dashed #E5942E" if dark else "1.5px dashed #D9381E"
            gc = "#E5942E" if dark else "#D9381E"
            inner = f"<span class='mono' style='font-size:{max(10, int(cell_h*0.5))}px;font-weight:700;color:{gc};line-height:1'>–</span>"
        else:
            bg = "transparent"
            bd = "1px solid #4A4F59" if dark else "1px solid #8E8B83"
        lc = ("#E5942E" if dark else "#B82B14") if (gap_index is not None and i == gap_index) else ("#9DA1AA" if dark else "#55585F")
        lbl_html = f"<div class='mono' style='font-size:{label_size}px;font-weight:500;color:{lc};text-align:center;margin-top:5px'>{m}</div>" if labels else ""
        cells.append(
            f"<div style='display:flex;flex-direction:column;align-items:center'>"
            f"<div style='width:{cell_w}px;height:{cell_h}px;background:{bg};border:{bd};border-radius:1px;display:flex;align-items:center;justify-content:center'>{inner}</div>"
            f"{lbl_html}</div>"
        )
    return f"<div style='display:flex;gap:4px;align-items:flex-end'>{''.join(cells)}</div>"


def sprockets_html(count=18) -> str:
    holes = "".join("<span style='display:block;width:11px;height:6px;background:#0E0F11;border:0.5px solid #262930'></span>" for _ in range(count))
    return f"<div style='display:flex;justify-content:space-between;padding:4px 8px'>{holes}</div>"


def render_html_to_png(html: str, out_png: Path, width: int, height: int, transparent: bool = False, scale: int = 1) -> Path:
    """Render HTML to exact WxH PNG via Headless Chrome (supports true alpha transparency when transparent=True)."""
    out_png = Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="sh_chr_") as td:
        tmp = Path(td)
        html_file = tmp / "page.html"
        html_file.write_text(html, encoding="utf-8")
        cmd = [
            BROWSER_EXE,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            f"--window-size={width},{height}",
            f"--force-device-scale-factor={scale}",
            "--virtual-time-budget=2000",
            f"--screenshot={out_png}",
        ]
        if transparent:
            cmd.append("--default-background-color=00000000")
        cmd.append(html_file.as_uri())
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=45)
        if r.returncode != 0 or not out_png.exists():
            raise RuntimeError(f"Headless Chrome PNG render failed:\n{r.stderr[-600:]}")
    return out_png


def render_html_to_pdf(html: str, out_pdf: Path) -> Path:
    """Render HTML with @page A4 CSS to print-grade vector PDF via Headless Chrome."""
    out_pdf = Path(out_pdf)
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="sh_pdf_") as td:
        tmp = Path(td)
        html_file = tmp / "doc.html"
        html_file.write_text(html, encoding="utf-8")
        cmd = [
            BROWSER_EXE,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            "--virtual-time-budget=2500",
            f"--print-to-pdf={out_pdf}",
            html_file.as_uri(),
        ]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=45)
        if r.returncode != 0 or not out_pdf.exists():
            raise RuntimeError(f"Headless Chrome PDF render failed:\n{r.stderr[-600:]}")
    return out_pdf
