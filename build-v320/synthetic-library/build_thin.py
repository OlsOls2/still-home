#!/usr/bin/env python3
"""Build the deliberately THIN judge-style library for test day (round 15, v3.2.0). Synthetic data only.

Run after generate.py and make_photos.py (it copies their output):
    python3 generate.py [--as-of D] && python3 make_photos.py [--as-of D] && python3 build_thin.py

Writes out/upload-thin/ with three variants, each a folder tree to upload as-is into an EMPTY NAS account
(or a fresh user's home folder), never next to the main synthetic library, or it is not thin:
  thin-full/      Photos/Thin/IMG_0301..0308.jpg (8 photos of 7 items, GPS stripped)
                  Documents/Receipts/r01-northgate-2024-03-09.pdf, r07-tv-2024-11-29.pdf (2 receipts). No policy.
  photos-only/    the same 8 photos, no documents.                                  -> T41
  receipts-only/  the same 2 receipts, no photos.                                   -> T42
  MANIFEST.json   source file, item, camera date and sha256 of every file; the expected outcomes.
Photos are re-saved from out/nas/Photos/Home with the GPS IFD removed and every other EXIF field kept
(DateTimeOriginal, DateTime, Model), JPEG tables kept (quality="keep"); receipts are byte copies.
The build is reproducible (same inputs, same sha256) and happens in a temp dir moved into place only when complete.
Expected outcomes are in references/validation.md T40-T42 and repo/round2/test-plan.md step 7 (optional).
"""
import hashlib, json, os, shutil, sys, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SRC_PH = os.path.join(OUT, "nas", "Photos", "Home")
SRC_RC = os.path.join(OUT, "nas", "Documents", "Receipts")
DEST = os.path.join(OUT, "upload-thin")
GPS_IFD, EXIF_IFD = 0x8825, 0x8769

# (new name, source photo, item) - one photo per item, plus the laptop's serial label (same capture session)
PHOTOS = [("IMG_0301.jpg", "IMG_0019.jpg", "laptop"), ("IMG_0302.jpg", "IMG_0011.jpg", "laptop (serial label)"),
          ("IMG_0303.jpg", "IMG_0018.jpg", "tv"), ("IMG_0304.jpg", "IMG_0017.jpg", "guitar"),
          ("IMG_0305.jpg", "IMG_0013.jpg", "camera"), ("IMG_0306.jpg", "IMG_0012.jpg", "console"),
          ("IMG_0307.jpg", "IMG_0020.jpg", "bike"), ("IMG_0308.jpg", "IMG_0009.jpg", "tablet")]
RECEIPTS = [("r01-northgate-2024-03-09.pdf", "laptop", "2,199.00 GBP"), ("r07-tv-2024-11-29.pdf", "tv", "899.00 GBP")]

EXPECTED = {
    "thin-full (T40)": {
        "path": "E10 said once (no positions); no home-place question; Step H skipped (gps_fields: none); first proof and sweep run",
        "items": 7, "receipts_matched": 2,
        "tonight_check": "If your home burned tonight, you could prove £3,098.00 for 2 of 7 items.",
        "per_item": "Photographed in 1 of 12 months (place not recorded)",
        "proof_score": "29% (2 of 7 items with both proofs)",
        "no_receipt_line": "Receipt: none found on your NAS yet. A card statement line or the shop's order history also shows value.",
        "never": ["£0.00 for 0 of", "a position or street", "a price estimate", "within limit", "a limit line (no policy read)"]},
    "photos-only (T41)": {
        "path": "E2 photos-only Tonight Check",
        "tonight_check": "You can show you own 7 items from your photos. None has value proof on the NAS yet.",
        "proof_score": "Proof Score 0% today. It counts items with both proofs; each receipt you save adds one.",
        "first_action": "Save the receipt or order email for your [first-proof item] as a PDF (Proof Score 0% → 14%)",
        "then": "Receipts often sit in email: save them as PDFs into a NAS folder and I'll match them next time.",
        "never": ["£0.00 for 0 of 7", "£0", "a price estimate"]},
    "receipts-only (T42)": {
        "path": "E1 after every fallback (other search words, find type image, meta, vision), then the receipts-only Tonight Check",
        "e1": "I couldn't find photos of valuables on this NAS[, and photo search is still indexing]. Nothing has changed.",
        "tonight_check": "Your receipts show £3,098.00 for 2 items (place not recorded). None has a photo on the NAS yet, so ownership is the gap.",
        "actions": "photograph the laptop and the television, with any serial label (Proof Score 0% → 100%)",
        "never": ["£0.00 for 0 of", "a photo or date invented for an item", "seen at home"]},
}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def strip_gps(src, dst):
    im = Image.open(src)
    ex = im.getexif()
    ex.get_ifd(EXIF_IFD)            # load the Exif IFD so DateTimeOriginal is written back
    if GPS_IFD in ex:
        del ex[GPS_IFD]
    im.save(dst, "JPEG", exif=ex.tobytes(), quality="keep")
    chk = Image.open(dst).getexif()
    assert GPS_IFD not in chk and not chk.get_ifd(GPS_IFD), f"GPS left in {dst}"
    dto = chk.get_ifd(EXIF_IFD).get(0x9003) or chk.get(306)
    assert dto, f"capture date lost in {dst}"
    return dto


def main():
    for _, s, _ in PHOTOS:
        if not os.path.exists(os.path.join(SRC_PH, s)):
            sys.exit(f"missing {s}: run generate.py and make_photos.py first")
    tmp = tempfile.mkdtemp(prefix="upload-thin-", dir=OUT)
    man = {"note": "Synthetic data only. Upload one variant at a time into an empty NAS account. No policy in any variant.",
           "variants": {}, "expected": EXPECTED}
    try:
        for variant, ph, rc in (("thin-full", True, True), ("photos-only", True, False), ("receipts-only", False, True)):
            files = []
            if ph:
                d = os.path.join(tmp, variant, "Photos", "Thin"); os.makedirs(d)
                for new, s, item in PHOTOS:
                    dto = strip_gps(os.path.join(SRC_PH, s), os.path.join(d, new))
                    files.append({"file": f"Photos/Thin/{new}", "source": f"nas/Photos/Home/{s}", "item": item,
                                  "camera_date": dto, "gps": "removed", "sha256": sha(os.path.join(d, new))})
            if rc:
                d = os.path.join(tmp, variant, "Documents", "Receipts"); os.makedirs(d)
                for f, item, total in RECEIPTS:
                    shutil.copyfile(os.path.join(SRC_RC, f), os.path.join(d, f))
                    files.append({"file": f"Documents/Receipts/{f}", "source": f"nas/Documents/Receipts/{f}", "item": item,
                                  "total": total, "sha256": sha(os.path.join(d, f))})
            man["variants"][variant] = files
        with open(os.path.join(tmp, "MANIFEST.json"), "w") as fh:
            json.dump(man, fh, indent=1, ensure_ascii=False); fh.write("\n")
        if os.path.exists(DEST):
            shutil.rmtree(DEST)
        os.rename(tmp, DEST)
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True); raise
    n = sum(len(v) for v in man["variants"].values())
    print(f"out/upload-thin: 3 variants, {n} files; GPS removed from every photo; MANIFEST.json written")


if __name__ == "__main__":
    main()
