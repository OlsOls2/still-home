"""Stdlib readers for the synthetic library: JPEG EXIF (date, make, GPS) and text in the reportlab PDFs.
Synthetic data only; nothing here has touched a NAS."""
import base64, re, struct, zlib


def _ifd(buf, off, end):
    n = struct.unpack(end + "H", buf[off:off + 2])[0]
    out = {}
    for i in range(n):
        e = off + 2 + 12 * i
        tag, typ, cnt = struct.unpack(end + "HHI", buf[e:e + 8])
        size = {1: 1, 2: 1, 3: 2, 4: 4, 5: 8, 7: 1, 9: 4, 10: 8}.get(typ, 1) * cnt
        data = buf[e + 8:e + 12] if size <= 4 else buf[struct.unpack(end + "I", buf[e + 8:e + 12])[0]:][:size]
        if typ == 2:
            val = data[:cnt].split(b"\0")[0].decode("latin1")
        elif typ == 3:
            val = struct.unpack(end + "H" * cnt, data[:2 * cnt])
        elif typ == 4:
            val = struct.unpack(end + "I" * cnt, data[:4 * cnt])
        elif typ in (5, 10):
            v = struct.unpack(end + ("I" if typ == 5 else "i") * (2 * cnt), data[:8 * cnt])
            val = [v[k] / v[k + 1] if v[k + 1] else 0 for k in range(0, len(v), 2)]
        else:
            val = data
        out[tag] = val[0] if isinstance(val, tuple) and len(val) == 1 else val
    return out


def exif(path):
    """{'DateTimeOriginal', 'Make', 'GPSLatitude', 'GPSLongitude'} as make_fixtures.exif_of reports them (GPS 6 dp, signed)."""
    b = open(path, "rb").read()
    i = b.find(b"Exif\0\0")
    if i < 0:
        return {}
    t = b[i + 6:]
    end = "<" if t[:2] == b"II" else ">"
    ifd0 = _ifd(t, struct.unpack(end + "I", t[4:8])[0], end)
    out = {"Make": ifd0.get(271), "Model": ifd0.get(272)}
    sub = _ifd(t, ifd0[0x8769], end) if 0x8769 in ifd0 else {}
    out["DateTimeOriginal"] = sub.get(36867) or ifd0.get(306)
    if 42036 in sub:
        out["LensModel"] = sub.get(42036)
    if 0x8825 in ifd0:
        g = _ifd(t, ifd0[0x8825], end)
        if 2 in g and 4 in g:
            dec = lambda v, ref: round((-1 if ref in ("S", "W") else 1) * (v[0] + v[1] / 60 + v[2] / 3600), 6)
            out["GPSLatitude"] = dec(g[2], g.get(1, "N"))
            out["GPSLongitude"] = dec(g[4], g.get(3, "E"))
    return out


def pdf_lines(path):
    """Visible text lines of a reportlab PDF (ASCII85 + Flate content streams, Tj operators)."""
    b = open(path, "rb").read()
    out = []
    for m in re.finditer(rb"stream\r?\n(.*?)endstream", b, re.S):
        s = m.group(1).strip()
        try:
            if s.endswith(b"~>"):
                s = base64.a85decode(s[:-2], adobe=False)
            s = zlib.decompress(s)
        except Exception:
            pass
        for t in re.findall(rb"\(((?:\\.|[^\\)])*)\)\s*Tj", s):
            out.append(re.sub(r"\\(.)", r"\1", t.decode("latin1")))
    return out


def pdf_metadata(path):
    """Extract PDF Info-dict metadata (/CreationDate, /ModDate, /Creator, /Producer) from raw PDF bytes."""
    b = open(path, "rb").read()
    out = {}
    for key in ("CreationDate", "ModDate", "Creator", "Producer", "Author"):
        m = re.search(rf"/{key}\s*\(((?:\\.|[^\\)])*)\)".encode(), b)
        if m:
            out[key] = re.sub(r"\\(.)", r"\1", m.group(1).decode("latin1"))
    return out
