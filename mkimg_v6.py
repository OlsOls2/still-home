"""Still Home v3.1.0 Devpost images (round 14, from mkimg_v5.py): thumbnail + 4 gallery images built around the chat.
Editorial design system from round 10 (Fraunces / Inter / IBM Plex Mono; forest / ochre / brick on paper),
greys darkened for WCAG AA. Rendered by headless Chromium (playwright). All text and numbers are code;
the only generated image is the non-informational living-room photo img/src/photo-living-room.png.
Numbers: repo/round2/synthetic-library/headline-numbers.json + review/round12/spec-v3.md.
Usage: python3 mkimg_v5.py [name ...]"""
import pathlib, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
F = (ROOT / "fonts").as_uri()
PHOTO = (ROOT / "img/src/photo-living-room.png").as_uri()
OUT = ROOT / "review/round14/build/img"; OUT.mkdir(parents=True, exist_ok=True)
BUILD = ROOT / "build_v6"; BUILD.mkdir(exist_ok=True)

CSS = f"""
@font-face{{font-family:'Fraunces';src:url('{F}/Fraunces.ttf');font-weight:100 900;}}
@font-face{{font-family:'Fraunces';src:url('{F}/Fraunces-Italic.ttf');font-weight:100 900;font-style:italic;}}
@font-face{{font-family:'Inter';src:url('{F}/Inter.ttf');font-weight:100 900;}}
@font-face{{font-family:'Plex';src:url('{F}/IBMPlexMono-Regular.ttf');font-weight:400;}}
@font-face{{font-family:'Plex';src:url('{F}/IBMPlexMono-Medium.ttf');font-weight:500;}}
@font-face{{font-family:'Plex';src:url('{F}/IBMPlexMono-SemiBold.ttf');font-weight:600;}}
:root{{
 --paper:#F4EFE6; --oat:#EBE3D4; --card:#FBF8F2; --ink:#1C1B19; --ink2:#4E483F; --ink3:#5C564B;
 --rule:#D8CEBC; --rule2:#E6DECF; --forest:#1F4D3A; --ftint:#DDE7DD; --mint:#BFD3C3;
 --ochre:#7A4E0E; --ochreui:#A8701A; --otint:#F2E1BE; --brick:#9E3B26; --btint:#F3D8CD;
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
.foot{{position:absolute;left:72px;right:72px;bottom:24px;display:flex;justify-content:space-between;
 font:400 15px Plex;color:var(--ink3);letter-spacing:.04em;border-top:1px solid var(--rule);padding-top:11px}}
.card{{background:var(--card);border:1px solid var(--rule);border-radius:14px;
 box-shadow:0 1px 0 rgba(255,255,255,.7) inset,0 1px 2px rgba(60,45,20,.06),0 12px 32px -12px rgba(60,45,20,.18)}}
.photo{{background:url('{PHOTO}');background-size:cover;border-radius:10px}}
.head{{position:absolute;left:72px;top:50px;right:72px}}
.h1{{font-family:Fraunces;font-variation-settings:'SOFT' 50,'opsz' 144;font-weight:420;font-size:48px;line-height:1.06;letter-spacing:-.015em;margin-top:12px}}
.cardtitle{{font:600 15px Plex;letter-spacing:.12em;text-transform:uppercase;color:var(--forest)}}
/* chat */
.win{{position:absolute;overflow:hidden;padding:0}}
.wbar{{display:flex;align-items:center;gap:12px;height:52px;padding:0 22px;border-bottom:1px solid var(--rule);background:#F7F2E9}}
.wbar .t{{font:600 17px Inter}} .wbar .s{{font:400 15px Plex;color:var(--ink3)}}
.wbar .r{{margin-left:auto;font:500 13px Plex;letter-spacing:.08em;text-transform:uppercase;color:var(--ink3)}}
.av{{width:32px;height:32px;border-radius:9px;background:var(--forest);color:#F4EFE6;display:flex;align-items:center;justify-content:center;
 font-family:Fraunces;font-style:italic;font-variation-settings:'opsz' 72;font-size:20px;flex:none}}
.ai{{display:flex;gap:14px;align-items:flex-start;margin-top:18px}}
.ai .bd{{font:400 19px/1.42 Inter;color:var(--ink);flex:1;min-width:0}}
.you{{display:flex;flex-direction:column;align-items:flex-end;margin-top:18px}}
.you .nm{{font:500 13px Plex;letter-spacing:.08em;text-transform:uppercase;color:var(--ink3);margin-bottom:5px}}
.you .b{{background:var(--forest);color:#F7F2E9;font:500 19px/1.35 Inter;padding:11px 18px;border-radius:18px 18px 5px 18px;max-width:92%}}
.sys{{font:400 15px Plex;color:var(--ink3);margin-top:4px;display:flex;align-items:center;gap:8px}}
.rc{{background:var(--paper);border:1px solid var(--rule);border-radius:12px;padding:16px 18px;margin-top:10px}}
.qb{{display:inline-block;margin-top:14px;background:var(--forest);color:#F7F2E9;font:500 18px Inter;padding:9px 16px;border-radius:16px 16px 16px 5px}}
.lbl{{font:600 13px Plex;letter-spacing:.12em;text-transform:uppercase;color:var(--ink3)}}
"""

FOOT = lambda n: f'<div class="foot"><span>Illustrative mock-up · synthetic data · not a NAS screenshot · persona “Sam”</span><span>Still Home · {n}</span></div>'

def page(body, extra=""):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{extra}</style></head><body>{body}</body></html>"

MONTHS = list("NDJFMAMJJASO")
LAPTOP = [i for i in range(12) if i != 5]  # April (index 5) empty

def strip(filled, size=44, gap=8, color="var(--forest)", labels=False, lab_size=15, gapmark=None, n=12, lablist=None):
    cells = []
    lablist = lablist or MONTHS
    for i in range(n):
        on = i in filled
        st = (f"width:{size}px;height:{size}px;border-radius:{max(5,size//4)}px;"
              + (f"background:{color};" if on else
                 (f"border:2.5px dashed {gapmark};background:rgba(168,112,26,.07);" if gapmark else
                  "border:1.5px dashed #8C826F;background:transparent;")))
        lc = "var(--ochre)" if (gapmark and not on) else "var(--ink3)"
        lab = (f"<div style='font:500 {lab_size}px Plex;color:{lc};text-align:center;margin-top:6px'>{lablist[i]}</div>"
               if labels else "")
        cells.append(f"<div><div style='{st}'></div>{lab}</div>")
    return f"<div style='display:flex;gap:{gap}px'>{''.join(cells)}</div>"

def winbar(right="Illustrative mock-up · synthetic data"):
    return (f"<div class='wbar'><div class='av'>s</div><span class='t'>NAS assistant</span>"
            f"<span class='s'>skill: Still Home</span><span class='r'>{right}</span></div>")

def ai(html, top=None):
    st = f" style='margin-top:{top}px'" if top is not None else ""
    return f"<div class='ai'{st}><div class='av'>s</div><div class='bd'>{html}</div></div>"

def you(text, label="Sam", top=None):
    st = f" style='margin-top:{top}px'" if top is not None else ""
    return f"<div class='you'{st}><div class='nm'>{label}</div><div class='b'>{text}</div></div>"

# ---------------------------------------------------------------- thumbnail
def thumbnail():
    extra = """
    .ph{position:absolute;left:0;top:0;width:760px;height:1000px;border-radius:0;
        background-position:20% 50%;background-size:auto 1000px}
    .right{position:absolute;left:830px;top:84px;width:610px}
    .q{font-family:Fraunces;font-style:italic;font-variation-settings:'SOFT' 100,'opsz' 72;font-weight:400;
        font-size:70px;line-height:1.04;letter-spacing:-.015em;color:var(--ink)}
    .q em{font-style:italic;color:var(--brick)}
    .title{display:flex;align-items:baseline;gap:18px;margin-top:34px}
    .title b{font-family:Fraunces;font-variation-settings:'SOFT' 30,'opsz' 144;font-weight:560;
        font-size:92px;line-height:.9;letter-spacing:-.035em;color:var(--forest)}
    .meta{font:400 21px/1.4 Inter;color:var(--ink2);margin-top:16px;max-width:600px}
    .tile{position:absolute;left:520px;top:612px;width:908px;padding:26px 34px 24px}
    .big{font-family:Fraunces;font-variation-settings:'SOFT' 50,'opsz' 144;font-weight:470;font-size:96px;line-height:.92;
        letter-spacing:-.03em;color:var(--forest)}
    .lab{font:500 15px Plex;letter-spacing:.13em;text-transform:uppercase;color:var(--ink2)}
    .of{font-family:Fraunces;font-variation-settings:'opsz' 72;font-weight:520;font-size:46px;color:var(--ink);line-height:1}
    .tfoot{display:flex;align-items:baseline;line-height:1.2;justify-content:space-between;margin-top:14px;font:500 17px Plex;color:var(--ink2)}
    .label{position:absolute;left:28px;bottom:22px;font:400 15px Plex;color:#F6F0E4;letter-spacing:.05em;
        background:rgba(28,27,25,.55);padding:6px 11px;border-radius:6px}
    """
    items = list(range(10))
    body = f"""
    <div class="photo ph"></div>
    <div class="right">
      <div class="q">If your home burned tonight, what could you prove?</div>
      <div class="title"><b>Still Home</b></div>
      <div class="meta">Room Recall and claim proof from the photos and receipts already on your NAS.</div>
    </div>
    <div class="card tile">
      <div class="lab">Tonight Check · Sam’s home</div>
      <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:10px">
        <div class="big">£12,584.92</div>
        <div style="text-align:right"><div class="of">10 of 12</div><div class="lab" style="margin-top:8px">items provable</div></div>
      </div>
      <div style="margin-top:20px">{strip(items, size=60, gap=11.1, gapmark='var(--ochreui)')}</div>
      <div class="tfoot"><span>Proof Score <span style="color:var(--forest);font-weight:600">83%</span></span><span style="color:var(--ochre)">Gaps: 50mm lens · Hybrid bike</span></div>
    </div>
    <div class="label">Illustrative mock-up · synthetic data</div>
    """
    return page(body, extra)

# ---------------------------------------------------------------- gallery 1: Tonight Check
def g1():
    extra = """
    .col{position:absolute;top:52px;bottom:0;padding:4px 30px 20px}
    .kv{display:flex;justify-content:space-between;align-items:center;padding:10px 0;border-top:1px solid var(--rule2)}
    .kv .k{font:400 18px Inter;color:var(--ink2)} .kv .v{font:600 19px Inter}
    .act{display:grid;grid-template-columns:30px 1fr;gap:12px;padding:11px 0;border-top:1px solid var(--rule2);font:400 18px/1.35 Inter}
    .act .n{width:28px;height:28px;border-radius:50%;background:var(--forest);color:#F4EFE6;font:600 15px Inter;display:flex;align-items:center;justify-content:center}
    .act .d{font:400 16px Plex;color:var(--ink2);margin-top:2px}
    .step{font:600 13px Plex;letter-spacing:.12em;text-transform:uppercase;color:var(--forest);background:var(--ftint);display:inline-block;padding:5px 10px;border-radius:6px;margin-top:16px}
    """
    left = (
        "<div class='step' style='margin-top:4px'>1 · First proof, before any save</div>"
        + "<div class='sys' style='margin-top:8px'><i style='width:8px;height:8px;border-radius:50%;background:var(--forest)'></i>Checked what this NAS supports: 4 checks now, 1 more at your first save.</div>"
        + ai("<b style='font-weight:600'>What’s the one thing you’d hate most to lose?</b>", top=8)
        + you("My laptop", top=4)
        + ai("Most laptop photos share one place. Is that your home?", top=6)
        + you("Yes", top=2)
        + ai(f"""First proof: <b style='font-weight:600'>14-inch laptop</b>
          <div class='rc'>
            <div style='display:flex;justify-content:space-between;align-items:baseline'>
              <span class='lbl'>Seen at home</span>
              <span style='font:600 18px Plex;color:var(--forest)'>11 of 12 months</span></div>
            <div style='margin-top:10px'>{strip(LAPTOP, size=30, gap=11.5, labels=True, lab_size=13, gapmark='var(--ochreui)')}</div>
            <div style='display:flex;justify-content:space-between;font:400 15px Plex;margin-top:8px'>
              <span style='color:var(--ochre)'>April: no photo</span><span style='color:var(--forest)'>last at home Sun 18 Oct</span></div>
            <div class='kv' style='margin-top:14px'><span class='k'>Receipt</span><span class='v'>£2,199.00</span></div>
            <div class='kv' style='padding-bottom:0'><span class='k'>Limit · clause 4.2, not specified</span><span class='chip warn'>Over £1,500 limit</span></div>
          </div>
          <div style='margin-top:10px'>Nothing is saved. Check the rest the same way?</div>""", top=12)
    )
    right = (
        "<div class='step' style='margin-top:4px'>2 · Tonight Check, after the sweep</div>"
        + you("Yes, check everything", top=4)
        + ai(f"""<div class='rc' style='margin-top:0;background:var(--card);padding:18px 20px'>
            <div style='font:400 18px Inter;color:var(--ink2)'>If your home burned tonight, you could prove</div>
            <div style='display:flex;align-items:baseline;gap:16px;margin-top:4px'>
              <span class='serif' style='font-size:62px;font-weight:460;color:var(--forest);line-height:1.05'>£12,584.92</span>
              <span style='font:600 20px Inter'>for 10 of 12 items</span></div>
            <div style='display:flex;align-items:center;gap:12px;background:var(--otint);border-radius:9px;padding:10px 14px;margin-top:10px'>
              <span style='font:600 18px Inter;color:var(--ochre)'>2 items over your single-item limit, not specified</span>
              <span style='margin-left:auto;font:700 20px Inter;color:var(--ochre)'>£4,598</span></div>
            <div style='font:400 16px Inter;color:var(--ink2);margin-top:6px;padding-left:14px'>Your wristwatch is already specified. Unspecified valuables: £5,626.99, above your £5,000 limit (clause 4.4).</div>
            <div style='font:600 18px Inter;margin:16px 0 4px'>3 things to do this weekend</div>
            <div class='act'><span class='n'>1</span><div>Confirm the statement line for the 50mm f/1.8 prime lens<div class='d'>Proof Score 83% → 92%</div></div></div>
            <div class='act'><span class='n'>2</span><div>Re-photograph the Diver’s automatic wristwatch<div class='d'>last photo at home 3 Jan 2023</div></div></div>
            <div class='act'><span class='n'>3</span><div>Save a receipt or statement for the Hybrid bike<div class='d'>no value proof yet</div></div></div>
            <div style='display:flex;justify-content:space-between;align-items:center;border-top:1.5px solid var(--ink);margin-top:6px;padding-top:12px'>
              <span class='lbl' style='color:var(--forest)'>Proof Score</span>
              <span class='serif' style='font-size:40px;font-weight:480;color:var(--forest);line-height:1'>83%</span></div>
          </div>""", top=4)
    )
    body = f"""
    <div class="head">
      <div class="kicker">01 · Tonight Check · useful on day one</div>
      <div class="h1">One question, a first proof, then what you could prove tonight</div>
    </div>
    <div class="card win" style="left:72px;top:182px;width:1356px;height:736px">
      {winbar()}
      <div class="col" style="left:0;width:640px">{left}</div>
      <div style="position:absolute;left:660px;top:72px;bottom:24px;border-left:1px dashed var(--rule)"></div>
      <div class="col" style="left:676px;width:680px">{right}</div>
    </div>
    {FOOT('01 / 04')}
    """
    return page(body, extra)

# ---------------------------------------------------------------- gallery 2: Room Recall
def g2():
    extra = """
    .thumbs{display:flex;gap:10px;margin-top:10px}
    .thumbs .photo{width:150px;height:96px;border-radius:8px;flex:none;border:1px solid var(--rule)}
    .grp{margin-top:12px}
    .row{display:flex;justify-content:space-between;align-items:center;padding:10px 0;border-top:1px solid var(--rule2)}
    .row .n{font:600 19px Inter} .row .d{font:400 15px Plex;color:var(--ink2);margin-top:2px}
    .tick{width:28px;height:28px;border:2px solid var(--ochre);border-radius:7px;background:var(--card);flex:none}
    .listed{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
    .side{position:absolute;left:1000px;width:428px}
    .tot{display:grid;grid-template-columns:72px 1fr;align-items:baseline;padding:12px 0;border-top:1px solid rgba(255,255,255,.18)}
    .tot b{font-feature-settings:'lnum' 1;font-family:Fraunces;font-variation-settings:'opsz' 144;font-weight:420;font-size:54px;line-height:1}
    .tot span{font:400 19px/1.3 Inter;color:#E3EADF}
    """
    t = [("2% 22%", "430px"), ("70% 48%", "520px"), ("0% 78%", "440px"), ("38% 30%", "460px")]
    thumbs = "".join(f"<div class='photo' style='background-position:{p};background-size:{s} auto'></div>" for p, s in t)
    chat = (
        ai("Sorry this happened. Which room should we start with?", top=14)
        + you("A fire in the living room", top=8)
        + ai(f"""I checked <b style='font-weight:600'>4 photos</b> of your living room from before the fire.
          <div class='thumbs'>{thumbs}</div>""", top=10)
        + ai(f"""<div class='rc' style='margin-top:0;padding:14px 18px 6px'>
            <div style='display:flex;align-items:center;gap:12px'><span class='chip ok'>On your list · 3</span>
              <span style='font:400 17px Inter;color:var(--ink)'>55in TV · Electric guitar · Handheld games console</span></div>
            <div class='grp'>
              <div style='display:flex;justify-content:space-between;align-items:center'>
                <span class='chip warn'>2 you never listed</span><span class='lbl' style='color:var(--ochre)'>tick if yours</span></div>
              <div class='row' style='margin-top:8px'><div><div class='n'>Soundbar</div><div class='d'>seen 2025-12-25 to 2026-07-19</div></div><div class='tick'></div></div>
              <div class='row'><div><div class='n'>Stand mixer</div><div class='d'>seen 2026-05-17</div></div><div class='tick'></div></div>
              <div class='row'><div><div class='n' style='font-weight:500;color:var(--ink2)'>1 unsure</div><div class='d'>shown to you, never added</div></div></div>
            </div></div>
          <div style='margin-top:12px;font-family:Fraunces;font-style:italic;font-variation-settings:"opsz" 36,"SOFT" 100;font-size:22px;color:var(--forest)'>Nothing is added without your tick.</div>""", top=14)
        + ai("<b style='font-weight:600'>Next room?</b>", top=10)
    )
    body = f"""
    <div class="head">
      <div class="kicker">02 · Room Recall · after a fire or flood</div>
      <div class="h1">It walks you room by room, from photos you already took</div>
    </div>
    <div class="card win" style="left:72px;top:182px;width:900px;height:736px">
      {winbar()}
      <div style="padding:0 30px">{chat}</div>
    </div>
    <div class="card side" style="top:182px;height:372px;padding:24px 28px;background:var(--forest);border-color:var(--forest);color:#F4EFE6">
      <div class="cardtitle" style="color:var(--mint)">Across 1 room</div>
      <div style="margin-top:12px">
        <div class="tot"><b>3</b><span>items on your list</span></div>
        <div class="tot"><b>2</b><span>you never listed:<br>Soundbar, Stand mixer</span></div>
        <div class="tot"><b>1</b><span>unsure</span></div>
      </div>
    </div>
    <div class="card side" style="top:578px;height:340px;padding:24px 28px;background:var(--oat);border-color:#D9CBB0">
      <div class="cardtitle">No inventory needed</div>
      <div style="font-family:Fraunces;font-variation-settings:'opsz' 72;font-weight:450;font-size:28px;line-height:1.18;margin-top:12px">Works even if you never made an inventory.</div>
      <div style="font:400 18px/1.45 Inter;color:var(--ink2);margin-top:14px">Everyday photos on your NAS (with photo AI indexing on) show what was in the room and when. Photos with people: you choose once to use or skip them; used ones only date things.</div>
      <div style="font:500 16px Plex;color:var(--forest);margin-top:14px">Room by room, then one total.</div>
    </div>
    {FOOT('02 / 04')}
    """
    return page(body, extra)

# ---------------------------------------------------------------- gallery 3: Burglary fast lane
def g3():
    extra = """
    .col{position:absolute;top:52px;bottom:0;padding:0 30px 20px}
    .you .nm b{color:var(--forest);font-weight:600}
    .it{display:flex;justify-content:space-between;font:400 18px Inter;padding:7px 0;border-top:1px solid var(--rule2)}
    .it span:last-child{font-weight:600}
    .sp{display:grid;grid-template-columns:186px 1fr auto;align-items:center;padding:7px 0;border-top:1px solid var(--rule2)}
    .sp .a{white-space:nowrap;font:600 14px Plex;color:var(--ink2);letter-spacing:.02em}
    .sp .f{font:500 17px Plex;color:var(--ink)}
    .file{display:flex;align-items:center;gap:10px;font:500 16px Plex;padding:5px 0}
    .file i{width:20px;height:24px;border:1.5px solid var(--forest);border-radius:3px 7px 3px 3px;background:var(--ftint);flex:none}
    .fact{display:flex;justify-content:space-between;align-items:center;padding:8px 0;border-top:1px solid var(--rule2);font:400 18px Inter}
    """
    left = (
        you("We were burgled last night. Out from 6pm to 8am.", label="Sam · <b>reply 1 of 4</b>", top=16)
        + ai("""I’m sorry that happened. Window: <b style='font-weight:600'>Wed 28 Oct, 18:00 to Thu 29 Oct, 08:00 GMT</b>. Were these taken?
          <div class='rc' style='padding:6px 16px'>
            <div class='it' style='border:0'><span>14-inch laptop</span><span>£2,199.00</span></div>
            <div class='it'><span>Diver’s automatic wristwatch</span><span>£3,950.00</span></div>
            <div class='it'><span>Handheld games console</span><span>£309.99</span></div></div>""", top=10)
        + you("Yes, those 3", label="Sam · <b>reply 2 of 4</b>", top=8)
        + ai("Do you have a crime reference yet? You can say “later”.", top=8)
        + you("Later", label="Sam · <b>reply 3 of 4</b>", top=6)
        + ai("Quick pack for £6,458.99: a letter, an evidence index, an incident record, and copies of your 7 proof files, ready to send. 11 save prompts (4 with “links only”). Save it?", top=8)
        + you("Yes, save", label="Sam · <b>reply 4 of 4</b>", top=6)
    )
    sp = [("Prompt 1", "Claim-2026-10-28/"), ("Prompts 2-8", "evidence/ · 7 copies"), ("Prompt 9", "01-claim-letter"),
          ("Prompt 10", "02-evidence-index"), ("Prompt 11", "03-incident-record")]
    sph = "".join(f"<div class='sp' {'style=\"border:0\"' if i == 0 else ''}><span class='a'>{a}</span><span class='f'>{f}</span><span class='chip ok' style='height:26px;font-size:14px'>Saved</span></div>"
                  for i, (a, f) in enumerate(sp))
    right = (
        ai(f"""<div class='rc' style='margin-top:0;padding:6px 18px 8px'>{sph}
            <div style='font:400 14px Plex;color:var(--ink3);border-top:1px solid var(--rule2);padding-top:7px'>12 if the NAS also asks to save the letter draft</div></div>
          <div style='margin-top:12px'><b style='font-weight:600'>Your claim pack is ready to send.</b></div>
          <div class='rc' style='background:var(--card);padding:14px 18px 8px'>
            <div class='lbl' style='color:var(--forest)'>Claims / Claim-2026-10-28</div>
            <div style='display:flex;gap:26px;margin-top:6px'>
              <div class='file'><i></i>01-claim-letter</div><div class='file'><i></i>02-evidence-index</div></div>
            <div style='display:flex;gap:26px'><div class='file' style='padding-top:0;margin-bottom:4px'><i></i>03-incident-record</div><div class='file' style='padding-top:0;margin-bottom:4px'><i></i>evidence/ (7)</div></div>
            <div class='fact'><span>3 items</span><span style='font:700 22px Inter;color:var(--forest)'>£6,458.99</span></div>
            <div class='fact'><span>7 files</span><span style='display:flex;gap:10px;align-items:center'><span class='chip ok'>Unchanged</span><span class='mono' style='font-size:16px;color:var(--ink2)'>since 23 Oct</span></span></div>
            <div class='fact' style='background:var(--otint);margin:6px -18px 0;padding:12px 18px;border:0;border-radius:0 0 11px 11px'>
              <span style='font-weight:600;color:var(--ochre)'>Notify your insurer by</span><span class='mono' style='font-weight:600;font-size:19px;color:var(--ochre)'>Fri 27 Nov</span></div>
          </div>
          <div style='font:400 17px/1.4 Inter;color:var(--ink2);margin-top:10px'>Nothing was sent. Letter has a schedule of loss and numbered exhibits.<br>Keep a copy off the NAS (USB or cloud).</div>""")
    )
    body = f"""
    <div class="head">
      <div class="kicker">03 · Burglary fast lane · the morning after</div>
      <div class="h1">4 replies to a claim pack ready to send</div>
    </div>
    <div class="card win" style="left:72px;top:182px;width:1356px;height:736px">
      {winbar()}
      <div class="col" style="left:0;width:650px">{left}</div>
      <div style="position:absolute;left:668px;top:72px;bottom:24px;border-left:1px dashed var(--rule)"></div>
      <div class="col" style="left:684px;width:672px">{right}</div>
    </div>
    {FOOT('03 / 04')}
    """
    return page(body, extra)

# ---------------------------------------------------------------- gallery 4: Seen at home + Renewal Watch
def g4():
    def item(name, cnt, color, filled, note, notecolor="var(--ink2)", gm=None):
        return f"""<div style="margin-top:40px">
          <div style="display:flex;justify-content:space-between;align-items:baseline">
            <span style="font:600 22px Inter">{name}</span>
            <span style="font:600 18px Plex;color:{color}">{cnt} of 12</span></div>
          <div style="margin-top:12px">{strip(filled, size=44, gap=7, gapmark=gm)}</div>
          <div style="font:400 17px Inter;color:{notecolor};margin-top:10px">{note}</div></div>"""
    mh = "".join(f"<div style='width:44px;text-align:center;font:500 14px Plex;color:var(--ink3)'>{m}</div>" for m in MONTHS)
    extra = """
    .q{font-family:Fraunces;font-style:italic;font-variation-settings:'SOFT' 100,'opsz' 72;font-size:25px;color:var(--ink2);margin-top:8px}
    .lr{display:flex;justify-content:space-between;font:400 20px Inter;padding:10px 0;border-top:1px solid #D9CBB0}
    """
    body = f"""
    <div class="head">
      <div class="kicker">04 · Seen at home · Renewal Watch</div>
      <div class="h1">Know your weakest proof, and what renewal changed</div>
    </div>
    <div class="card" style="position:absolute;left:72px;top:182px;width:690px;height:736px;padding:26px 32px">
      <div class="cardtitle">Seen at home · months with a photo</div>
      <div class="qb">Can I show these were at home?</div>
      <div style="display:flex;gap:7px;margin-top:24px">{mh}</div>
      <div style="margin-top:-14px"></div>
      {item('14-inch laptop', 11, 'var(--forest)', LAPTOP, 'No April photo · last at home <span class="mono">Sun 18 Oct</span>')}
      {item('Handheld games console', 1, 'var(--ink)', [10], 'Last at home <span class="mono">2026-09-27</span>')}
      <div style="background:var(--btint);border-radius:12px;padding:2px 18px 16px;margin:26px -18px 0">
      {item('Diver’s automatic wristwatch', 0, 'var(--brick)', [], '<b style="font-weight:600">Weakest proof</b> · last photo at home <span class="mono">2023-01-03</span> · re-photograph it', 'var(--brick)')}
      </div>
      <div style="display:flex;gap:26px;align-items:center;position:absolute;left:32px;right:32px;bottom:22px;font:400 16px Inter;color:var(--ink2)">
        <span style="display:flex;gap:9px;align-items:center"><i style="width:18px;height:18px;border-radius:5px;background:var(--forest)"></i>photo at home</span>
        <span style="display:flex;gap:9px;align-items:center"><i style="width:18px;height:18px;border-radius:5px;border:1.5px dashed #8C826F"></i>no photo</span>
        <span style="margin-left:auto;font:400 15px Plex;color:var(--ink3)">Nov 2025 → Oct 2026</span></div>
    </div>
    <div class="card" style="position:absolute;left:794px;top:182px;width:634px;height:530px;padding:24px 32px;background:var(--oat);border-color:#D9CBB0">
      <div class="cardtitle" style="color:var(--ochre)">Renewal Watch</div>
      <div class="qb">Did my new policy change anything?</div>
      <div style="font:400 18px Inter;color:var(--ink2);margin-top:20px">New policy from <span class="mono">2026-02-01</span> · single-item limit, clause 4.2</div>
      <div style="display:flex;align-items:baseline;gap:22px;margin-top:6px">
        <span class="serif" style="font-size:58px;color:var(--ink3);text-decoration:line-through;text-decoration-thickness:3px;font-weight:400">£2,500</span>
        <span style="font:400 40px Inter;color:var(--ink2)">→</span>
        <span class="serif" style="font-size:72px;color:var(--ochre);font-weight:480">£1,500</span></div>
      <div style="font:600 19px Inter;color:var(--ochre);margin-top:14px">Laptop and camera now over, not specified</div>
      <div style="margin-top:6px">
        <div class="lr"><span>14-inch laptop</span><span style="font-weight:600">£2,199.00</span></div>
        <div class="lr"><span>Full-frame mirrorless camera</span><span style="font-weight:600">£2,399.00</span></div>
        <div class="lr" style="border-top:1.5px solid var(--ink)"><span style="font-weight:600">Together</span><span style="font-weight:700;color:var(--ochre)">£4,598.00</span></div>
      </div>
      <div style="font:400 17px/1.45 Inter;color:var(--ink2);margin-top:10px">Both were under last year’s £2,500 limit. Your wristwatch is over it too, but already specified on your policy.</div>
    </div>
    <div class="card" style="position:absolute;left:794px;top:736px;width:634px;height:182px;padding:22px 32px;background:var(--forest);border-color:var(--forest);color:#F4EFE6">
      <div class="cardtitle" style="color:var(--mint)">Next renewal 2027-02-01</div>
      <div style="font-family:Fraunces;font-variation-settings:'opsz' 72;font-weight:430;font-size:29px;line-height:1.2;margin-top:12px">I suggest a refresh from 2027-01-25, so your list is current.</div>
      <div style="font:400 16px Plex;color:var(--mint);margin-top:12px">Quoted with clauses, not advice · nothing is sent</div>
    </div>
    {FOOT('04 / 04')}
    """
    return page(body, extra)

JOBS = {"thumbnail": thumbnail, "gallery-1-tonight-check": g1, "gallery-2-room-recall": g2,
        "gallery-3-burglary-fast-lane": g3, "gallery-4-seen-at-home-renewal": g4}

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
