"""Still Home v4 Devpost images: editorial direction (round 10).
Renders HTML with Fraunces / Inter / IBM Plex Mono via headless Chromium.
All text, numbers and UI are code; the only generated image is a non-informational
living-room photo (img/src/photo-living-room.png)."""
import pathlib, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
F = (ROOT / "fonts").as_uri()
PHOTO = (ROOT / "img/src/photo-living-room.png").as_uri()
OUT = ROOT / "img"
BUILD = ROOT / "build_v4"; BUILD.mkdir(exist_ok=True)

CSS = f"""
@font-face{{font-family:'Fraunces';src:url('{F}/Fraunces.ttf');font-weight:100 900;}}
@font-face{{font-family:'Fraunces';src:url('{F}/Fraunces-Italic.ttf');font-weight:100 900;font-style:italic;}}
@font-face{{font-family:'Inter';src:url('{F}/Inter.ttf');font-weight:100 900;}}
@font-face{{font-family:'Plex';src:url('{F}/IBMPlexMono-Regular.ttf');font-weight:400;}}
@font-face{{font-family:'Plex';src:url('{F}/IBMPlexMono-Medium.ttf');font-weight:500;}}
@font-face{{font-family:'Plex';src:url('{F}/IBMPlexMono-SemiBold.ttf');font-weight:600;}}
:root{{
 --paper:#F4EFE6; --oat:#EBE3D4; --card:#FBF8F2; --ink:#1C1B19; --ink2:#5E584E; --ink3:#766F63;
 --rule:#D8CEBC; --forest:#1F4D3A; --forest2:#2E6A50; --ftint:#DDE7DD;
 --ochre:#8A5A12; --otint:#F2E1BE; --brick:#9E3B26; --btint:#F3D8CD;
}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1500px;height:1000px;overflow:hidden}}
body{{background:var(--paper);color:var(--ink);font-family:Inter;font-feature-settings:'tnum' 1,'cv11' 1;
 -webkit-font-smoothing:antialiased;position:relative}}
body::after{{content:'';position:absolute;inset:0;pointer-events:none;opacity:.35;mix-blend-mode:multiply;
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .32 0 0 0 .09 0'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)'/%3E%3C/svg%3E");}}
.serif{{font-family:Fraunces;font-variation-settings:'SOFT' 50,'WONK' 0,'opsz' 144;letter-spacing:-.01em}}
.mono{{font-family:Plex}}
.kicker{{font-family:Plex;font-weight:500;font-size:16px;letter-spacing:.14em;text-transform:uppercase;color:var(--forest)}}
.chip{{display:inline-flex;align-items:center;gap:8px;height:30px;padding:0 13px 0 11px;border-radius:999px;
 font:600 16px/1 Inter;letter-spacing:.005em;white-space:nowrap}}
.chip::before{{content:'';width:7px;height:7px;border-radius:50%;background:currentColor}}
.ok{{background:var(--ftint);color:var(--forest)}}
.warn{{background:var(--otint);color:var(--ochre)}}
.bad{{background:var(--btint);color:var(--brick)}}
.foot{{position:absolute;left:72px;right:72px;bottom:26px;display:flex;justify-content:space-between;
 font:400 15px Plex;color:var(--ink3);letter-spacing:.04em;border-top:1px solid var(--rule);padding-top:12px}}
.card{{background:var(--card);border:1px solid var(--rule);border-radius:14px;
 box-shadow:0 1px 0 rgba(255,255,255,.7) inset,0 1px 2px rgba(60,45,20,.06),0 12px 32px -12px rgba(60,45,20,.18)}}
.photo{{background:url('{PHOTO}');background-size:cover;border-radius:10px}}
.head{{position:absolute;left:72px;top:58px;right:72px}}
.h1{{font-family:Fraunces;font-variation-settings:'SOFT' 50,'opsz' 144;font-weight:420;font-size:50px;line-height:1.06;letter-spacing:-.015em;margin-top:14px}}
.sub{{font:400 21px/1.4 Inter;color:var(--ink2);margin-top:12px}}
.sub .mono{{font-size:19px}}
.cardtitle{{font:600 15px Plex;letter-spacing:.12em;text-transform:uppercase;color:var(--forest)}}
"""

FOOT = lambda n: f'<div class="foot"><span>Illustrative mock-up · synthetic data · not a NAS screenshot</span><span>Still Home · {n}</span></div>'

def page(body, extra=""):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{extra}</style></head><body>{body}</body></html>"

MONTHS = list("NDJFMAMJJASO")

def strip(filled, size=44, gap=8, color="var(--forest)", labels=False, lab_size=15, gapmark=None):
    cells = []
    for i, m in enumerate(MONTHS):
        on = i in filled
        st = (f"width:{size}px;height:{size}px;border-radius:{size//4}px;"
              + (f"background:{color};" if on else
                 (f"border:2.5px dashed {gapmark};background:rgba(138,90,18,.06);" if gapmark else
                  "border:1.5px dashed #B9AE99;background:transparent;")))
        lc = gapmark if (gapmark and not on) else "var(--ink3)"
        lab = (f"<div style='font:500 {lab_size}px Plex;color:{lc};text-align:center;margin-top:8px'>{m}</div>"
               if labels else "")
        cells.append(f"<div><div style='{st}'></div>{lab}</div>")
    return f"<div style='display:flex;gap:{gap}px'>{''.join(cells)}</div>"

LAPTOP = [i for i in range(12) if i != 5]  # April (index 5) empty

# ---------------------------------------------------------------- thumbnail
def thumbnail():
    extra = """
    .ph{position:absolute;left:0;top:0;width:780px;height:1000px;border-radius:0;
        background-position:62% 50%;background-size:auto 1000px}
    .ph::after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,0) 70%,rgba(244,239,230,.25))}
    .right{position:absolute;left:860px;top:80px;width:580px}
    .title{font-family:Fraunces;font-variation-settings:'SOFT' 30,'opsz' 144;font-weight:500;font-size:150px;
        line-height:.9;letter-spacing:-.035em;color:var(--ink);margin-top:26px}
    .promise{font-family:Fraunces;font-style:italic;font-variation-settings:'SOFT' 100,'opsz' 72;font-weight:380;
        font-size:46px;line-height:1.12;color:var(--forest);margin-top:30px;letter-spacing:-.01em}
    .meta{font:400 20px/1.45 Inter;color:var(--ink2);margin-top:22px}
    .tile{position:absolute;left:560px;top:690px;width:868px;padding:26px 32px 26px}
    .row1{display:flex;justify-content:space-between;align-items:baseline}
    .item{font:600 30px Inter;letter-spacing:-.01em}
    .count{font-family:Fraunces;font-variation-settings:'opsz' 72;font-weight:500;font-size:34px;color:var(--forest)}
    .count small{font:500 15px Plex;letter-spacing:.12em;text-transform:uppercase;color:var(--ink2);margin-left:10px}
    .tfoot{display:flex;justify-content:space-between;margin-top:18px;font:500 17px Plex;color:var(--ink2)}
    .foot{left:860px;right:72px;bottom:auto;top:900px;border:0;padding:0;display:none}
    .label{position:absolute;left:28px;bottom:22px;font:400 14px Plex;color:#F6F0E4;letter-spacing:.05em;
        background:rgba(28,27,25,.42);padding:5px 10px;border-radius:6px}
    """
    body = f"""
    <div class="photo ph"></div>
    <div class="right">
      <div class="kicker">Home inventory claim pack</div>
      <div class="title">Still<br>Home</div>
      <div class="promise">Proof your valuables were still at home.</div>
      <div class="meta">For insurance claims, with your policy’s limits checked.</div>
    </div>
    <div class="card tile">
      <div class="row1"><div class="item">14-inch laptop</div>
        <div class="count">11 of 12<small>months seen at home</small></div></div>
      <div style="margin-top:22px">{strip(LAPTOP, size=56, gap=10.9, labels=True, lab_size=16, gapmark='#A8701A')}</div>
      <div class="tfoot"><span>Nov 2025 → Oct 2026 · <span style="color:#8A5A12">April: no photo</span></span><span style="color:var(--forest)">Last at home 2026-10-18</span></div>
    </div>
    <div class="label">Illustrative mock-up · synthetic data</div>
    """
    return page(body, extra)

# ---------------------------------------------------------------- gallery 1
def g1():
    rows = [
        ("14-inch laptop", "2026-10-18", False, "Receipt", "£2,199", False,
         '<span class="chip ok">Matched</span><span class="chip warn">Over limit</span>'),
        ("Mirrorless camera", "2026-02-07", False, "Receipt", "£2,399", False,
         '<span class="chip ok">Matched</span><span class="chip warn">Over limit</span>'),
        ("Diver’s wristwatch", "2023-01-03", True, "Receipt", "£3,950", False,
         '<span class="chip ok">Matched</span><span class="note">Specified</span>'),
        ("Electric guitar", "2026-07-12", False, "Receipt", "£749", False,
         '<span class="chip ok">Matched</span><span class="note">Found by text</span>'),
        ("50mm prime lens", "2026-04-18", False, "Statement", "£449", False,
         '<span class="chip warn">Check</span><span class="note">You confirm</span>'),
        ("Hybrid bike", "2026-05-30", False, "", "", True,
         '<span class="chip bad">No value proof</span><span class="note">photos, serial</span>'),
    ]
    trs = ""
    for name, d, flag, kind, amt, need, st in rows:
        date = (f"<span class='mono' style='color:var(--ochre);font-weight:600'>{d}</span>"
                f"<span class='flag'>old photo</span>") if flag else f"<span class='mono'>{d}</span>"
        val = ("<span style='color:var(--brick);font:600 20px Inter'>Value needed</span>" if need else
               f"<span class='vk'>{kind}</span> <span class='va'>{amt}</span>")
        trs += f"<tr><td><div class='nm'>{name}</div><div class='dt'>{date}</div></td><td>{val}</td><td><div class='st'>{st}</div></td></tr>"
    extra = """
    table{border-collapse:collapse;width:100%}
    th{font:500 14px Plex;letter-spacing:.12em;text-transform:uppercase;color:var(--ink2);text-align:left;padding:0 0 12px;border-bottom:1.5px solid var(--ink)}
    td{border-bottom:1px solid var(--rule);padding:16px 0 15px;vertical-align:middle}
    .nm{font:600 22px Inter;letter-spacing:-.01em}
    .dt{font-size:17px;color:var(--ink2);margin-top:3px;display:flex;gap:10px;align-items:center}
    .flag{font:600 13px Inter;color:var(--ochre);background:var(--otint);padding:3px 8px;border-radius:5px}
    .vk{font:400 19px Inter;color:var(--ink2)} .va{font:600 21px Inter}
    .st{display:flex;gap:8px;align-items:center}
    .note{font:400 17px Inter;color:var(--ink2);margin-left:4px}
    .more{font:400 17px Inter;color:var(--ink2);margin-top:12px}
    .pc{position:absolute;left:1004px;top:316px;width:424px;padding:24px 26px;background:var(--oat);border-color:#D9CBB0}
    .pc p{font:400 18px/1.42 Inter;margin-top:12px}
    .pc b{font-weight:600}
    .ps{position:absolute;left:1004px;top:616px;width:424px;height:240px;padding:22px 26px;background:var(--forest);color:#F4EFE6;border-color:var(--forest)}
    """
    body = f"""
    <div class="head" style="right:72px">
      <div class="kicker">01 · Inventory mode</div>
      <div class="h1" style="font-size:47px;max-width:1300px">Found before any loss: <span style="color:var(--ochre)">£4,598</span> of kit<br>over the £1,500 single-item limit, not specified</div>
      <div class="sub mono" style="font-family:Plex;font-size:18px;margin-top:14px">Saved 2026-10-23 · 12 items · £12,584.92 receipted</div>
    </div>
    <div style="position:absolute;left:72px;top:316px;width:896px">
      <table><tr><th style="width:36%">Item · last at home</th><th style="width:25%">Value proof</th><th>Status</th></tr>{trs}</table>
      <div class="more">+ 6 more items, each <span class="chip ok" style="height:26px;font-size:14px">Matched</span> with a receipt</div>
    </div>
    <div class="card pc">
      <div style="display:flex;justify-content:space-between;align-items:baseline"><div class="cardtitle" style="color:var(--ochre)">Policy check</div><div class="mono" style="font-size:14px;color:var(--ink2)">quoted, not advice</div></div>
      <p><b>Limit:</b> laptop and camera over the £1,500 limit (cl. 4.2), not specified (cl. 4.3)</p>
      <p><b>Limit:</b> unspecified valuables £5,626.99, over the £5,000 limit (cl. 4.4)</p>
      <p style="color:var(--ink2)">Receipted total: 25% of the £50,000 sum insured (cl. 4.1), items on the NAS only</p>
    </div>
    <div class="card ps">
      <div class="cardtitle" style="color:#BFD3C3">Proof score</div>
      <div style="display:flex;align-items:center;gap:20px;margin-top:14px">
        <div class="serif" style="font-size:98px;font-weight:400;line-height:1">83%</div>
        <div style="font:400 19px/1.3 Inter;color:#E3EADF"><b style="font-weight:600;color:#fff">10 of 12 items</b><br>with both proofs</div>
      </div>
      <div style="font:400 17px Inter;color:#BFD3C3;margin-top:12px;border-top:1px solid rgba(255,255,255,.18);padding-top:12px">92% once you confirm the lens</div>
    </div>
    {FOOT('01 / 04')}
    """
    return page(body, extra)

# ---------------------------------------------------------------- gallery 2
def g2():
    kv = [("Incident", "Burglary, 28–29 Oct<br>18:00–08:00 GMT"), ("Crime ref", "<span style='color:var(--ochre)'>[you add]</span>"),
          ("Items", "3 · £6,458.99"), ("Evidence", "7 files, unchanged"), ("Camera", "2 events, on request")]
    kvh = "".join(f"<div class='k'>{k}</div><div class='v'>{v}</div>" for k, v in kv)
    ev = [("E01", "Laptop photo"), ("E02", "Laptop serial label"), ("E03", "Laptop receipt")]
    evh = "".join(f"<div class='er'><span class='mono en'>{n}</span><span>{s}</span><span class='chip ok'>Verified</span></div>" for n, s in ev)
    extra = """
    .doc{position:absolute;padding:0;overflow:hidden}
    .tab{display:flex;justify-content:space-between;align-items:center;padding:16px 24px;border-bottom:1px solid var(--rule)}
    .fn{font:600 17px Plex;color:var(--forest)}
    .kv{display:grid;grid-template-columns:130px 1fr;row-gap:9px;font:400 18px/1.35 Plex;margin:18px 24px 0;padding:16px 18px;background:var(--paper);border-radius:8px;border:1px solid var(--rule)}
    .kv .k{color:var(--ink2);font-weight:500}
    .it{margin:20px 24px 0}
    .it h3{font:600 21px Inter}
    .li{display:grid;grid-template-columns:1fr auto;align-items:baseline;font:400 19px Inter;padding:10px 0;border-bottom:1px solid #E6DECF}
    .li span:first-child{color:var(--ink2)} .li span:last-child{font-weight:600}
    .er{display:grid;grid-template-columns:92px 1fr auto;align-items:center;padding:9px 24px;border-bottom:1px solid #E6DECF;font:400 19px Inter}
    .en{font-weight:600;font-size:17px}
    .fl{padding:12px 24px 0}
    .fl .f{font:600 16px Plex;color:var(--ink)} .fl .d{font:400 17px Inter;color:var(--ink2);margin:3px 0 11px}
    """
    body = f"""
    <div class="head">
      <div class="kicker">02 · Incident mode · what your insurer receives</div>
      <div class="h1" style="font-style:italic;font-weight:380;font-size:54px">“We were burgled last night.”</div>
      <div class="sub" style="font-size:22px;color:var(--ink)"><span style="color:var(--forest)">→</span> <b style="font-weight:600">3 items · £6,458.99 · 7 evidence files</b>, all unchanged since the inventory</div>
    </div>
    <div class="card doc" style="left:72px;top:262px;width:640px;height:648px">
      <div class="tab"><span class="fn">01-claim-letter</span><span class="mono" style="font-size:14px;color:var(--ink3)">Claims/Claim-2026-10-28</span></div>
      <div class="kv">{kvh}</div>
      <div class="it"><h3>1. Diver’s automatic wristwatch</h3>
        <div style="margin-top:6px">
        <div class="li"><span>Purchase price</span><span>£3,950.00</span></div>
        <div class="li"><span>Replacement cost</span><span style="color:var(--ochre)">[you add]</span></div>
        <div class="li"><span>Last photo date (camera)</span><span class="mono">2023-01-03</span></div>
        <div class="li" style="border:0"><span>Exhibits</span><span class="mono">E04, E05</span></div></div>
        <div style="font:400 18px Inter;color:var(--ink2);margin-top:10px">2. 14-inch laptop · 3. Games console</div>
        <div style="font:400 16px Plex;color:var(--forest);margin-top:8px">Each block pastes into a claim form.</div>
      </div>
    </div>
    <div class="card doc" style="left:744px;top:262px;width:684px;height:318px">
      <div class="tab"><span class="fn">02-evidence-index</span><span class="mono" style="font-size:14px;color:var(--ink3)">ORIGINALS · NOT COPIED</span></div>
      {evh}
      <div class="er" style="background:#F1F4EE"><span class="mono en">E04–E07</span><span></span><span class="chip ok">Fingerprint matched</span></div>
      <div style="padding:11px 24px;font:400 17px Inter;color:var(--ink2)">All 7 unchanged since <span class="mono">2026-10-23</span></div>
    </div>
    <div class="card doc" style="left:744px;top:604px;width:684px;height:306px">
      <div class="tab"><span class="cardtitle" style="font-size:14px">Also in Claims/Claim-2026-10-28</span></div>
      <div class="fl">
        <div class="f">03-incident-record</div><div class="d">2 camera events, nobody identified · laptop serial <span class="mono">NG4Z…Q6L4</span></div>
        <div class="f">Quick pack · 4 approvals</div><div class="d">1 folder + 3 documents · copies optional</div>
        <div style="background:var(--otint);border-radius:8px;padding:10px 14px;margin-top:2px">
          <div class="f" style="color:var(--ochre)">Flood or fire? 03-damage-record</div>
          <div class="d" style="margin:3px 0 0;color:var(--ink)">damage photos, before photos, costs</div></div>
      </div>
    </div>
    {FOOT('02 / 04')}
    """
    return page(body, extra)

# ---------------------------------------------------------------- gallery 3
def g3():
    def item(name, cnt, color, filled, note, notecolor="var(--ink2)"):
        return f"""<div style="margin-top:38px">
          <div style="display:flex;justify-content:space-between;align-items:baseline">
            <span style="font:600 22px Inter">{name}</span>
            <span style="font:600 17px Plex;color:{color}">Seen at home: {cnt} of 12</span></div>
          <div style="margin-top:12px">{strip(filled, size=40, gap=10)}</div>
          <div style="font:400 17px Inter;color:{notecolor};margin-top:10px">{note}</div></div>"""
    mh = "".join(f"<div style='width:40px;text-align:center;font:500 15px Plex;color:var(--ink3)'>{m}</div>" for m in MONTHS)
    extra = """
    .tick{width:30px;height:30px;border:2px solid var(--ochre);border-radius:7px;background:var(--card)}
    .ni{display:flex;justify-content:space-between;align-items:center;padding:12px 0;border-top:1px solid #E2CFA6}
    """
    body = f"""
    <div class="head">
      <div class="kicker">03 · Still at home · Room Recall</div>
      <div class="h1">Still at home before the loss, and what you never listed</div>
    </div>
    <div class="card" style="position:absolute;left:72px;top:196px;width:666px;height:714px;padding:26px 30px">
      <div class="cardtitle">Seen at home before the burglary</div>
      <div style="font:400 18px/1.4 Inter;color:var(--ink2);margin-top:8px">The 3 stolen items · Nov 2025 to Oct 2026, by photo date and place</div>
      <div style="display:flex;gap:10px;margin-top:20px;padding-bottom:4px">{mh}</div>
      <div style="margin-top:-8px"></div>
      {item('14-inch laptop', 11, 'var(--forest)', LAPTOP, 'Not seen in April 2026 · last at home <span class="mono">2026-10-18</span>')}
      {item('Games console', 1, 'var(--ink)', [10], 'Last at home <span class="mono">2026-09-27</span>')}
      {item('Wristwatch', 0, 'var(--ochre)', [], 'Weakest proof · last at home <span class="mono">2023-01-03</span>', 'var(--ochre)')}
      <div style="display:flex;gap:28px;align-items:center;margin-top:40px;font:400 16px Inter;color:var(--ink2)">
        <span style="display:flex;gap:9px;align-items:center"><i style="width:18px;height:18px;border-radius:5px;background:var(--forest)"></i>at home</span>
        <span style="display:flex;gap:9px;align-items:center"><i style="width:18px;height:18px;border-radius:5px;border:1.5px dashed #B9AE99"></i>no photo</span>
        <span style="margin-left:auto;font:400 15px Plex;color:var(--ink3)">Positions are never saved.</span></div>
    </div>
    <div class="card" style="position:absolute;left:762px;top:196px;width:666px;height:714px;padding:26px 30px">
      <div style="display:flex;justify-content:space-between;align-items:center">
        <div class="cardtitle">Room Recall</div><span class="mono" style="font-size:14px;color:var(--ink3);letter-spacing:.08em">A SEPARATE TEST</span></div>
      <div style="display:flex;gap:18px;margin-top:14px;align-items:center">
        <div class="photo" style="width:150px;height:96px;background-size:420px auto;background-position:0% 70%;flex:none"></div>
        <div style="font:400 19px/1.4 Inter">A fire in the living room<br><span style="color:var(--ink2)">4 photos from the year before</span></div></div>
      <div style="margin-top:20px;display:flex;align-items:center;gap:12px"><span class="chip ok">On your list · 3 items</span></div>
      <div style="font:400 19px Inter;margin-top:10px">55in TV, Electric guitar, 1 more</div>
      <div style="background:var(--otint);border-radius:12px;padding:16px 22px 6px;margin-top:20px">
        <div style="font-family:Fraunces;font-variation-settings:'opsz' 72;font-weight:500;font-size:28px;color:var(--ochre);margin-bottom:10px">2 items you never listed</div>
        <div class="ni"><div><div style="font:600 21px Inter">Soundbar</div><div style="font:400 17px Inter;color:var(--ink2);margin-top:2px">seen Dec 2025 to Jul 2026</div></div><div style="display:flex;gap:10px;align-items:center;font:400 15px Plex;color:var(--ochre)">tick<div class="tick"></div></div></div>
        <div class="ni"><div><div style="font:600 21px Inter">Stand mixer</div><div style="font:400 17px Inter;color:var(--ink2);margin-top:2px">seen May 2026</div></div><div style="display:flex;gap:10px;align-items:center;font:400 15px Plex;color:var(--ochre)">tick<div class="tick"></div></div></div>
      </div>
      <div style="font:400 16px/1.6 Inter;color:var(--ink2);margin-top:14px">
        <div><b style="font-weight:600;color:var(--ink)">Unsure:</b> small device, shown, never added</div>
        <div><b style="font-weight:600;color:var(--ink)">Used only for dates:</b> 1 photo with a person</div>
        <div><b style="font-weight:600;color:var(--ink)">Not used:</b> 1 away from home, 1 after the fire</div></div>
      <div style="position:absolute;left:30px;right:30px;bottom:24px;border-top:1.5px solid var(--ink);padding-top:14px;font-family:Fraunces;font-style:italic;font-variation-settings:'opsz' 72;font-size:24px;color:var(--forest)">Nothing is added without your tick.</div>
    </div>
    {FOOT('03 / 04')}
    """
    return page(body, extra)

# ---------------------------------------------------------------- gallery 4
def g4():
    rows = [("Single item", "4.2", "£2,500", "£1,500", True), ("Valuables", "4.4", "£7,500", "£5,000", True),
            ("Outbuildings", "4.7", "£1,500", "£1,000", False), ("Away from home", "4.8", "£2,500", "£2,000", False),
            ("Excess", "6.1", "£50", "£100", False), ("Notify within", "8.1", "60 days", "30 days", False)]
    trs = ""
    for t, c, a, b, hi in rows:
        bg = "background:var(--otint);" if hi else ""
        col = "var(--ochre)" if hi else "var(--ink)"
        trs += (f"<tr style='{bg}'><td style='padding-left:24px'><span style='font-weight:{600 if hi else 400}'>{t}</span> "
                f"<span class='mono cl'>{c}</span></td><td class='old'>{a}</td>"
                f"<td style='font-weight:600;color:{col}'><span style='color:var(--ink3);font-weight:400;margin-right:10px'>→</span>{b}</td></tr>")
    extra = """
    table{border-collapse:collapse;width:100%}
    th{font:500 14px Plex;letter-spacing:.12em;text-transform:uppercase;color:var(--ink2);text-align:left;padding:16px 0 12px;border-bottom:1.5px solid var(--ink)}
    td{font:400 21px Inter;padding:21px 0;border-bottom:1px solid var(--rule)}
    .cl{font-size:15px;color:var(--ink3);margin-left:4px}
    .old{color:var(--ink3);text-decoration:line-through;text-decoration-color:#B9AE99}
    .lr{display:flex;justify-content:space-between;font:400 22px Inter;padding:13px 0}
    """
    body = f"""
    <div class="head">
      <div class="kicker">04 · Renewal Watch</div>
      <div class="h1">Last year’s policy vs this year’s</div>
      <div class="sub"><span class="mono">2025–26 vs 2026–27</span> · quoted with clauses, not advice</div>
    </div>
    <div class="card" style="position:absolute;left:72px;top:262px;width:740px;height:648px;overflow:hidden">
      <div style="padding:22px 24px 0" class="cardtitle">What changed</div>
      <table style="margin-top:4px"><tr><th style="padding-left:24px;width:52%">Term (clause)</th><th style="width:22%">Last year</th><th>This year</th></tr>{trs}</table>
      <div style="padding:18px 24px 0;font:400 18px Inter;color:var(--ink2)">Unchanged: £50,000 sum insured <span class="mono" style="font-size:15px">4.1</span></div>
      <div style="padding:8px 24px 0;font:400 18px Inter">The limits check then re-runs on your inventory.</div>
    </div>
    <div class="card" style="position:absolute;left:844px;top:262px;width:584px;height:392px;padding:24px 28px;background:var(--oat);border-color:#D9CBB0">
      <div class="h1" style="font-size:32px;margin:0;color:var(--ochre);font-weight:480">Now over the limit, not specified</div>
      <div style="margin-top:14px">
        <div class="lr"><span>14-inch laptop</span><span style="font-weight:600">£2,199.00</span></div>
        <div class="lr"><span>Mirrorless camera</span><span style="font-weight:600">£2,399.00</span></div>
        <div class="lr" style="border-top:1.5px solid var(--ink);margin-top:4px;padding-top:12px"><span style="font-weight:600">Together</span><span style="font-weight:700;color:var(--ochre)">£4,598.00</span></div></div>
      <div style="font:400 18px/1.5 Inter;color:var(--ink2);margin-top:18px">Both were under last year’s £2,500 limit.<br>Unspecified valuables (£5,626.99) are now over&nbsp;the&nbsp;£5,000&nbsp;limit.</div>
    </div>
    <div class="card" style="position:absolute;left:844px;top:678px;width:584px;height:232px;padding:24px 28px;background:var(--forest);border-color:var(--forest);color:#F4EFE6">
      <div class="cardtitle" style="color:#BFD3C3">Renews</div>
      <div class="serif" style="font-size:44px;font-weight:420;margin-top:4px">2027-02-01</div>
      <div style="font:400 18px/1.4 Inter;color:#E3EADF;margin-top:10px">I suggest a refresh from 2027-01-25, so the list is current.</div>
      <div style="font:400 16px Plex;color:#BFD3C3;margin-top:10px">Nothing is sent to your insurer.</div>
    </div>
    {FOOT('04 / 04')}
    """
    return page(body, extra)

JOBS = {"thumbnail": thumbnail, "gallery-1-inventory": g1, "gallery-2-claim-pack": g2,
        "gallery-3-still-at-home-room-recall": g3, "gallery-4-renewal-watch": g4}

if __name__ == "__main__":
    names = sys.argv[1:] or list(JOBS)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1500, "height": 1000}, device_scale_factor=1)
        for n in names:
            h = BUILD / f"{n}.html"; h.write_text(JOBS[n]())
            pg.goto(h.as_uri()); pg.wait_for_timeout(300)
            pg.evaluate("document.fonts.ready")
            pg.screenshot(path=str(OUT / f"{n}.png"))
            print("wrote", n)
        b.close()
