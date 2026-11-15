# v2 thumbnail + gallery mock-ups (30 Oct 2026). Brand-neutral, synthetic data only.
# Figures come from repo/round2/synthetic-library/headline-numbers.json and the answer key (out/expected.json,
# tests/perfect-inventory.md, tests/claims/burglary-perfect). Illustrative dates sit inside the Hackathon Period
# and not after 30 Oct 2026: inventory saved 2026-10-23, burglary 28 Oct 18:00 to 29 Oct 08:00 GMT (UK clocks went
# back on 25 Oct 2026), claim folder 2026-10-29. Exhibits are numbered in item-block order (highest price first).
INV_DATE = '2026-10-23'; CLAIM_DATE = '2026-10-29'
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json

HN = json.load(open('/workspace/work/ugreen/repo/round2/synthetic-library/headline-numbers.json'))
inv, pol, bur = HN['inventory'], HN['policy'], HN['incidents']['burglary_with_inventory']
def gbp(x): return '\u00a3{:,.2f}'.format(x)
def gbp0(x): return '\u00a3{:,.0f}'.format(x)
DRILL = inv['burglary_drill'].replace('GBP ', '\u00a3')

FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FM = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
FMB = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
G = (11, 93, 59); LG = (232, 243, 237); DK = (30, 30, 30); GR = (85, 85, 85); W = (255, 255, 255)
AM = (138, 90, 0); AMBG = (255, 241, 214); RD = (180, 35, 24); LINE = (205, 214, 209)
BADGE = "Illustrative mock-up \u00b7 synthetic data \u00b7 not a NAS screenshot"
_cache = {}
def F(s, b=False, mono=False):
    k = (s, b, mono)
    if k not in _cache:
        _cache[k] = ImageFont.truetype((FMB if b else FM) if mono else (FB if b else FR), s)
    return _cache[k]

PROBLEMS = []
class Canvas:
    def __init__(self, name, bg=W, size=(1500, 1000)):
        self.name = name; self.im = Image.new('RGB', size, bg); self.d = ImageDraw.Draw(self.im)
        self.W, self.H = size
    def t(self, xy, s, size, b=False, col=DK, mono=False, maxw=None, anchor='la'):
        f = F(size, b, mono); w = self.d.textlength(s, font=f)
        if maxw and w > maxw: PROBLEMS.append(f'{self.name}: "{s[:40]}" {w:.0f}>{maxw}')
        x, y = xy
        if anchor == 'ma': x = x - w / 2
        if anchor == 'ra': x = x - w
        if x < 0 or x + w > self.W: PROBLEMS.append(f'{self.name}: off-canvas "{s[:40]}"')
        self.d.text((x, y), s, font=f, fill=col); return w
    def wrap(self, xy, s, size, maxw, b=False, col=DK, lh=1.3, mono=False):
        f = F(size, b, mono); words = s.split(); lines = []; cur = ''
        for wd in words:
            tst = (cur + ' ' + wd).strip()
            if self.d.textlength(tst, font=f) <= maxw: cur = tst
            else: lines.append(cur); cur = wd
        lines.append(cur); x, y = xy
        for ln in lines:
            self.t((x, y), ln, size, b, col, mono, maxw); y += int(size * lh)
        return y
    def rr(self, box, r=18, fill=W, outline=None, width=2): self.d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    def shadow(self, box, r=14, off=10, blur=14):
        sh = Image.new('L', self.im.size, 0); sd = ImageDraw.Draw(sh)
        x0, y0, x1, y1 = box; sd.rounded_rectangle((x0 + off // 2, y0 + off, x1 + off // 2, y1 + off), r, fill=90)
        sh = sh.filter(ImageFilter.GaussianBlur(blur)); dark = Image.new('RGB', self.im.size, (0, 0, 0))
        self.im.paste(Image.composite(dark, self.im, sh.point(lambda v: v * 0.55)), (0, 0)); self.d = ImageDraw.Draw(self.im)
    def badge(self, size=26, h=58):
        self.d.rectangle((0, self.H - h, self.W, self.H), fill=(34, 34, 34))
        self.t((self.W / 2, self.H - h + (h - size) / 2 - 3), BADGE, size, True, W, anchor='ma', maxw=self.W - 40)
    def save(self, path): self.im.save(path, optimize=True)

def status(c, xy, kind, size=24):
    sym, word, col = {'ok': ('\u2713', 'Matched', G), 'check': ('?', 'Check', AM), 'no': ('\u2715', 'No proof', RD)}[kind]
    x, y = xy; w = c.t((x, y), sym + ' ' + word, size, True, col); return w

# ---------------- Thumbnail ----------------
def thumbnail():
    c = Canvas('thumbnail', LG)
    c.t((80, 70), 'Burgled', 128, True, DK, maxw=860)
    c.t((80, 215), 'or flooded?', 128, True, DK, maxw=860)
    c.t((84, 392), 'Prove what you owned,', 58, True, G, maxw=860)
    c.t((84, 462), 'what it cost, and that', 58, True, G, maxw=860)
    c.t((84, 532), 'it was still at home.', 58, True, G, maxw=860)
    c.t((86, 640), 'Home Inventory Claim Pack', 46, True, DK, maxw=860)
    c.t((86, 706), 'A UGREEN AI NAS Skill', 40, False, GR, maxw=860)
    # paper document
    box = (960, 120, 1420, 830); c.shadow(box); c.rr(box, 16, W, (190, 200, 195), 2)
    c.d.rectangle((960, 120, 1420, 222), fill=G); c.d.rounded_rectangle((960, 120, 1420, 150), 16, fill=G)
    c.t((1190, 146), 'Claim pack', 52, True, W, anchor='ma', maxw=420)
    rows = [('Owned', '\u2713'), ('Paid', '\u2713'), ('Still at home', '\u2713'), ('Limits', '!'), ('Unchanged', '\u2713')]
    y = 250
    for label, sym in rows:
        col = AM if sym == '!' else G
        c.d.ellipse((996, y, 1060, y + 64), fill=AMBG if sym == '!' else LG, outline=col, width=4)
        c.t((1028, y + 5), sym, 44, True, col, anchor='ma')
        c.t((1086, y + 9), label, 40 if len(label) > 9 else 48, True, DK, maxw=316)
        y += 114
    c.badge(size=36, h=92)
    c.save('/workspace/work/ugreen/img/thumbnail.png')

# ---------------- Gallery 1: inventory ----------------
def gallery1():
    c = Canvas('gallery-1')
    c.t((60, 34), 'Inventory mode: proof before you need it', 50, True, G, maxw=1380)
    c.t((62, 100), 'Home Inventory saved ' + INV_DATE + '  \u00b7  12 items  \u00b7  %s receipted (10 items)' % gbp(inv['total_receipted_value_gbp']), 27, False, GR, maxw=1380)
    # table
    X0, X1 = 50, 952; cols = [62, 332, 492, 736]
    y = 160; c.rr((X0, y, X1, y + 50), 10, G)
    for txt, x in zip(['Item \u00b7 last photo', 'Ownership', 'Value proof', 'Status'], cols):
        c.t((x, y + 11), txt, 24, True, W)
    rows = [
        ('14-inch laptop', '2026-03-14', 'photos, serial', 'Receipt \u00a32,199.00', 'ok', 'Over limit'),
        ('Mirrorless camera', '2026-02-07', 'photos, serial', 'Receipt \u00a32,399.00', 'ok', 'Over limit'),
        ("Diver\u2019s wristwatch", '2023-01-03', 'photos', 'Receipt \u00a33,950.00', 'ok', 'Specified'),
        ('Electric guitar', '2026-07-12', 'photos', 'Receipt \u00a3749.00', 'ok', 'Found by text'),
        ('50mm prime lens', '2026-04-18', 'photo', 'Statement \u00a3449.00', 'check', 'You confirm'),
        ('Hybrid bike', '2026-05-30', 'photo, serial', 'Value needed', 'no', ''),
    ]
    y += 50; rh = 76
    for i, (item, lp, own, val, st, note) in enumerate(rows):
        if i % 2 == 1: c.d.rectangle((X0, y, X1, y + rh), fill=(245, 250, 247))
        c.t((cols[0], y + 9), item, 24, True, DK, maxw=260)
        old = lp == '2023-01-03'
        c.t((cols[0], y + 42), ('last photo ' + lp) + (' !' if old else ''), 19, old, AM if old else GR, maxw=260)
        c.t((cols[1], y + 22), own, 21, False, DK, maxw=148)
        c.t((cols[2], y + 22), val, 21, val != 'Value needed', RD if val == 'Value needed' else DK, maxw=236)
        sw = status(c, (cols[3], y + 9), st, 21)
        if cols[3] + sw > X1 - 6: PROBLEMS.append('gallery-1 status overflow')
        if note:
            ncol = AM if note in ('Over limit', 'You confirm') else GR
            c.t((cols[3], y + 42), ('! ' if note == 'Over limit' else '') + note, 20, note == 'Over limit', ncol, maxw=175)
        c.d.line((X0, y + rh, X1, y + rh), fill=LINE, width=1); y += rh
    c.t((cols[0], y + 12), '+ 6 more items, each \u2713 Matched to a receipt', 22, False, GR, maxw=860)
    # policy box
    py = y + 56
    c.rr((X0, py, X1, 924), 14, AMBG, AM, 2)
    c.t((X0 + 20, py + 14), 'Policy check (quoted, not advice)', 24, True, AM, maxw=850)
    lines = ['! 3 items above the %s single-item limit (cl. %s): %s' % (gbp0(pol['single_item_limit_gbp']), pol['single_item_clause'], gbp(pol['over_limit_value_gbp'])),
             '! Laptop and camera not specified (cl. 4.3): %s' % gbp(pol['over_limit_not_specified_value_gbp']),
             '! Unspecified valuables %s vs %s limit (cl. %s)' % (gbp(pol['receipted_unspecified_valuables_gbp']), gbp0(pol['valuables_limit_gbp']), pol['valuables_clause']),
             'Receipted total is %d%% of the %s sum insured (cl. 4.1)' % (pol['receipted_total_pct_of_sum_insured'], gbp0(pol['sum_insured_gbp']))]
    ly = py + 50
    for ln in lines:
        c.t((X0 + 20, ly), ln, 21, False, DK, maxw=850); ly += 31
    if ly > 924: PROBLEMS.append('gallery-1 policy box overflow %d' % ly)
    # right column
    RX0, RX1 = 975, 1450
    c.rr((RX0, 160, RX1, 400), 18, G)
    c.t((RX0 + 26, 176), 'Proof Score', 28, True, W)
    pw = c.t((RX0 + 24, 212), '%d%%' % inv['proof_score_pct'], 96, True, W)
    c.t((RX0 + 48 + pw, 240), '10 of 12', 30, True, W, maxw=RX1 - RX0 - pw - 70)
    c.t((RX0 + 48 + pw, 278), 'items proven', 24, False, W, maxw=RX1 - RX0 - pw - 70)
    c.t((RX0 + 26, 350), '%d%% once you confirm the lens line' % inv['proof_score_after_confirming_statement_pct'], 21, False, (215, 235, 224), maxw=430)
    c.rr((RX0, 418, RX1, 590), 18, LG, G, 2)
    c.t((RX0 + 24, 432), 'Burglary drill', 26, True, G)
    c.wrap((RX0 + 24, 470), '\u201c' + DRILL + '\u201d', 23, RX1 - RX0 - 48, False, DK, 1.3)
    c.rr((RX0, 608, RX1, 924), 18, W, LINE, 2)
    c.t((RX0 + 24, 624), 'Three cheapest fixes', 26, True, G)
    fixes = [('Confirm the lens statement', 'line \u2192 Proof Score %d%%' % inv['proof_score_after_confirming_statement_pct']),
             ('Re-photograph the watch', '(last photo 2023-01-03)'),
             ('Save a receipt or statement', 'for the bike')]
    fy = 672
    for i, (a, b) in enumerate(fixes):
        c.d.ellipse((RX0 + 24, fy + 2, RX0 + 58, fy + 36), fill=G)
        c.t((RX0 + 41, fy + 5), str(i + 1), 22, True, W, anchor='ma')
        c.t((RX0 + 72, fy), a, 22, True, DK, maxw=370); c.t((RX0 + 72, fy + 30), b, 21, False, GR, maxw=370)
        fy += 82
    c.badge()
    c.save('/workspace/work/ugreen/img/gallery-1-inventory.png')

# ---------------- Gallery 2: claim pack ----------------
def gallery2():
    c = Canvas('gallery-2', (244, 246, 245))
    c.t((60, 34), 'Incident mode: what your insurer receives', 50, True, G, maxw=1380)
    c.t((62, 100), '\u201cWe were burgled last night.\u201d  Claims/Claim-' + CLAIM_DATE + '  \u00b7  slim pack: %d files, %d approvals' % (bur['slim_pack_files'], bur['slim_pack_prompts']), 26, False, GR, maxw=1380)
    # letter page
    box = (50, 160, 730, 920); c.shadow(box, off=8, blur=10); c.rr(box, 10, W, (200, 205, 202), 2)
    c.t((80, 182), '01-claim-letter', 26, True, G)
    sb = (80, 228, 700, 548); c.rr(sb, 8, LG, G, 2)
    summ = [('CLAIM SUMMARY', 'prepared ' + CLAIM_DATE),
            ('Incident', 'Burglary \u00b7 18:00\u201308:00 GMT'),
            ('Crime ref', '________'),
            ('Items', '3 \u00b7 %s (receipts)' % gbp(bur['receipted_value_gbp'])),
            ('Proof', '3 ownership and value'),
            ('Evidence', '%d files, all fingerprinted' % bur['slim_pack_files']),
            ('Baseline', '%d unchanged since %s' % (bur['files_unchanged_since_inventory'], INV_DATE)),
            ('Camera', '2 events, footage on request')]
    yy = 244
    for i, (k, v) in enumerate(summ):
        if i == 0:
            c.t((100, yy), k, 22, True, G, mono=True); c.t((330, yy), v, 21, False, GR, mono=True, maxw=390)
        else:
            c.t((100, yy), k, 21, True, DK, mono=True); c.t((250, yy), v, 21, False, DK, mono=True, maxw=470)
        yy += 37
    c.t((80, 568), '1. Diver\u2019s automatic wristwatch', 23, True, DK, maxw=650)
    blk = [('Purchase price (receipt)', '\u00a33,950.00'), ('Replacement cost', '[you add]'),
           ('Last photographed', '2023-01-03'), ('Ownership proof', 'E01 photo'), ('Value proof', 'E02 receipt'),
           ('Specified item', 'yes, in schedule')]
    yy = 606
    for k, v in blk:
        c.t((104, yy), k, 20, False, GR, maxw=330); c.t((440, yy), v, 20, True, DK, maxw=300); yy += 34
    c.t((80, yy + 10), '2. 14-inch laptop  \u00b7  3. Handheld games console', 21, False, GR, maxw=650)
    c.d.line((80, yy + 52, 700, yy + 52), fill=LINE, width=2)
    c.t((80, yy + 64), 'Each block pastes into an online claim form.', 20, False, GR, maxw=650)
    # evidence index
    ex0, ex1 = 760, 1450
    c.rr((ex0, 160, ex1, 676), 14, W, (200, 205, 202), 2)
    c.t((ex0 + 24, 178), '02-evidence-index', 26, True, G)
    hdr_y = 222; c.d.rectangle((ex0 + 2, hdr_y, ex1 - 2, hdr_y + 42), fill=G)
    hx = [ex0 + 18, ex0 + 80, ex0 + 300, ex0 + 412]
    for txt, x in zip(['No.', 'Shows', 'Copy', 'Baseline'], hx): c.t((x, hdr_y + 9), txt, 21, True, W)
    exh = [('E01', 'Watch photo'), ('E02', 'Watch receipt'), ('E03', 'Laptop photo'), ('E04', 'Laptop serial label'),
           ('E05', 'Laptop receipt'), ('E06', 'Console photo'), ('E07', 'Console receipt')]
    yy = hdr_y + 42
    for i, (e, s) in enumerate(exh):
        if i % 2: c.d.rectangle((ex0 + 2, yy, ex1 - 2, yy + 52), fill=(245, 250, 247))
        c.t((hx[0], yy + 13), e, 21, True, DK, mono=True)
        c.t((hx[1], yy + 13), s, 21, False, DK, maxw=210)
        c.t((hx[2], yy + 13), '\u2713 match', 20, True, G, maxw=94)
        c.t((hx[3], yy + 14), 'unchanged since ' + INV_DATE, 18, False, DK, maxw=268)
        yy += 52
    c.t((ex0 + 20, yy + 14), 'E05 fingerprint  eca88721\u2026163c7f6', 19, False, GR, mono=True, maxw=620)
    # side files
    c.rr((ex0, 694, ex1, 920), 14, W, (200, 205, 202), 2)
    c.t((ex0 + 24, 710), 'Also in the pack', 24, True, G)
    side = [('03-incident-timeline', '2 camera events, nobody identified'),
            ('04-police-serial-list', 'laptop serial NG4Z\u2026Q6L4'),
            ('evidence/', 'copies only; originals untouched')]
    yy = 752
    for k, v in side:
        c.t((ex0 + 24, yy), k, 19, True, DK, mono=True, maxw=280); c.t((ex0 + 320, yy + 1), v, 19, False, GR, maxw=350); yy += 52
    c.badge()
    c.save('/workspace/work/ugreen/img/gallery-2-claim-pack.png')

def _wrap_lines(c, s, size, maxw, b):
    f = F(size, b); lines = []; cur = ''
    for wd in s.split():
        tst = (cur + ' ' + wd).strip()
        if c.d.textlength(tst, font=f) <= maxw: cur = tst
        else: lines.append(cur); cur = wd
    return lines + [cur]

# ---------------- Gallery 3: four steps ----------------
def gallery3():
    c = Canvas('gallery-3')
    c.t((60, 34), 'You stay in control at every step', 50, True, G, maxw=1380)
    c.t((62, 100), 'Two checkpoints are yours: you check what goes in, and you approve every write.', 26, False, GR, maxw=1380)
    steps = [
        ('1', 'Ask', '\u201cWe were burgled last night.\u201d', ['Window 18:00\u201308:00', 'confirmed in one line', 'Crime ref asked once'], 'file-agent: saved inventory', 'Skill confirms'),
        ('2', 'Check', 'Reply \u201c2, 4, 7\u201d', ['3 items, ' + gbp(bur['receipted_value_gbp']), 'Camera timeline,', 'nobody identified'], 'photo-, document-, security-monitor-agent', 'You check'),
        ('3', 'Approve', '%d files, %d approvals' % (bur['slim_pack_files'], bur['slim_pack_prompts']), ['Count announced first', 'Running tally', 'Copied, never moved'], 'file-agent: mkdir, copy', 'You approve'),
        ('4', 'Pack', 'Claim-' + CLAIM_DATE, ['Letter, E01\u2013E07 index', 'Police serial list', 'All %d unchanged' % bur['files_unchanged_since_inventory']], 'document-, knowledge-, file-agent: letter, save, sha256sum', 'Skill builds'),
    ]
    x = 71; cw = 320; gap = 26; top = 172
    for i, (n, name, quote, lines, agents, chk) in enumerate(steps):
        x0 = x + i * (cw + gap); x1 = x0 + cw
        hl = chk is not None and chk.startswith('You')
        c.rr((x0, top, x1, 840), 20, AMBG if hl else LG, AM if hl else G, 3)
        c.d.ellipse((x0 + 24, top + 24, x0 + 96, top + 96), fill=G)
        c.t((x0 + 60, top + 36), n, 40, True, W, anchor='ma')
        c.t((x0 + 108, top + 38), name, 40 if len(name) > 5 else 42, True, DK, maxw=cw - 130)
        if hl:
            c.rr((x0 + 24, top + 120, x1 - 24, top + 172), 26, W, AM, 3)
            c.t(((x0 + x1) / 2, top + 130), '\u2713 ' + chk, 26, True, AM, anchor='ma', maxw=cw - 60)
        else:
            c.rr((x0 + 24, top + 120, x1 - 24, top + 172), 26, W, G, 2)
            c.t(((x0 + x1) / 2, top + 131), chk, 24, False, G, anchor='ma', maxw=cw - 60)
        qy = top + 200
        nq = len(_wrap_lines(c, quote, 22, cw - 66, True))
        qh = 84; th = int(22 * 1.3) * nq - int(22 * 0.3)
        c.rr((x0 + 20, qy, x1 - 20, qy + qh), 14, W, LINE, 2)
        c.wrap((x0 + 36, qy + (qh - th) // 2 - 3), quote, 22, cw - 66, True, DK, 1.3)
        ly = qy + 124
        for ln in lines:
            c.t((x0 + 28, ly), ln, 24, False, DK, maxw=cw - 44); ly += 54
        c.d.line((x0 + 24, 730, x1 - 24, 730), fill=LINE, width=2)
        c.wrap((x0 + 28, 746), agents, 20, cw - 56, False, GR, 1.3)
        if i < 3:
            ax = x1 + 2; ay = 490
            c.d.polygon([(ax + 2, ay - 16), (ax + 22, ay), (ax + 2, ay + 16)], fill=G)
    c.t((750, 870), 'Read-only cameras  \u00b7  nobody identified  \u00b7  originals never moved', 25, True, G, anchor='ma', maxw=1400)
    c.badge()
    c.save('/workspace/work/ugreen/img/gallery-3-agents.png')

thumbnail(); gallery1(); gallery2(); gallery3()
print('\n'.join(PROBLEMS) if PROBLEMS else 'no overflow detected')
