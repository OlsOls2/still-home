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

VOICE = "ash"  # Warm, crisp, natural narrator (OpenAI); edge-tts fallback: en-GB-RyanNeural
EDGE_VOICE = "en-GB-RyanNeural"
INSTRUCTIONS = (
    "Speak in a calm, clear, trustworthy British English accent — measured and grounded like a BBC technology documentary. "
    "No hype, no exclamation-mark sales energy, clean crisp articulation on currency numbers and product terms, natural brief pauses between clauses. "
    "Give quoted user prompts a subtle, natural conversational lift before returning to the calm narrator register."
)

# 9 Council-reviewed, natural British English v3.6.0 beats (~2:38 total).
# Display text below is used verbatim for SRT captions; to_tts_text() applies phonetic pronunciation fixes
# ("NAS" -> "Nass", "SHA-256" -> "Shah 256", "UGOS Pro" -> "You-Goss Pro", "iDX6011" -> "i-D-X sixty-eleven", etc.).
BEATS = [
    ("01-hook",
     "After a fire or a break-in, your insurer asks for a list of everything you lost, and proof that you owned it. "
     "In the stress of that morning, you won't remember half of what was in the room. Your photos already do."),
    ("02-hardware",
     "This is Still Home — an assistant skill running live on a UGREEN iDX6011 Pro, powered completely on-device by Qwen 3.5. "
     "You already store years of everyday photos, receipts, and insurance policies on your NAS. "
     "Because everything runs locally on your own hardware, none of your private home archive ever touches the cloud."),
    ("03-first-proof",
     "There are no spreadsheets to fill in, and no filming every cupboard. Just ask Uliya: \"If my home burned tonight, could I prove I own my laptop?\" "
     "Still Home finds it in your home photos across eleven of the last twelve months, matches its receipt, and warns you it's six hundred and ninety-nine pounds over your policy's fifteen-hundred-pound single-item limit. "
     "It can even prove you owned a phone you never took a photo of, using the EXIF metadata inside the pictures that phone took."),
    ("04-tonight-check",
     "Or ask: \"How much would my insurer actually pay?\" "
     "Still Home checks for duplicate receipts, flags suspect file timestamps, and works out what you'd actually receive. "
     "For a two-thousand-pound laptop, your payout would be capped at fifteen hundred — and after a hundred-pound excess, you'd only get fourteen hundred pounds back. "
     "You can also check whether your travel items are covered before a holiday, or whether work equipment at home is excluded by your policy."),
    ("05-quick-save",
     "Nothing is ever written or changed without your say-so. Under UGOS Pro's \"Ask each time\" permission gate, "
     "Uliya asks for your confirmation before creating any folder or file — you simply click \"Allow once\" or \"Decline\". "
     "Your original photos and receipts are never altered, only sealed with a SHA-256 fingerprint so you can prove to an insurer later that they were never edited."),
    ("06-burglary",
     "When the worst happens, just type: \"We were burgled last night — my laptop is gone.\" "
     "Still Home checks your policy limits, verifies your receipts are unchanged, and checks your home cameras without touching the footage. "
     "It then saves a three-file claim pack — your claim letter, evidence index, and incident record — straight into File Manager."),
    ("07-room-recall",
     "Or after a fire, just ask: \"What was in the room before the fire?\" "
     "Before local AI scans a single image, Room Recall filters out irrelevant images, like holiday photos or post-fire photos. "
     "It then spots the laptop and watch in the background and hands you a simple checklist — and nothing is ever added to your claim until you confirm it."),
    ("08-scorecard",
     "Every live workflow you just saw — across all five Uliya experts and the zero-trust write gate — was tested on this iDX6011 Pro. "
     "Alongside it on GitHub, our skill passes static checks with zero errors, and our open security test suite catches tampered receipts and blocks prompt injection."),
    ("09-close",
     "Still Home. Know what you could prove tonight — privately, right on your own NAS."),
]


def to_tts_text(display_text: str) -> str:
    """Convert clean caption text to natural British English phonetic spelling for neural TTS."""
    replacements = [
        ("mock-NAS", "mock-Nass"),
        ("NAS", "Nass"),
        ("SHA-256", "Shah two-five-six"),
        ("UGOS Pro", "You-Goss Pro"),
        ("iDX6011 Pro", "i-D-X sixty-eleven Pro"),
        ("Qwen 3.5", "Quen three-point-five"),
        ("Uliya", "Oo-lee-yah"),
        ("UGREEN", "You-Green"),
        ("EXIF", "ex-if"),
    ]
    out = display_text
    for src, dst in replacements:
        out = out.replace(src, dst)
    return out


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


def synth_edge(text: str, dst: Path, voice: str = EDGE_VOICE):
    import asyncio, edge_tts
    async def _run():
        comm = edge_tts.Communicate(text, voice, rate="+8%")
        await comm.save(str(dst))
    asyncio.run(_run())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--key-file", help="Path to OpenAI API key file (or use OPENAI_API_KEY env)")
    ap.add_argument("--engine", choices=["auto", "openai", "edge"], default="auto")
    ap.add_argument("--voice", default=VOICE)
    ap.add_argument("--out", default=str(Path(__file__).parent / "voiceover-out"))
    ap.add_argument("--gap", type=float, default=0.5, help="Gap between beats in SRT timeline (seconds)")
    args = ap.parse_args()

    api_key = Path(args.key_file).read_text(encoding="utf-8").strip() if args.key_file else os.environ.get("OPENAI_API_KEY", "").strip()
    use_edge = (args.engine == "edge") or (args.engine == "auto" and not api_key)
    if not use_edge and not api_key:
        raise SystemExit("Set OPENAI_API_KEY or pass --key-file (or use --engine edge)")

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    srt_blocks = []
    master_bytes = bytearray()
    cursor = 0.0

    for idx, (slug, text) in enumerate(BEATS, 1):
        mp3_path = out_dir / f"beat-{slug}.mp3"
        spoken = to_tts_text(text)
        if use_edge:
            synth_edge(spoken, mp3_path, EDGE_VOICE if args.voice == VOICE else args.voice)
        else:
            synth(api_key, spoken, mp3_path, args.voice)
        dur = mp3_duration_seconds(mp3_path)
        start = cursor
        end = cursor + dur
        rows.append((slug, start, end, dur, text))
        srt_blocks.append(f"{idx}\n{fmt_srt(start)} --> {fmt_srt(end)}\n{text}\n")
        master_bytes.extend(mp3_path.read_bytes())
        cursor = end + args.gap
        print(f"OK beat-{slug}.mp3 ({dur:.2f}s | {start:.1f}s-{end:.1f}s)", flush=True)

    master_path = out_dir / "voiceover-v360.mp3"
    master_path.write_bytes(bytes(master_bytes))

    srt_path = out_dir / "captions-v360.srt"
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
