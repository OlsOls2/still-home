"""Rebuild the Skill ZIP reproducibly (fixed timestamps, fixed order). Usage: python3 build_zip_v300.py <skill dir> <out zip>"""
import sys, zipfile, os
src, out = sys.argv[1], sys.argv[2]
TS = (2026, 11, 7, 12, 0, 0)
root = "home-inventory-claim-pack/"
order = [root, root + "SKILL.md", root + "references/"] + sorted(root + "references/" + f for f in os.listdir(os.path.join(src, "references")))
with zipfile.ZipFile(out, "w") as z:
    for name in order:
        zi = zipfile.ZipInfo(name, TS); zi.create_system = 3
        if name.endswith("/"):
            zi.external_attr = (0o40755 << 16) | 0x10; zi.compress_type = zipfile.ZIP_STORED
            z.writestr(zi, b"")
        else:
            zi.external_attr = 0o644 << 16; zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, open(os.path.join(src, name[len(root):]), "rb").read(), compresslevel=6)
