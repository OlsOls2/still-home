# Sam's House — Floorplan & Visual Continuity Bible (Open Synthetic Benchmark)

**Purpose:** Ensure every synthetic photo in the Still Home Round 2 benchmark comes from one architecturally consistent, photorealistic UK 2-bedroom Victorian mid-terrace home — zero cropped clones, zero real people/PII, zero third-party logos, and genuine seasonal/lighting variation across 12 months.

---

## 1. Real Architectural Floorplan (UK 2-Bed Victorian Mid-Terrace, ~74 m²)

```text
GROUND FLOOR (~4.8m wide x 9.5m deep)
+---------------------------------------------------+
|                  REAR GARDEN                      |
|      (Timber fence, greenery, patio door)         |
+------------------------+--------------------------+
|  REAR KITCHEN OUTRIGGER|   REAR GARDEN DOOR       |
|  (3.0m x 2.4m)         |   + OPEN LIVING AREA     |
|  Cream shaker units,   |   (3.5m x 4.2m)          |
|  dark walnut floor,    |   Warm oak laminate,     |
|  oak-effect worktop,   |   grey woven rug,        |
|  RED STAND MIXER on    |   GREY FABRIC 3-SEAT     |
|  peninsula counter     |   SOFA, oak coffee table |
+------------------------+                          |
|  LIVING ROOM FRONT     |   CHIMNEY BREAST WALL    |
|  (3.5m x 4.0m)         |   55" matte-black TV,    |
|  Front bay window,     |   oak low TV console,    |
|  white radiator,       |   BLACK SOUNDBAR,        |
|  white Strat-style     |   white handheld console |
|  ELECTRIC GUITAR in    |   on coffee table        |
|  alcove on stand       |                          |
+------------------------+--------------------------+
|                 ENTRANCE HALLWAY (1.1m)           |
|                 Stairs up | Teal bike by wall     |
+---------------------------------------------------+
                     FRONT DOOR

FIRST FLOOR
+---------------------------------------------------+
|  FRONT STUDY / HOME OFFICE (4.5m x 3.4m)          |
|  Large white 2-over-2 wooden sash window looking  |
|  across to UK brick Victorian bay-window houses.  |
|  Warm off-white plaster walls, beige curtains,    |
|  white panel radiator under window.               |
|  RECLAIMED-PINE DESK in front of sash window;     |
|  beige fabric swivel chair; cream ceramic mug.    |
|  Right alcove: white fitted shelves with books,   |
|  wall-mounted black monitor/TV, oak cabinet.      |
+------------------------+--------------------------+
|  REAR BEDROOM          |  FAMILY BATHROOM         |
+------------------------+--------------------------+
```

---

## 2. Visual Anchor References (Existing Canonical Photos)

All newly generated photos MUST condition on these exact anchors so walls, windows, furniture, floorboards, and objects match across the entire 12-month library:

1. **Study Anchor A (Close Desk):** `photos-base/item-laptop.jpg` — worn reclaimed-pine desk, white sash window overlooking brick UK terraced houses, beige curtain, cream mug, matte-silver unbranded 14" laptop with subtle dark bezel.
2. **Study Anchor B (Wide Room):** `photos-base/scenes/rr0207.jpg` — wider view of the same study showing desk, laptop, white handheld console, beige swivel chair, right-hand alcove shelves, wall-mounted black TV, oak cabinet.
3. **Living Room / Kitchen Anchor A (Rear View):** `photos-base/scenes/rr0203.jpg` — grey textured 3-seat fabric sofa, oak coffee table, woven grey rug, warm oak floor, white garden door on left, cream shaker kitchen outrigger ahead with dark floor and red stand mixer on peninsula.
4. **Living Room Anchor B (TV & Guitar Wall):** `photos-base/scenes/rr0202.jpg` — warm light-grey walls, matte-black wall-mounted 55" TV, oak low media console with pothos plant and books, Polar-white electric guitar on black floor stand, grey sofa edge on right.

---

## 3. Consistent Object & Camera Controls (Zero Third-Party Logos)

- **Laptop (14-inch Aurelle Pro):** Matte brushed silver unbranded aluminium laptop, dark thin screen bezel, UK keyboard layout, zero logos on lid or palmrest.
- **TV (55-inch Lumora QLED):** Thin matte-black bezel, wall-mounted over oak low media console, zero brand emblem.
- **Soundbar (Unlisted Room Recall item #1):** Matte-black rectangular bar sitting directly on the oak media console beneath the wall-mounted TV.
- **Stand Mixer (Unlisted Room Recall item #2):** Glossy deep-red tilt-head stand mixer with stainless-steel bowl sitting on the kitchen peninsula worktop (exact match to `rr0203.jpg`).
- **Electric Guitar (Halden S-Series):** Polar-white solid-body electric guitar with white pickguard, rosewood fretboard, unbranded natural headstock, on black A-frame floor stand.
- **Handheld Console (Pivot OLED):** White matte grips / black side controllers, thin OLED screen, zero logos.
- **EXIF Ghost-Gear Devices (baked into photo EXIF, zero logos in image):**
  - Primary Camera: `Make=Kestrel`, `Model=Kestrel K4`, `LensModel=Kestrel 50mm f/1.8` (matches `r02` camera £2,399 & `s01` 50mm lens £449!).
  - Everyday Phone: `Make=Aurelle`, `Model=Aurelle Phone 15 Pro` (proves Sam's unphotographed smartphone via EXIF Ghost-Gear!).

---

## 4. Photography Style Rules (Real Unstyled UK Smartphone DNA — Anti-AI-Gloss)

Studied directly from real UK smartphone interior snapshots (avoiding "Pinterest / Airbnb / cinema bokeh" AI tells):

- **Lens & Framing:** Real **4:3 smartphone 0.5x ultra-wide or 1x wide** (14–24mm equiv) — NOT 16:9 movie widescreen. Standing eye-level or lounging POV with slightly tilted verticals, doorway edges or half-open door intruding at frame edges, awkward off-center framing.
- **Deep Phone Depth-of-Field:** Sharp focus from 1 ft foreground to the far wall — **ZERO DSLR portrait bokeh**.
- **Unflattering Real Lighting:** Mixed conflicting light temperatures (harsh overhead ceiling light + warm corner floor lamp + dark reflective night window glass showing the ceiling light reflection, or blown-out white UK overcast daytime window). Blown bulb bloom, zero cinematic golden-hour glow or HDR color grading.
- **Real Unstyled Clutter (NOT "styled props"):**
  - Laptop sitting casually on a crumpled sofa throw or messy desk with a **dark/off screen** (not glowing scenic stock wallpaper!).
  - Tucked-away items in awkward corners (guitars leaning behind a floor lamp, headphones tossed in a canvas basket, controllers & tangled black power cables near a white UK wall socket).
  - Everyday lived-in mess: half-empty glasses & bottles on a scuffed pine table, random takeaway box/tissues, keys tossed down, crumpled throw blanket, slightly crooked prints, scuffed skirting boards.
- **Sensor Physics (`phone_optics()`):** 4:3 crop, subtle handheld tilt, dynamic-range highlight clip, flatter slightly muted indoor tones, subtle shadow high-ISO luminance/chroma grain, and authentic 4:2:0 JPEG compression.
- **Hard Exclusions:** NO human faces, NO readable personal letters/mail/banking screens, NO car number plates, NO real brand logos (Apple, Sony, Nintendo, Samsung, KitchenAid, Fender, Dyson, etc.).
