"""Deterministic v3.3.0 skill ZIP builder. Run from still-home repo root."""
import os
import zipfile

SRC = "build-v331/home-inventory-claim-pack"
OUT = "build-v331/home-inventory-claim-pack.zip"
TS = (2026, 11, 27, 12, 0, 0)

names = [
    "home-inventory-claim-pack/",
    "home-inventory-claim-pack/SKILL.md",
    "home-inventory-claim-pack/references/",
] + [
    "home-inventory-claim-pack/references/" + f
    for f in sorted(os.listdir(SRC + "/references"))
]

with zipfile.ZipFile(OUT, "w") as z:
    for n in names:
        zi = zipfile.ZipInfo(n, TS)
        zi.create_system = 3
        if n.endswith("/"):
            zi.external_attr = (0o40755 << 16) | 0x10
            zi.compress_type = zipfile.ZIP_STORED
            z.writestr(zi, b"")
        else:
            zi.external_attr = 0o644 << 16
            zi.compress_type = zipfile.ZIP_DEFLATED
            with open(SRC + "/" + n.split("/", 1)[1], "rb") as f:
                z.writestr(zi, f.read())

print(f"Built {OUT}: {len(names)} entries, {os.path.getsize(OUT)} bytes")
