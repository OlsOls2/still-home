"""Rebuild home-inventory-claim-pack-repo.zip and test-day-nas-files.zip for v2.2.2, reproducibly.
Entry order and attributes follow the v2.2.1 archives (backup in review/round6/backup/); unchanged files keep their
old timestamps, changed or new files get 2026-11-05 19:00. Run from /workspace/work/ugreen."""
import zipfile, os
NEW_TS = (2026, 11, 5, 19, 0, 0)
B = "review/round6/backup/"

def rebuild(old_zip, out_zip, source_of, extra_after=None):
    old = zipfile.ZipFile(old_zip)
    infos = old.infolist()
    order = [i.filename for i in infos]
    if extra_after:
        for anchor, new in extra_after:
            k = order.index(anchor) + 1
            for n in new:
                order.insert(k, n); k += 1
    oi = {i.filename: i for i in infos}
    with zipfile.ZipFile(out_zip, "w") as z:
        for name in order:
            src = source_of(name)
            data = b"" if name.endswith("/") else open(src, "rb").read()
            o = oi.get(name)
            same = o is not None and (name.endswith("/") or old.read(name) == data)
            zi = zipfile.ZipInfo(name, o.date_time if same else NEW_TS)
            if o is not None:
                zi.create_system, zi.external_attr, zi.compress_type = o.create_system, o.external_attr, o.compress_type
            else:
                zi.create_system = 3; zi.external_attr = 0o644 << 16; zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, data)
    return len(order)

n = rebuild(B + "home-inventory-claim-pack-repo.zip", "home-inventory-claim-pack-repo.zip", lambda n: "repo/" + n)
print("repo zip entries", n)

SL = "repo/round2/synthetic-library/out/"
def td_source(name):
    if name == "UPLOAD-ORDER.txt":
        return "review/round6/UPLOAD-ORDER-v2.2.2.txt"
    if name.startswith("nas-home/"):
        return SL + "nas/" + name[len("nas-home/"):]
    return SL + name
new_photos = []
n = rebuild(B + "test-day-nas-files.zip", "test-day-nas-files.zip", td_source)
print("test-day zip entries", n)
