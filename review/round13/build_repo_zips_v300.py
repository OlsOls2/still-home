"""Round 13 copy of review/round12/build_repo_zips_v300.py (only change: UPLOAD-ORDER from review/round13/). Rebuild home-inventory-claim-pack-repo.zip and test-day-nas-files.zip for v3.0.0, reproducibly (round 12; adapted from review/round8/build_repo_zips_v230.py).
Order/attributes follow the v2.3.0 archives (backup in review/round12/backup/). Entries whose source no longer exists are
dropped; new repo files (not gitignored) are inserted after their sorted predecessor. Unchanged files keep old timestamps,
changed/new get 2026-11-07 12:00. Run from /workspace/work/ugreen."""
import zipfile, os
NEW_TS = (2026, 11, 7, 12, 0, 0)
B = "review/round12/backup/"

def rebuild(old_zip, out_zip, source_of, wanted=None):
    old = zipfile.ZipFile(old_zip); infos = old.infolist(); oi = {i.filename: i for i in infos}
    order = [i.filename for i in infos if os.path.exists(source_of(i.filename))]
    if wanted:
        for n in sorted(set(wanted) - set(order)):
            prev = max([o for o in order if o < n], default=None)
            order.insert(order.index(prev) + 1 if prev else 0, n)
    with zipfile.ZipFile(out_zip, "w") as z:
        for name in order:
            data = b"" if name.endswith("/") else open(source_of(name), "rb").read()
            o = oi.get(name)
            same = o is not None and (name.endswith("/") or old.read(name) == data)
            zi = zipfile.ZipInfo(name, o.date_time if same else NEW_TS)
            if o is not None:
                zi.create_system, zi.external_attr, zi.compress_type = o.create_system, o.external_attr, o.compress_type
            elif name.endswith("/"):
                zi.create_system = 3; zi.external_attr = (0o40755 << 16) | 0x10; zi.compress_type = zipfile.ZIP_STORED
            else:
                zi.create_system = 3; zi.external_attr = 0o644 << 16; zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, data)
    return len(order)

def repo_tree():
    out = []
    for r, ds, fs in os.walk("repo"):
        ds[:] = sorted(d for d in ds if d != "__pycache__")
        rel = os.path.relpath(r, "repo")
        if rel.startswith("round2/synthetic-library/out"): continue
        if rel != ".": out.append(rel + "/")
        out += [os.path.normpath(os.path.join(rel, f)) for f in sorted(fs)]
    return out
src = lambda n: "repo/" + n
print("repo zip entries", rebuild(B + "home-inventory-claim-pack-repo.zip", "home-inventory-claim-pack-repo.zip", src, repo_tree()))

SL = "repo/round2/synthetic-library/out/"
def td_source(name):
    if name == "UPLOAD-ORDER.txt": return "review/round13/UPLOAD-ORDER-v3.0.0.txt"
    if name.startswith("nas-home/"): return SL + "nas/" + name[len("nas-home/"):]
    return SL + name
print("test-day zip entries", rebuild(B + "test-day-nas-files.zip", "test-day-nas-files.zip", td_source))
