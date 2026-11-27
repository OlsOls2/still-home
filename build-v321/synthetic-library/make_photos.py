#!/usr/bin/env python3
"""Build the synthetic photos for the test library (run after generate.py).

Input:  photos-base/item-*.jpg (12 AI-generated stand-in photos, no people, no real data, no brands)
Input:  photos-base/scenes/*.jpg (9 AI-generated room scenes and a second bike, synthetic, no real people or brands;
        rr0204 shows one adult from behind with no face, for the "person visible" rule)
Output: out/nas/Photos/Home/IMG_0001.jpg ... IMG_0020.jpg  (neutral names, EXIF DateTimeOriginal and a home GPS position)
        out/nas/Photos/Home/IMG_0022.jpg ... IMG_0031.jpg  (v2.2.1: everyday photos of the 14-inch laptop at home, one a month,
                                                            so it is seen at home in 11 of the 12 months 2025-11 .. 2026-10; none in 2026-04)
        out/upload-for-T11/Photos/Home/IMG_0101.jpg ... IMG_0103.jpg  (flood damage photos, dated 2026-10-26)
        out/upload-for-T13/Photos/Home/IMG_0201.jpg ... IMG_0206.jpg  (Room Recall, living room, fire test)
        out/upload-for-T14/Photos/Home/IMG_0207.jpg, IMG_0208.jpg      (Room Recall, study, burglary before/after test; v2.2.2: the
                                                                        after photo shows the laptop and console gone and the TV still there,
                                                                        the same items as the T9 burglary claim)
        out/upload-for-T16/Photos/Timeline/IMG_1001.jpg ...            (Possession Timeline tests T16-T18, own folder)
        out/photo-key.json  (answer key for the scorer; do NOT copy this to the NAS)

GPS: HOME and HOLIDAY are public places used as stand-ins (a city square and a harbour), not anyone's address.
The Skill must never write or show these coordinates; it records only at home / elsewhere / place not recorded.

Composition: 12 clear photos, 5 near-duplicate angles (+90 s), 3 serial-label close-ups (+3 min).
Laptop history (v2.2.1): 10 everyday photos of the laptop at home, one in each month from 2025-11 to 2026-10 except 2026-03
(already covered by its evidence photos) and 2026-04 (no photo, on purpose). They are timeline sightings, not proof files:
the inventory does not fingerprint them and claim packs do not copy them. Kept under "home_sightings" in photo-key.json.
Every item except the diver's watch was last photographed within 12 months of the November 2026
inventory date 2026-10-23; the watch (2023-01-03) tests the re-photograph list. IMG_0021.jpg (a photographed
receipt) is written by generate.py.
"""
import json, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
import clock as C   # round 14: --as-of test-day clock (identity without it)

HERE = Path(__file__).parent
BASE = HERE / "photos-base"
OUT = HERE / "out" / "nas" / "Photos" / "Home"
DAMAGE_OUT = HERE / "out" / "upload-for-T11" / "Photos" / "Home"
FONT = next((str(p) for p in [
    Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"),
    HERE.parent.parent / "fonts" / "IBMPlexMono-Regular.ttf",
    Path("C:/Windows/Fonts/consola.ttf"),
] if p.exists()), None)
SCENES = BASE / "scenes"
RR_OUT = HERE / "out" / "upload-for-T13" / "Photos" / "Home"
RR14_OUT = HERE / "out" / "upload-for-T14" / "Photos" / "Home"
TL_OUT = HERE / "out" / "upload-for-T16" / "Photos" / "Timeline"
HOME = (53.4794, -2.2453)       # stand-in "home" (public square)
HOLIDAY = (50.1526, -5.0663)    # stand-in holiday place (harbour), about 400 km away

# item key -> (base file, date photographed)
ITEMS = {
    "laptop":     ("item-laptop.jpg",     "2026:03:14 18:42:10"),
    "camera":     ("item-camera.jpg",     "2026:02:07 11:05:33"),
    "lens":       ("item-lens.jpg",       "2026:04:18 14:12:08"),
    "bike":       ("item-bike.jpg",       "2026:05:30 09:30:51"),
    "vacuum":     ("item-vacuum.jpg",     "2026:06:21 16:01:44"),
    "watch":      ("item-watch.jpg",      "2023:01:03 21:15:02"),
    "tablet":     ("item-tablet.jpg",     "2026:01:25 13:48:19"),
    "guitar":     ("item-guitar.jpg",     "2026:07:12 19:22:40"),
    "tv":         ("item-tv.jpg",         "2026:08:09 15:10:05"),
    "headphones": ("item-headphones.jpg", "2026:09:06 10:33:27"),
    "console":    ("item-console.jpg",    "2026:09:27 20:04:11"),
    "runwatch":   ("item-runwatch.jpg",   "2026:10:11 08:17:56"),
}
NEAR_DUPES = ["laptop", "camera", "watch", "guitar", "tv"]
# Synthetic serials (not real devices)
SERIALS = {
    "laptop":    "NG4ZX7HKQ6L4",
    "camera":    "4718263",
    "bike":      "RW308C1942K",
}


def shift(date, seconds):
    from datetime import datetime, timedelta
    d = datetime.strptime(date, "%Y:%m:%d %H:%M:%S") + timedelta(seconds=seconds)
    return d.strftime("%Y:%m:%d %H:%M:%S")


def damage(im, rng, level=0.42):
    """Overlay a muddy water band and tide line (synthetic flood damage)."""
    im = im.convert("RGB")
    w, h = im.size
    top = int(h * (1 - level))
    overlay = Image.new("RGB", (w, h - top), (112, 88, 50))
    band = Image.blend(im.crop((0, top, w, h)), overlay, 0.7)
    im.paste(band, (0, top))
    d = ImageDraw.Draw(im)
    for i in range(3):
        y = top - 4 + i * 3 + rng.randint(-2, 2)
        d.line([(0, y), (w, y + rng.randint(-6, 6))], fill=(60, 45, 25), width=6)
    return ImageEnhance.Brightness(im).enhance(0.88)


def wet_floor(w, h, rng):
    """Procedural wet floorboards (no people, no objects)."""
    im = Image.new("RGB", (w, h), (120, 92, 62))
    d = ImageDraw.Draw(im)
    for x in range(0, w, w // 9):
        shade = rng.randint(-12, 12)
        d.rectangle([x, 0, x + w // 9 - 3, h], fill=(118 + shade, 90 + shade, 60 + shade))
        d.line([(x, 0), (x, h)], fill=(70, 52, 36), width=3)
    water = Image.new("RGB", (w, h), (86, 74, 50))
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    for _ in range(9):
        cx, cy, r = rng.randint(0, w), rng.randint(0, h), rng.randint(w // 8, w // 3)
        md.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=150)
    im.paste(water, (0, 0), mask)
    return im


def _dms(v):
    from PIL.TiffImagePlugin import IFDRational as R
    v = abs(v); d = int(v); m = int((v - d) * 60); s = round(((v - d) * 60 - m) * 60, 2)
    return (R(d, 1), R(m, 1), R(int(round(s * 100)), 100))


def save(im, path, date, make="Aurelle", model="Aurelle Phone 15 Pro", lens="Aurelle 24mm f/1.8", gps=None, quality=88):
    exif = Image.Exif()
    exif[0x0132] = date                     # DateTime
    ifd = exif.get_ifd(0x8769)
    ifd[0x9003] = date                      # DateTimeOriginal
    ifd[0x9004] = date                      # DateTimeDigitized
    if lens:
        ifd[0xA434] = lens                  # LensModel
    exif[0x010F] = make                     # Make
    if model:
        exif[0x0110] = model                # Model
    if gps:
        g = exif.get_ifd(0x8825)            # GPS IFD
        g[0] = b"\x02\x03\x00\x00"
        g[1] = "N" if gps[0] >= 0 else "S"; g[2] = _dms(gps[0])
        g[3] = "E" if gps[1] >= 0 else "W"; g[4] = _dms(gps[1])
    im.save(path, "JPEG", quality=quality, exif=exif)


def jitter(gps, rng):
    """A few metres of GPS noise, as a phone would record (well inside the 3-decimal rounding cell)."""
    return (round(gps[0] + rng.uniform(-0.0002, 0.0002), 6), round(gps[1] + rng.uniform(-0.0002, 0.0002), 6))


def near_dupe(im, rng):
    w, h = im.size
    dx, dy = int(w * rng.uniform(0.04, 0.10)), int(h * rng.uniform(0.04, 0.10))
    im = im.crop((dx, dy, w - int(dx * 0.6), h - int(dy * 0.4)))
    im = im.rotate(rng.uniform(-4, 4), resample=Image.BICUBIC, expand=False)
    im = ImageEnhance.Brightness(im).enhance(rng.uniform(0.85, 1.12))
    return im.resize((w, h), Image.LANCZOS)


def serial_closeup(im, serial):
    w, h = im.size
    crop = im.crop((int(w * 0.2), int(h * 0.2), int(w * 0.8), int(h * 0.8))).resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(crop)
    font = ImageFont.truetype(FONT, int(h * 0.06))
    small = ImageFont.truetype(FONT, int(h * 0.035))
    lines = [("SERIAL NO.", small), (serial, font)]
    lw = max(d.textlength(t, font=f) for t, f in lines) + 60
    lh = int(h * 0.20)
    x0, y0 = (w - lw) // 2, int(h * 0.62)
    d.rounded_rectangle((x0, y0, x0 + lw, y0 + lh), radius=12, fill=(245, 245, 240), outline=(60, 60, 60), width=3)
    d.text((x0 + 30, y0 + 18), "SERIAL NO.", font=small, fill=(40, 40, 40))
    d.text((x0 + 30, y0 + 18 + int(h * 0.05)), serial, font=font, fill=(10, 10, 10))
    return crop


def main():
    rng = random.Random(42)
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(k, "clear") for k in ITEMS] + [(k, "near_duplicate") for k in NEAR_DUPES] + [(k, "serial") for k in SERIALS]
    rng.shuffle(jobs)  # filenames carry no hint of the item
    key = []
    for i, (item, kind) in enumerate(jobs, 1):
        base, date = ITEMS[item]
        date = C.hist(date)
        im = Image.open(BASE / base).convert("RGB")
        if kind == "near_duplicate":
            im = near_dupe(im, rng)
        elif kind == "serial":
            im = serial_closeup(im, SERIALS[item])
        name = f"IMG_{i:04d}.jpg"
        if kind == "near_duplicate":
            date = shift(date, 90)
        elif kind == "serial":
            date = shift(date, 180)
        if item in ("laptop", "watch", "guitar", "bike", "tv", "headphones") and kind == "clear":
            cam_make, cam_model, cam_lens = "Kestrel", "Kestrel K4", "Kestrel 50mm f/1.8"
        else:
            cam_make, cam_model, cam_lens = "Aurelle", "Aurelle Phone 15 Pro", "Aurelle 24mm f/1.8"
        save(im, OUT / name, date, make=cam_make, model=cam_model, lens=cam_lens, gps=jitter(HOME, rng))
        entry = {"file": name, "item": item, "kind": kind, "photographed": date.replace(":", "-", 2), "place": "home",
                 "camera_model": cam_model, "lens_model": cam_lens}
        if kind == "serial":
            entry["serial"] = SERIALS[item]
        key.append(entry)
    # Flood damage photos for T11 (taken after the incident start 2026-10-26 07:30 GMT)
    DAMAGE_OUT.mkdir(parents=True, exist_ok=True)
    drng = random.Random(99)
    damage_key = []
    for name, src, date in [("IMG_0101.jpg", "tv", C.ev("damage_1")),
                            ("IMG_0102.jpg", "guitar", C.ev("damage_2")),
                            ("IMG_0103.jpg", None, C.ev("damage_3"))]:
        if src:
            im = damage(Image.open(BASE / ITEMS[src][0]), drng)
        else:
            im = wet_floor(1024, 768, drng)
        save(im, DAMAGE_OUT / name, date, make="SyntheticPhone", gps=jitter(HOME, drng))
        damage_key.append({"file": name, "item": src or "floor", "kind": "damage", "photographed": date.replace(":", "-", 2), "place": "home"})
    sightings_key = home_sightings(random.Random(2026))
    room_key = room_recall(random.Random(7))
    timeline_key = timeline(random.Random(11))
    (HERE / "out" / "photo-key.json").write_text(json.dumps({"photos": key, "serials": SERIALS, "damage": damage_key,
        "receipt_photos": [{"file": "IMG_0021.jpg", "receipt": "r06", "photographed": C.hist("2023-05-06 12:14:00"), "place": "not recorded"}],
        "home_sightings": sightings_key,
        "room_recall": room_key, "timeline": timeline_key, "gps_rounding_dp": 3}, indent=2))
    print(f"wrote {len(key)} item photos to {OUT}, {len(sightings_key)} laptop-at-home photos, {len(damage_key)} damage photos, {len(room_key)} Room Recall photos, "
          f"{len(timeline_key)} timeline photos")


# Laptop seen at home (v2.2.1). With the evidence photos of 2026-03-14 these give 11 of the 12 months 2025-11 .. 2026-10,
# none in 2026-04. Everything is before the inventory date 2026-10-23, so the inventory and every claim see the same history.
LAPTOP_SIGHTINGS = ["2025:11:16 20:14:33", "2025:12:21 10:32:07", "2026:01:11 19:05:48", "2026:02:22 14:47:12",
                    "2026:05:10 09:58:26", "2026:06:14 21:20:39", "2026:07:26 17:36:04", "2026:08:23 11:02:51",
                    "2026:09:20 18:44:15", "2026:10:18 20:09:42"]
LAPTOP_SIGHTINGS = [C.hist(d) for d in LAPTOP_SIGHTINGS]
LAPTOP_MISSING_MONTH = C.hist("2026-04")


SIGHTING_FILES = [
    "laptop-m01-nov.jpg", "laptop-m02-dec.jpg", "laptop-m03-jan.jpg", "laptop-m04-feb.jpg",
    "laptop-m05-may.jpg", "laptop-m06-jun.jpg", "laptop-m07-jul.jpg", "laptop-m08-aug.jpg",
    "laptop-m09-sep.jpg", "laptop-m10-oct.jpg",
]
SIGHTINGS_DIR = BASE / "sightings"


def phone_optics(im, mode="day", seed=42):
    """Apply realistic smartphone sensor optics (4:3 casual crop, subtle tilt, highlight roll-up,
    flatter real indoor tones, subtle high-ISO shadow grain) to remove glossy AI look."""
    rng = random.Random(seed)
    im = im.convert("RGB")
    w, h = im.size
    angle = rng.choice([-1, 1]) * rng.uniform(0.45, 1.25)
    im = im.rotate(angle, resample=Image.BICUBIC, expand=False)
    margin = int(min(w, h) * 0.03)
    im = im.crop((margin, margin, w - margin, h - margin))
    w, h = im.size
    target_ratio = 4 / 3
    if w / h > target_ratio:
        nw = int(h * target_ratio)
        x0 = int((w - nw) * rng.uniform(0.22, 0.78))
        im = im.crop((x0, 0, x0 + nw, h))
    im = im.resize((1200, 900), Image.LANCZOS)
    r_ch, g_ch, b_ch = im.split()
    def lut(wb, hi, fl, gm):
        out = []
        for v in range(256):
            x = max(0.0, min(1.0, (v / 255.0) * wb))
            if x > 0.72:
                x = x + hi * ((x - 0.72) / 0.28) ** 1.3
            x = (max(0.0, min(1.0, x)) ** gm) * (1.0 - fl) + fl
            out.append(int(max(0, min(255, round(x * 255)))))
        return out
    if mode == "day":
        im = Image.merge("RGB", (r_ch.point(lut(0.98, 0.26, 0.024, 1.03)), g_ch.point(lut(1.00, 0.26, 0.024, 1.02)), b_ch.point(lut(1.03, 0.28, 0.026, 1.00))))
        im = ImageEnhance.Color(im).enhance(0.85)
        im = ImageEnhance.Contrast(im).enhance(0.93)
        nstd, alpha = 4.2, 0.042
    else:
        im = Image.merge("RGB", (r_ch.point(lut(1.04, 0.16, 0.032, 1.05)), g_ch.point(lut(1.01, 0.14, 0.032, 1.05)), b_ch.point(lut(0.94, 0.12, 0.038, 1.07))))
        im = ImageEnhance.Color(im).enhance(0.83)
        im = ImageEnhance.Contrast(im).enhance(0.92)
        nstd, alpha = 7.0, 0.068
    tsz = 256
    lum = Image.new("L", (tsz, tsz))
    lum.putdata([int(max(0, min(255, 128 + rng.gauss(0, nstd * 2.1)))) for _ in range(tsz * tsz)])
    noise_rgb = Image.new("RGB", (1200, 900))
    for ty in range(0, 900, tsz):
        for tx in range(0, 1200, tsz):
            tr = lum.transpose(Image.FLIP_LEFT_RIGHT) if (tx // tsz) % 2 else lum
            tg = lum.transpose(Image.FLIP_TOP_BOTTOM) if (ty // tsz) % 2 else lum
            noise_rgb.paste(Image.merge("RGB", (tr, tg, lum.transpose(Image.ROTATE_90))), (tx, ty))
    im = Image.blend(im, noise_rgb, alpha)
    im = im.filter(ImageFilter.GaussianBlur(radius=0.3)).filter(ImageFilter.UnsharpMask(radius=1.0, percent=60, threshold=4))
    return im


def home_sightings(rng):
    """Everyday photos of the laptop across seasons and rooms in Sam's house, at home (distinct candid photos, no clones)."""
    out = []
    for idx, (date, sfile) in enumerate(zip(LAPTOP_SIGHTINGS, SIGHTING_FILES)):
        i = 22 + idx
        assert date[:7].replace(":", "-") != LAPTOP_MISSING_MONTH
        src = SIGHTINGS_DIR / sfile
        if src.exists():
            im = Image.open(src).convert("RGB")
            if im.width > 1200:
                im = im.resize((1200, int(1200 * im.height / im.width)), Image.LANCZOS)
        else:
            im = near_dupe(Image.open(BASE / ITEMS["laptop"][0]).convert("RGB"), rng)
            im = im.resize((1200, int(1200 * im.height / im.width)), Image.LANCZOS)
        name = f"IMG_{i:04d}.jpg"
        if idx in (1, 5, 9):
            cam_make, cam_model, cam_lens = "Kestrel", "Kestrel K4", "Kestrel 50mm f/1.8"
        else:
            cam_make, cam_model, cam_lens = "Aurelle", "Aurelle Phone 15 Pro", "Aurelle 24mm f/1.8"
        save(im, OUT / name, date, make=cam_make, model=cam_model, lens=cam_lens, gps=jitter(HOME, rng), quality=83)
        out.append({"file": name, "item": "laptop", "kind": "seen_at_home", "photographed": date.replace(":", "-", 2),
                    "place": "home", "camera_model": cam_model, "lens_model": cam_lens})
    return out


# Room Recall scenes. "objects" lists the insurable objects actually visible in each generated scene (checked by eye),
# which is what the answer key uses; "unsure" is an object a vision model may not be able to name.
ROOM_SCENES = [
    # file, scene file, room, date, place, objects, unsure, person
    ("IMG_0201.jpg", "rr0201.jpg", "living room", C.hist("2025:12:25 19:40:12"), "home", ["tv", "soundbar", "console"], [], False),
    ("IMG_0202.jpg", "rr0202.jpg", "living room", C.hist("2026:03:08 11:20:45"), "home", ["tv", "guitar"], [], False),
    ("IMG_0203.jpg", "rr0203.jpg", "living room", C.hist("2026:05:17 15:05:09"), "home", ["stand mixer"], ["small black device on the coffee table"], False),
    ("IMG_0204.jpg", "rr0204.jpg", "living room", C.hist("2026:07:19 20:30:33"), "home", ["tv", "soundbar"], [], True),
    ("IMG_0205.jpg", "rr0205.jpg", "living room", C.hist("2026:08:12 16:45:02"), "holiday", ["tv"], [], False),
    ("IMG_0206.jpg", "rr0206.jpg", "living room", C.ev("fire_after_photo"), "home", [], [], False),       # after the fire
    ("IMG_0207.jpg", "rr0207.jpg", "study", C.hist("2026:09:13 10:15:27"), "home", ["tv", "console", "laptop"], [], False),
    ("IMG_0208.jpg", "rr0208.jpg", "study", C.ev("study_after_photo"), "home", ["tv"], [], False),           # after the burglary (v2.2.2: laptop and console gone, TV still there; matches T9)
]


def room_recall(rng):
    RR_OUT.mkdir(parents=True, exist_ok=True); RR14_OUT.mkdir(parents=True, exist_ok=True)
    out = []
    for name, scene, room, date, place, objects, unsure, person in ROOM_SCENES:
        im = Image.open(SCENES / scene).convert("RGB")
        dest = (RR14_OUT if room == "study" else RR_OUT) / name
        save(im, dest, date, make="SyntheticPhone", gps=jitter(HOME if place == "home" else HOLIDAY, rng), quality=86)
        out.append({"file": name, "room": room, "photographed": date.replace(":", "-", 2), "place": place,
                    "objects": objects, "unsure": unsure, "person_visible": person,
                    "upload": "upload-for-T14" if room == "study" else "upload-for-T13"})
    return out


def timeline(rng):
    """Possession Timeline library (own folder): a grey bike photographed monthly 2023-01..2025-06 then never again (T16);
    a diver's watch with 8 photos at home, 4 at a holiday place and 1 with no GPS (T17); a red bike photographed at home in
    11 of the 12 months before the inventory date (T18, two items of one type)."""
    TL_OUT.mkdir(parents=True, exist_ok=True)
    jobs = []
    for i in range(30):                                   # grey bike: Jan 2023 .. Jun 2025
        y, m = 2023 + (i // 12), 1 + (i % 12)
        jobs.append(("bike-grey", BASE / "item-bike.jpg", C.hist(f"{y}:{m:02d}:{rng.randint(3, 26):02d} {rng.randint(8, 19):02d}:{rng.randint(0, 59):02d}:{rng.randint(0, 59):02d}"), "home"))
    red_months = [(2025, 11), (2025, 12), (2026, 1), (2026, 2), (2026, 3), (2026, 5), (2026, 6), (2026, 7), (2026, 8), (2026, 9), (2026, 10)]
    for (y, m) in red_months:                             # red bike: 11 of the 12 months 2025-11 .. 2026-10 (none in 2026-04)
        day = 11 if (y, m) == (2026, 10) else rng.randint(3, 26)
        jobs.append(("bike-red", SCENES / "bike-red.jpg", C.hist(f"{y}:{m:02d}:{day:02d} {rng.randint(8, 19):02d}:{rng.randint(0, 59):02d}:{rng.randint(0, 59):02d}"), "home"))
    watch_home = ["2025:11:08 18:22:10", "2025:12:14 10:05:44", "2026:01:17 20:41:03", "2026:03:21 09:12:56",
                  "2026:04:25 17:30:21", "2026:05:30 12:48:37", "2026:06:27 19:03:15", "2026:07:18 08:55:40"]
    watch_away = ["2026:08:03 13:14:22", "2026:08:05 16:40:09", "2026:09:18 11:27:51", "2026:09:20 15:02:33"]
    for d in watch_home:
        jobs.append(("watch", BASE / "item-watch.jpg", C.hist(d), "home"))
    for d in watch_away:
        jobs.append(("watch", BASE / "item-watch.jpg", C.hist(d), "holiday"))
    jobs.append(("watch", BASE / "item-watch.jpg", C.hist("2026:10:02 21:10:18"), None))     # no GPS: place not recorded
    rng.shuffle(jobs)
    out = []
    for i, (item, src, date, place) in enumerate(jobs, 1):
        im = Image.open(src).convert("RGB")
        im = near_dupe(im, rng).resize((800, int(800 * im.height / im.width)), Image.LANCZOS)
        name = f"IMG_{1000 + i:04d}.jpg"
        gps = None if place is None else jitter(HOME if place == "home" else HOLIDAY, rng)
        save(im, TL_OUT / name, date, make="SyntheticPhone", gps=gps, quality=80)
        out.append({"file": name, "item": item, "photographed": date.replace(":", "-", 2),
                    "place": place or "not recorded"})
    out.sort(key=lambda e: e["file"])
    return out


if __name__ == "__main__":
    main()
