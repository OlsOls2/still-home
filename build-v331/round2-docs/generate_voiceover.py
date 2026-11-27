#!/usr/bin/env python3
"""Generate timed UK English TTS voiceover beats, stitched master MP3, and synced SRT captions
for the Still Home v3.3.1 Final Round demo video (<3:00 target ~2:30).

Uses OpenAI gpt-4o-mini-tts (set OPENAI_API_KEY env var or pass --key-file).
Outputs into ./voiceover-out/:
  beat-01.mp3 .. beat-09.mp3  (individual clips for easy timeline sync in OBS/CapCut/DaVinci)
  voiceover-v331.mp3          (concatenated master preview)
  captions-v331.srt           (exact synced English subtitles for YouTube)
  timing-table.md             (exact measured seconds per beat)
"""
import argparse
import json
import os
import struct
import urllib.request
from pathlib import Path

VOICE = "ash"  # Warm, crisp, natural narrator; also great: "ballad", "fable", "onyx"
INSTRUCTIONS = (
    "Speak in a calm, clear, trustworthy British English accent — measured and grounded like a BBC technology documentary. "
    "No hype, no exclamation-mark sales energy, clean crisp articulation on currency numbers and product terms, natural brief pauses between clauses."
)

# 9 exact beats synced to demo-video-script-v330.md (with clean 0.6s breathing gaps between beats)
BEATS = [
    ("01-hook",
     "After a fire or burglary, your insurer asks for a list of everything you lost, and proof you owned it. "
     "You won't remember half the room. Your photos already do."),
    ("02-hardware",
     "This is Still Home, an Uliya Skill running on a real UGREEN iDX6011 Pro. "
     "Using an open synthetic household of everyday photos, receipts, and a home policy — zero walk-throughs, zero setup."),
    ("03-first-proof",
     "Ask one question — no spreadsheet, no photo walk. "
     "Still Home finds your laptop across eleven of the last twelve months at home, matches its receipt, flags it is over your fifteen-hundred-pound single-item limit, "
     "and even proves the phone that never appeared in a single photo, straight from the original camera details of the pictures it took."),
    ("04-tonight-check",
     "Check the rest of the house, and Still Home gives you the truth before anything goes wrong: "
     "twelve thousand five hundred and eighty-four pounds provable, and four thousand five hundred and ninety-eight pounds at risk tonight because your laptop and camera aren't specified on the schedule. "
     "Three likely insurer questions, three weekend fixes, and one tap drafts the email to fix it."),
    ("05-quick-save",
     "Nothing changes without your say-so. Saving takes just two save prompts. "
     "Your original photos and receipts are never touched — only fingerprinted with SHA-256 so you can prove later they were never edited."),
    ("06-burglary",
     "Now suppose the worst happens. Four replies — that's it. "
     "Still Home skips the chit-chat, gives you the first-hours checklist, checks your cameras read-only, "
     "re-verifies every exhibit against its pre-loss fingerprint, and writes a ready-to-check claim letter, schedule of loss, evidence index, and police serial list straight into File Manager."),
    ("07-room-recall",
     "Or after a fire, when you can't remember what was in the room: "
     "Room Recall filters out holiday shots and post-fire photos, spots the soundbar and stand mixer hiding in the background, and adds nothing without your tick."),
    ("08-scorecard",
     "Every number on screen was measured on this iDX6011 Pro: zero static warnings, tampered receipts caught, prompt injection blocked, and all test data open to reproduce."),
    ("09-close",
     "Still Home: know what you could prove tonight — right on your own NAS."),
]


def mp3_duration_seconds(path: Path) -> float:
    """Pure-Python MPEG-1/2 Layer III frame duration reader (works without ffprobe/mutagen)."""
    data = path.read_bytes()
    pos = 0
    # Skip ID3v2 header if present
    if data[:3] == b"ID3" and len(data) >= 10:
        sz = ((data[6] & 0x7F) << 21) | ((data[7] & 0x7F) << 14) | ((data[8] & 0x7F) << 7) | (data[9] & 0x7F)
        pos = 10 + sz

    br_v1 = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0]
    br_v2 = [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160, 0]
    sr_map = {
        3: [44100, 48000, 32000],  # MPEG 1
        2: [22050, 24000, 16000],  # MPEG 2
        0: [11025, 12000, 8000],   # MPEG 2.5
    }
    total_sec = 0.0
    n = len(data)
    while pos + 4 <= n:
        if data[pos] == 0xFF and (data[pos + 1] & 0xE0) == 0xE0:
            b1, b2 = data[pos + 1], data[pos + 2]
            ver = (b1 >> 3) & 3
            layer = (b1 >> 1) & 3
            br_i = (b2 >> 4) & 0xF
            sr_i = (b2 >> 2) & 3
            pad = (b2 >> 1) & 1
            if ver in sr_map and layer == 1 and 0 < br_i < 15 and sr_i < 3:
                sr = sr_map[ver][sr_i]
                br = (br_v1[br_i] if ver == 3 else br_v2[br_i]) * 1000
                samples = 1152 if ver == 3 else 576
                frame_len = int((samples / 8 * br) / sr) + pad
                if frame_len > 0 and pos + frame_len <= n:
                    total_sec += samples / sr
                    pos += frame_len
                    continue
        pos += 1
    return total_sec


def fmt_srt(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def synth(api_key: str, text: str, dst: Path, voice: str):
    body = json.dumps({
        "model": "gpt-4o-mini-tts",
        "voice": voice,
        "input": text,
        "instructions": INSTRUCTIONS,
        "response_format": "mp3",
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.openai.com/v1/audio/speech",
        data=body,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        dst.write_bytes(resp.read())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--key-file", help="Path to OpenAI API key file (or use OPENAI_API_KEY env)")
    ap.add_argument("--voice", default=VOICE)
    ap.add_argument("--out", default=str(Path(__file__).parent / "voiceover-out"))
    ap.add_argument("--gap", type=float, default=0.5, help="Gap between beats in SRT timeline (seconds)")
    args = ap.parse_args()

    api_key = Path(args.key_file).read_text(encoding="utf-8").strip() if args.key_file else os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("Set OPENAI_API_KEY or pass --key-file")

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    srt_blocks = []
    master_bytes = bytearray()
    cursor = 0.0

    for idx, (slug, text) in enumerate(BEATS, 1):
        mp3_path = out_dir / f"beat-{slug}.mp3"
        synth(api_key, text, mp3_path, args.voice)
        dur = mp3_duration_seconds(mp3_path)
        start = cursor
        end = cursor + dur
        rows.append((slug, start, end, dur, text))
        srt_blocks.append(f"{idx}\n{fmt_srt(start)} --> {fmt_srt(end)}\n{text}\n")
        master_bytes.extend(mp3_path.read_bytes())
        cursor = end + args.gap
        print(f"OK beat-{slug}.mp3 ({dur:.2f}s | {start:.1f}s-{end:.1f}s)", flush=True)

    master_path = out_dir / "voiceover-v331.mp3"
    master_path.write_bytes(bytes(master_bytes))

    srt_path = out_dir / "captions-v331.srt"
    srt_path.write_text("\n".join(srt_blocks), encoding="utf-8")

    tbl = [
        f"# TTS Voiceover Timing Table (`gpt-4o-mini-tts`, voice=`{args.voice}`)",
        "",
        f"**Total spoken + gaps:** `{cursor - args.gap:.1f}s` (limit: `180.0s` / 3:00)",
        "",
        "| Beat | Start | End | Duration | Script |",
        "|---|---|---|---|---|",
    ]
    for slug, st, en, dur, text in rows:
        tbl.append(f"| `{slug}` | `{st:05.1f}s` | `{en:05.1f}s` | `{dur:.1f}s` | {text} |")
    (out_dir / "timing-table.md").write_text("\n".join(tbl) + "\n", encoding="utf-8")
    print(f"\nDONE! Master: {master_path} | SRT: {srt_path} | Total: {cursor - args.gap:.1f}s", flush=True)


if __name__ == "__main__":
    main()
