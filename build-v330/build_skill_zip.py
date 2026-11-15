"""Deterministic v3.2.0 skill ZIP (round 15). Run from /workspace/work/ugreen. No README, no CHANGES inside the ZIP."""
import zipfile, os
SRC="build-v320/home-inventory-claim-pack"; OUT="build-v320/home-inventory-claim-pack.zip"; TS=(2026,11,15,12,0,0)
names=["home-inventory-claim-pack/","home-inventory-claim-pack/SKILL.md","home-inventory-claim-pack/references/"]+[
 "home-inventory-claim-pack/references/"+f for f in sorted(os.listdir(SRC+"/references"))]
with zipfile.ZipFile(OUT,"w") as z:
    for n in names:
        zi=zipfile.ZipInfo(n,TS); zi.create_system=3
        if n.endswith("/"): zi.external_attr=(0o40755<<16)|0x10; zi.compress_type=zipfile.ZIP_STORED; z.writestr(zi,b"")
        else: zi.external_attr=0o644<<16; zi.compress_type=zipfile.ZIP_DEFLATED; z.writestr(zi,open(SRC+"/"+n.split("/",1)[1],"rb").read())
print(len(names))
