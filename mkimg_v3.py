# v3 thumbnail + gallery mock-ups, updated for Skill v2.2.2 (5 Nov 2026, round 6): display title "Still Home", gallery 3
# timeline from the household (T9) data, word-first statuses everywhere. Brand-neutral, synthetic data only.
# Every figure comes from repo/round2/synthetic-library/headline-numbers.json or the fixtures it is computed from
# (tests/perfect-inventory.md, tests/timeline-perfect.md, tests/room-recall/T13-perfect.md,
#  tests/claims/burglary-perfect/, tests/renewal-perfect.md). Synthetic clock: inventory saved 2026-10-23,
# fire 27 Oct 21:40 GMT, burglary 28 Oct 18:00 to 29 Oct 08:00 GMT (pack prepared 2026-10-29, folder named by the
# incident start date: Claim-2026-10-28). Phone readability (users-uiux fix 8): no text below 26 px at 1500 px width.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, os, shutil

ROOT = '/workspace/work/ugreen'
HN = json.load(open(ROOT + '/repo/round2/synthetic-library/headline-numbers.json'))
inv, pol, bur = HN['inventory'], HN['policy'], HN['incidents']['burglary_with_inventory']
INV_DATE = HN['clock']['inventory_saved']            # 2026-10-23
CLAIM_FOLDER = 'Claim-2026-10-28'                   # incident start date (SKILL Step 15)
assert HN['clock']['burglary'].startswith('2026-10-28')
def gbp(x): return '\u00a3{:,.2f}'.format(x)
def gbp0(x): return '\u00a3{:,.0f}'.format(x)

FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FM = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
FMB = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
G = (11, 93, 59); LG = (232, 243, 237); DK = (30, 30, 30); GR = (85, 85, 85); W = (255, 255, 255)
AM = (138, 90, 0); AMBG = (255, 241, 214); RD = (180, 35, 24); LINE = (205, 214, 209); ALT = (245, 250, 247)
PALEG = (215, 235, 224); BADGEBG = (34, 34, 34); PAGEBG = (244, 246, 245)
BADGE = "Illustrative mock-up \u00b7 synthetic data \u00b7 not a NAS screenshot"
MIN_PX = 26
OUT = ROOT + '/img'

_cache = {}
def F(s, b=False, mono=False):
    k = (s, b, mono)
    if k not in _cache:
        _cache[k] = ImageFont.truetype((FMB if b else FM) if mono else (FB if b else FR), s)
    return _cache[k]

PROBLEMS = []; PAIRS = set()
class Canvas:
    def __init__(self, name, bg=W, size=(1500, 1000)):
        self.name = name; self.im = Image.new('RGB', size, bg); self.d = ImageDraw.Draw(self.im)
        self.W, self.H = size; self.bg = bg
    def t(self, xy, s, size, b=False, col=DK, mono=False, maxw=None, anchor='la', on=None):
        if size < MIN_PX: PROBLEMS.append(f'{self.name}: {size}px text "{s[:30]}"')
        PAIRS.add((col, on or self.bg, s[:24]))
        f = F(size, b, mono); w = self.d.textlength(s, font=f)
        if maxw and w > maxw + 0.5: PROBLEMS.append(f'{self.name}: "{s[:40]}" {w:.0f}>{maxw}')
        x, y = xy
        if anchor == 'ma': x = x - w / 2
        if anchor == 'ra': x = x - w
        if x < 0 or x + w > self.W: PROBLEMS.append(f'{self.name}: off-canvas "{s[:40]}"')
        self.d.text((x, y), s, font=f, fill=col); return w
    def lines(self, s, size, maxw, b=False, mono=False):
        f = F(size, b, mono); out = []; cur = ''
        for wd in s.split(' '):
            tst = (cur + ' ' + wd).strip()
            if self.d.textlength(tst, font=f) <= maxw: cur = tst
            else: out.append(cur); cur = wd
        return out + [cur]
    def wrap(self, xy, s, size, maxw, b=False, col=DK, lh=1.28, mono=False, on=None):
        x, y = xy; ls = self.lines(s, size, maxw, b, mono)
        if len(ls) > 1 and len(ls[-1].split()) == 1: PROBLEMS.append(f'{self.name}: orphan word "{ls[-1]}"')
        for ln in ls:
            self.t((x, y), ln, size, b, col, mono, maxw, on=on); y += int(size * lh)
        return y
    def rr(self, box, r=18, fill=W, outline=None, width=2): self.d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    def shadow(self, box, r=14, off=10, blur=14):
        sh = Image.new('L', self.im.size, 0); sd = ImageDraw.Draw(sh)
        x0, y0, x1, y1 = box; sd.rounded_rectangle((x0 + off // 2, y0 + off, x1 + off // 2, y1 + off), r, fill=90)
        sh = sh.filter(ImageFilter.GaussianBlur(blur)); dark = Image.new('RGB', self.im.size, (0, 0, 0))
        self.im.paste(Image.composite(dark, self.im, sh.point(lambda v: v * 0.55)), (0, 0)); self.d = ImageDraw.Draw(self.im)
    def badge(self, size=28, h=60):
        self.d.rectangle((0, self.H - h, self.W, self.H), fill=BADGEBG)
        self.t((self.W / 2, self.H - h + (h - size) / 2 - 3), BADGE, size, True, W, anchor='ma', maxw=self.W - 40, on=BADGEBG)
    def save(self, fn):
        self.im.save(os.path.join(OUT, fn), optimize=True)

def title(c, s, sub=None, size=46):
    c.t((56, 30), s, size, True, G, maxw=1390)
    if sub: c.t((58, 30 + size + 16), sub, 28, False, GR, maxw=1390)

STAT = {'ok': ('\u2713', 'Matched', G), 'check': ('?', 'Check', AM), 'no': ('\u2715', 'No value proof', RD)}

# ---------------- Thumbnail ----------------
def thumbnail():
    # Round 6: leads with the display name "Still Home" and a plain promise; legible at 300 px wide (scale 0.2).
    c = Canvas('thumbnail', LG)
    c.t((74, 58), 'Still Home', 146, True, DK, maxw=860)
    y = c.wrap((80, 262), 'Proof your valuables were still at home, for insurance claims.', 66, 850, True, G, 1.2)
    if y > 600: PROBLEMS.append('thumbnail promise too tall %d' % y)
    c.t((82, 610), 'Home Inventory Claim Pack', 46, True, DK, maxw=860)
    c.t((82, 674), 'UGREEN AI NAS Skill \u00b7 policy limits checked', 38, False, GR, maxw=860)
    box = (960, 110, 1420, 836); c.shadow(box); c.rr(box, 16, W, (190, 200, 195), 2)
    c.d.rectangle((960, 110, 1420, 212), fill=G); c.d.rounded_rectangle((960, 110, 1420, 140), 16, fill=G)
    c.t((1190, 136), 'Claim pack', 52, True, W, anchor='ma', maxw=420, on=G)
    lap = HN['incidents']['burglary_with_inventory']['seen_at_home_before_loss']['14-inch laptop']
    last = lap['last_at_home']; assert last == '2026-10-18'
    rows = [('Owned', '\u2713', None), ('Paid', '\u2713', None), ('Last seen', '\u2713', 'at home \u00b7 18 Oct'),
            ('Limits', '!', None), ('Unchanged', '\u2713', None)]
    y = 238
    for label, sym, sub in rows:                     # words first, symbol after (Skill rule since 2.2.0)
        col = AM if sym == '!' else G
        if sub:
            c.t((996, y - 6), label, 48, True, DK, maxw=318, on=W)
            c.t((998, y + 50), sub, 30, True, G, maxw=318, on=W)
        else:
            c.t((996, y + 6), label, 48, True, DK, maxw=318, on=W)
        c.d.ellipse((1320, y, 1384, y + 64), fill=AMBG if sym == '!' else LG, outline=col, width=4)
        c.t((1352, y + 5), sym, 44, True, col, anchor='ma', on=AMBG if sym == '!' else LG)
        y += 116
    c.badge(size=36, h=92)
    c.save('thumbnail.png')

# ---------------- Gallery 1: inventory ----------------
def gallery1():
    c = Canvas('gallery-1')
    c.t((56, 26), 'Inventory mode', 32, True, G)
    c.wrap((56, 70), 'Found before any loss: %s of kit over the %s single-item limit, not specified'
           % (gbp0(pol['over_limit_not_specified_value_gbp']), gbp0(pol['single_item_limit_gbp'])), 44, 1390, True, AM, 1.18)
    c.t((58, 192), 'Saved %s  \u00b7  12 items  \u00b7  %s receipted' % (INV_DATE, gbp(inv['total_receipted_value_gbp'])), 30, False, GR, maxw=1390)
    X0, X1 = 44, 960; cols = [62, 400, 682]
    y = 252; c.rr((X0, y, X1, y + 52), 10, G)
    for txt, x in zip(['Item \u00b7 last at home', 'Value proof', 'Status'], cols):
        c.t((x, y + 11), txt, 27, True, W, on=G)
    rows = [
        ('14-inch laptop', bur['seen_at_home_before_loss']['14-inch laptop']['last_at_home'], 'Receipt \u00a32,199', 'ok', 'Over limit'),
        ('Mirrorless camera', '2026-02-07', 'Receipt \u00a32,399', 'ok', 'Over limit'),
        ("Diver\u2019s wristwatch", '2023-01-03', 'Receipt \u00a33,950', 'ok', 'Specified'),
        ('Electric guitar', '2026-07-12', 'Receipt \u00a3749', 'ok', 'Found by text'),
        ('50mm prime lens', '2026-04-18', 'Statement \u00a3449', 'check', 'You confirm'),
        ('Hybrid bike', '2026-05-30', 'Value needed', 'no', 'photos, serial'),
    ]
    y += 52; rh = 84
    for i, (item, lp, val, st, note) in enumerate(rows):
        bg = ALT if i % 2 else W
        c.d.rectangle((X0, y, X1, y + rh), fill=bg)
        c.t((cols[0], y + 8), item, 28, True, DK, maxw=330, on=bg)
        old = lp == '2023-01-03'
        c.t((cols[0], y + 46), lp + (' !' if old else ''), 26, old, AM if old else GR, maxw=330, on=bg)
        c.t((cols[1], y + 24), val, 28, val != 'Value needed', RD if val == 'Value needed' else DK, maxw=270, on=bg)
        sym, word, scol = STAT[st]
        c.t((cols[2], y + 8), word + ' ' + sym, 26, True, scol, maxw=X1 - cols[2] - 8, on=bg)
        ncol = AM if note in ('Over limit', 'You confirm') else GR
        c.t((cols[2], y + 46), note + (' !' if note == 'Over limit' else ''), 26, note == 'Over limit', ncol, maxw=X1 - cols[2] - 8, on=bg)
        c.d.line((X0, y + rh, X1, y + rh), fill=LINE, width=1); y += rh
    c.t((cols[0], y + 14), '+ 6 more items, each Matched \u2713 with a receipt', 26, False, GR, maxw=880)
    # right column: policy box + proof score
    RX0, RX1 = 984, 1456
    c.rr((RX0, 252, RX1, 690), 16, AMBG, AM, 3)
    c.t((RX0 + 22, 268), 'Policy check', 30, True, AM, on=AMBG)
    c.t((RX0 + 22, 306), 'quoted, not advice', 26, False, AM, on=AMBG)
    yy = 352
    for s in ['Limit: laptop and camera over the %s limit (cl. %s), not specified (cl. 4.3)' % (gbp0(pol['single_item_limit_gbp']), pol['single_item_clause']),
              'Limit: unspecified valuables %s, over the %s limit (cl. %s)' % (gbp(pol['receipted_unspecified_valuables_gbp']), gbp0(pol['valuables_limit_gbp']), pol['valuables_clause'])]:
        yy = c.wrap((RX0 + 22, yy), s, 26, RX1 - RX0 - 44, False, DK, 1.25, on=AMBG) + 12
    yy = c.wrap((RX0 + 22, yy), 'Receipted total: %d%% of the %s sum insured (cl. 4.1), items on the NAS only'
                % (pol['receipted_total_pct_of_sum_insured'], gbp0(pol['sum_insured_gbp'])), 26, RX1 - RX0 - 44, False, GR, 1.25, on=AMBG)
    if yy > 690: PROBLEMS.append('gallery-1 policy box overflow %d' % yy)
    c.rr((RX0, 708, RX1, 922), 16, G)
    c.t((RX0 + 22, 722), 'Proof Score', 28, True, W, on=G)
    pw = c.t((RX0 + 20, 754), '%d%%' % inv['proof_score_pct'], 76, True, W, on=G)
    c.t((RX0 + 44 + pw, 772), '10 of 12 items', 28, True, W, maxw=RX1 - RX0 - pw - 60, on=G)
    c.t((RX0 + 44 + pw, 808), 'with both proofs', 26, False, W, maxw=RX1 - RX0 - pw - 60, on=G)
    c.t((RX0 + 22, 868), '%d%% once you confirm the lens' % inv['proof_score_after_confirming_statement_pct'], 26, False, PALEG, maxw=RX1 - RX0 - 40, on=G)
    c.badge()
    c.save('gallery-1-inventory.png')

# ---------------- Gallery 2: claim pack ----------------
def gallery2():
    c = Canvas('gallery-2', PAGEBG)
    c.t((56, 26), 'Incident mode: what your insurer receives', 46, True, G, maxw=1390)
    c.t((58, 90), '\u201cWe were burgled last night.\u201d \u2192 3 items \u00b7 %s \u00b7 %d evidence files,' % (gbp(bur['receipted_value_gbp']), bur['slim_pack_files']), 30, True, DK, maxw=1390)
    c.t((58, 130), 'all unchanged since the inventory', 30, True, DK, maxw=1390)
    # letter page
    box = (44, 192, 736, 924); c.shadow(box, off=8, blur=10); c.rr(box, 10, W, (200, 205, 202), 2)
    c.t((72, 210), '01-claim-letter', 28, True, G, on=W)
    sb = (68, 256, 712, 552); c.rr(sb, 8, LG, G, 2)
    summ = [('Incident', 'Burglary, 28\u201329 Oct'), ('', '18:00\u201308:00 GMT'), ('Crime ref', '[you add]'),
            ('Items', '3 \u00b7 %s' % gbp(bur['receipted_value_gbp'])), ('Evidence', '%d files, unchanged' % bur['slim_pack_files']),
            ('Camera', '2 events, on request')]
    yy = 272
    for k, v in summ:
        if k: c.t((88, yy), k, 26, True, DK, mono=True, on=LG)
        c.t((272, yy), v, 26, False, AM if v == '[you add]' else DK, mono=True, maxw=430, on=LG); yy += 45
    c.t((72, 574), '1. Diver\u2019s automatic wristwatch', 28, True, DK, maxw=650, on=W)
    blk = [('Purchase price', '\u00a33,950.00'), ('Replacement cost', '[you add]'),
           ('Last photo date (camera)', '2023-01-03'), ('Exhibits', 'E04, E05')]
    yy = 620
    for k, v in blk:
        c.t((96, yy), k, 26, False, GR, maxw=380, on=W); c.t((490, yy), v, 26, True, AM if v == '[you add]' else DK, maxw=220, on=W); yy += 44
    c.t((72, yy + 12), '2. 14-inch laptop \u00b7 3. Games console', 26, False, GR, maxw=650, on=W)
    c.t((72, yy + 62), 'Each block pastes into a claim form.', 26, False, GR, maxw=650, on=W)
    # evidence index
    ex0, ex1 = 764, 1456
    c.rr((ex0, 192, ex1, 574), 14, W, (200, 205, 202), 2)
    c.t((ex0 + 22, 208), '02-evidence-index', 28, True, G, on=W)
    hy = 254; c.d.rectangle((ex0 + 2, hy, ex1 - 2, hy + 46), fill=G)
    hx = [ex0 + 18, ex0 + 96, ex0 + 470]
    for txt, x in zip(['No.', 'Shows', 'Copy check'], hx): c.t((x, hy + 9), txt, 26, True, W, on=G)
    yy = hy + 46
    for i, (e, s) in enumerate([('E01', 'Laptop photo'), ('E02', 'Laptop serial label'), ('E03', 'Laptop receipt')]):
        bg = ALT if i % 2 else W
        c.d.rectangle((ex0 + 2, yy, ex1 - 2, yy + 54), fill=bg)
        c.t((hx[0], yy + 13), e, 26, True, DK, mono=True, on=bg)
        c.t((hx[1], yy + 13), s, 26, False, DK, maxw=360, on=bg)
        c.t((hx[2], yy + 13), 'Verified \u2713', 26, True, G, maxw=200, on=bg)
        yy += 54
    c.d.rectangle((ex0 + 2, yy, ex1 - 2, yy + 54), fill=LG)
    c.t((hx[0], yy + 13), 'E04\u2013E07', 26, True, DK, mono=True, on=LG)
    c.t((ex0 + 180, yy + 13), 'Copied and checked \u2713', 26, True, G, maxw=480, on=LG)
    yy += 54
    c.t((ex0 + 18, yy + 10), 'All %d unchanged since %s' % (bur['files_unchanged_since_inventory'], INV_DATE), 26, False, GR, maxw=660, on=W)
    # side files
    c.rr((ex0, 590, ex1, 924), 14, W, (200, 205, 202), 2)
    c.t((ex0 + 22, 604), 'Also in Claims/' + CLAIM_FOLDER, 28, True, G, maxw=650, on=W)
    side = [('03-incident-timeline', '2 camera events, nobody identified'),
            ('04-police-serial-list', 'laptop serial NG4Z\u2026Q6L4')]
    yy = 648
    for k, v in side:
        c.t((ex0 + 22, yy), k, 26, True, DK, mono=True, maxw=650, on=W); c.t((ex0 + 22, yy + 34), v, 26, False, GR, maxw=650, on=W); yy += 80
    c.rr((ex0 + 14, yy - 2, ex1 - 14, yy + 100), 10, AMBG, AM, 2)
    c.t((ex0 + 32, yy + 8), 'Flood or fire? 03-damage-record', 26, True, AM, maxw=640, on=AMBG)
    c.t((ex0 + 32, yy + 50), 'damage photos, before photos, costs', 26, False, DK, maxw=640, on=AMBG)
    if yy + 100 > 912: PROBLEMS.append('gallery-2 side box overflow %d' % (yy + 104))
    c.badge()
    c.save('gallery-2-claim-pack.png')

# ---------------- Gallery 3: still at home + Room Recall ----------------
MONTHS = ['N', 'D', 'J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O']   # 2025-11 to 2026-10
def strip(c, x, y, marks, on, s=40, gap=8):
    for i, m in enumerate(marks):
        x0 = x + i * (s + gap); box = (x0, y, x0 + s, y + s)
        if m == 'H': c.d.rounded_rectangle(box, 6, fill=G)
        elif m == 'E': c.d.ellipse((x0 + 4, y + 4, x0 + s - 4, y + s - 4), outline=GR, width=4)
        elif m == '?':
            c.d.rounded_rectangle(box, 6, outline=AM, width=3); c.t((x0 + s / 2, y + 3), '?', 28, True, AM, anchor='ma', on=on)
        else: c.d.line((x0 + 9, y + s / 2, x0 + s - 9, y + s / 2), fill=GR, width=4)

def gallery3():
    # Round 6: the timeline is the household's own burglary (T9 answer key in headline-numbers.json), not the separate
    # timeline test library: the stolen laptop seen at home in 11 of 12 months, no photo in April 2026.
    c = Canvas('gallery-3')
    title(c, 'Still at home before the loss, and what you never listed', None, size=42)
    sb = HN['incidents']['burglary_with_inventory']['seen_at_home_before_loss']
    lap, con, wat = sb['14-inch laptop'], sb['Handheld games console'], sb["Diver's automatic wristwatch"]
    assert HN['incidents']['burglary_with_inventory']['seen_at_home_window'] == '2025-11 to 2026-10'
    assert lap['months'] == 11 and lap['months_without_photo'] == ['2026-04'] and con['months'] == 1 and wat['months'] == 0
    # left: seen at home before the burglary
    L0, L1 = 44, 740
    c.rr((L0, 112, L1, 924), 18, LG, G, 2)
    c.t((L0 + 26, 130), 'Seen at home before the burglary', 30, True, G, maxw=L1 - L0 - 52, on=LG)
    c.t((L0 + 26, 170), 'The 3 stolen items \u00b7 Nov 2025 to Oct 2026,', 26, False, GR, maxw=L1 - L0 - 52, on=LG)
    c.t((L0 + 26, 202), 'by photo date and place', 26, False, GR, maxw=L1 - L0 - 52, on=LG)
    sx = L0 + 26; s = 40; gap = 9
    my = 248
    for i, m in enumerate(MONTHS):
        c.t((sx + i * (s + gap) + s / 2, my), m, 26, True, GR, anchor='ma', on=LG)
    con_marks = ''.join('H' if mo == con['last_at_home'][:7] else '-' for mo in
                        ['2025-11', '2025-12'] + ['2026-%02d' % k for k in range(1, 11)])
    items = [('14-inch laptop', 'HHHHH-HHHHHH', 'Seen at home: %d of 12' % lap['months'],
              'Not seen in April 2026 \u00b7 last at home %s' % lap['last_at_home'], G),
             ('Games console', con_marks, 'Seen at home: %d of 12' % con['months'], 'Last at home %s' % con['last_at_home'], DK),
             ('Wristwatch', '------------', 'Seen at home: 0 of 12', 'Weakest proof \u00b7 last at home %s' % wat['last_at_home'], AM)]
    assert items[0][1][5] == '-' and items[0][1].count('H') == lap['months'] and con_marks.count('H') == con['months']
    y = 294
    for name, marks, count, sub, col in items:
        c.t((sx, y), name, 30, True, DK, maxw=300, on=LG)
        c.t((L1 - 26, y + 2), count, 28, True, col, anchor='ra', maxw=380, on=LG)
        strip(c, sx, y + 44, marks, LG, s, gap)
        c.wrap((sx, y + 92), sub, 26, L1 - sx - 24, False, AM if col == AM else GR, 1.2, on=LG)
        y += 160
    leg = [('at home', 'H'), ('no photo', '-')]          # words first, symbol after
    ly = 790; lx = sx
    for w, m in leg:
        tw = c.t((lx, ly + 1), w, 26, False, DK, on=LG); strip(c, lx + tw + 14, ly, m, LG, 34, 0); lx += 300
    c.t((sx, 852), 'Positions are never saved.', 26, False, GR, on=LG)
    # right: Room Recall (T13 fire, living room)
    R0, R1 = 764, 1456
    c.rr((R0, 112, R1, 924), 18, W, G, 2)
    # Round 9: a separate test case (T13, a fire), so it must not read as the burglary. The fire room's listed items
    # come from headline-numbers.json; the handheld console is counted but not named, so it is not confused with the
    # stolen one on the left.
    rr = HN['room_recall']['fire_living_room']
    assert rr['photos_checked'] == 4 and len(rr['on_inventory']) == 3
    c.t((R0 + 26, 130), 'Room Recall: a separate test', 30, True, G, on=W)
    c.t((R0 + 26, 172), 'A fire in the living room \u00b7 4 photos', 26, False, GR, maxw=R1 - R0 - 40, on=W)
    c.t((R0 + 26, 204), 'from the year before', 26, False, GR, maxw=R1 - R0 - 40, on=W)
    yy = 248
    c.t((R0 + 26, yy), 'On your list \u2713  3 items', 28, True, G, on=W); yy += 42
    shown = [n for n in rr['on_inventory'] if 'console' not in n]
    c.t((R0 + 26, yy), ', '.join(shown) + ', 1 more', 28, False, DK, maxw=R1 - R0 - 40, on=W); yy += 40
    yy += 12
    c.rr((R0 + 16, yy, R1 - 16, yy + 262), 14, AMBG, AM, 3)
    c.t((R0 + 36, yy + 16), '2 items you never listed +', 30, True, AM, on=AMBG)
    ry = yy + 68
    for nm, seen in [('Soundbar', 'seen Dec 2025 to Jul 2026'), ('Stand mixer', 'seen May 2026')]:
        c.t((R0 + 36, ry), nm, 30, True, DK, on=AMBG)
        c.t((R0 + 36, ry + 42), seen, 26, False, DK, on=AMBG)
        c.t((R1 - 96, ry + 18), 'tick', 26, False, GR, anchor='ra', on=AMBG)
        c.d.rounded_rectangle((R1 - 84, ry + 14, R1 - 46, ry + 52), 6, fill=W, outline=AM, width=3)
        ry += 96
    yy += 284
    c.t((R0 + 26, yy), 'Unsure ?  small device, shown, never added', 26, False, GR, maxw=R1 - R0 - 40, on=W)
    c.t((R0 + 26, yy + 38), 'Used only for dates: 1 photo with a person.', 26, False, GR, maxw=R1 - R0 - 40, on=W)
    c.t((R0 + 26, yy + 76), 'Not used: 1 away from home, 1 after the fire.', 26, False, GR, maxw=R1 - R0 - 40, on=W)
    if yy + 110 > 830: PROBLEMS.append('gallery-3 right column overflow %d' % (yy + 140))
    c.rr((R0 + 16, 840, R1 - 16, 908), 34, G)
    c.t(((R0 + R1) / 2, 855), 'Nothing is added without your tick', 28, True, W, anchor='ma', maxw=R1 - R0 - 60, on=G)
    c.badge()
    c.save('gallery-3-still-at-home-room-recall.png')

# ---------------- Gallery 4: Renewal Watch ----------------
def gallery4():
    c = Canvas('gallery-4', PAGEBG)
    title(c, 'Renewal Watch: last year\u2019s policy vs this year\u2019s', '2025\u201326 vs 2026\u201327 \u00b7 quoted with clauses, not advice')
    L0, L1 = 44, 800
    c.rr((L0, 172, L1, 924), 16, W, (200, 205, 202), 2)
    c.t((L0 + 24, 190), 'What changed', 30, True, G, on=W)
    hy = 240; c.d.rectangle((L0 + 2, hy, L1 - 2, hy + 48), fill=G)
    cx = [L0 + 20, L0 + 380, L0 + 568]
    for txt, x in zip(['Term (clause)', 'Last year', 'This year'], cx): c.t((x, hy + 10), txt, 26, True, W, on=G)
    rows = [('Single item (4.2)', '\u00a32,500', '\u00a31,500', True), ('Valuables (4.4)', '\u00a37,500', '\u00a35,000', True),
            ('Outbuildings (4.7)', '\u00a31,500', '\u00a31,000', False), ('Away from home (4.8)', '\u00a32,500', '\u00a32,000', False),
            ('Excess (6.1)', '\u00a350', '\u00a3100', False), ('Notify within (8.1)', '60 days', '30 days', False)]
    yy = hy + 48
    for i, (k, a, b, hot) in enumerate(rows):
        bg = AMBG if hot else (ALT if i % 2 else W)
        c.d.rectangle((L0 + 2, yy, L1 - 2, yy + 74), fill=bg)
        c.t((cx[0], yy + 21), k, 28, hot, DK, maxw=360, on=bg)
        c.t((cx[1], yy + 21), a, 28, False, GR, maxw=190, on=bg)
        c.t((cx[2], yy + 21), '\u2192 ' + b, 28, True, AM if hot else DK, maxw=180, on=bg)
        c.d.line((L0 + 2, yy + 74, L1 - 2, yy + 74), fill=LINE, width=1); yy += 74
    c.t((L0 + 24, yy + 22), 'Unchanged: \u00a350,000 sum insured (4.1)', 26, False, GR, maxw=720, on=W)
    c.wrap((L0 + 24, yy + 72), 'The limits check then re-runs on your inventory.', 26, 720, False, DK, 1.25, on=W)
    R0, R1 = 824, 1456
    c.rr((R0, 172, R1, 640), 16, AMBG, AM, 3)
    c.t((R0 + 24, 190), 'Now over the limit,', 32, True, AM, on=AMBG)
    c.t((R0 + 24, 232), 'not specified', 32, True, AM, on=AMBG)
    yy = 296
    for nm, v in [('14-inch laptop', '\u00a32,199.00'), ('Mirrorless camera', '\u00a32,399.00')]:
        c.t((R0 + 24, yy), nm, 28, False, DK, on=AMBG); c.t((R1 - 24, yy), v, 28, True, DK, anchor='ra', on=AMBG); yy += 50
    c.d.line((R0 + 24, yy + 4, R1 - 24, yy + 4), fill=AM, width=2)
    c.t((R0 + 24, yy + 16), 'Together', 28, True, DK, on=AMBG)
    c.t((R1 - 24, yy + 16), gbp(pol['over_limit_not_specified_value_gbp']), 28, True, AM, anchor='ra', on=AMBG)
    c.wrap((R0 + 24, yy + 72), 'Both were under last year\u2019s \u00a32,500 limit.', 26, R1 - R0 - 48, False, DK, 1.25, on=AMBG)
    c.wrap((R0 + 24, yy + 140), 'Unspecified valuables (%s) are now over the \u00a35,000 limit.' % gbp(pol['receipted_unspecified_valuables_gbp']), 26, R1 - R0 - 48, False, DK, 1.25, on=AMBG)
    c.rr((R0, 660, R1, 924), 16, G)
    c.t((R0 + 24, 678), 'Renews %s' % pol['renews'], 32, True, W, on=G)
    c.wrap((R0 + 24, 730), 'I suggest a refresh from %s, so the list is current.' % pol['refresh_suggested_from'], 26, R1 - R0 - 48, False, W, 1.25, on=G)
    c.wrap((R0 + 24, 830), 'Nothing is sent to your insurer.', 26, R1 - R0 - 48, False, PALEG, 1.25, on=G)
    c.badge()
    c.save('gallery-4-renewal-watch.png')

# ---------------- contrast check (WCAG 2.x) ----------------
def lum(c):
    def ch(v):
        v /= 255; return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c; return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)
def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + 0.05) / (lb + 0.05)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    import sys  # round 9: pass names to rebuild only some images (gallery2 predates the current headline-numbers keys)
    for fn in (sys.argv[1:] or ['thumbnail', 'gallery1', 'gallery2', 'gallery3', 'gallery4']): globals()[fn]()
    worst = {}
    for fg, bg, s in PAIRS:
        r = ratio(fg, bg); key = (fg, bg)
        if key not in worst: worst[key] = (r, s)
    for (fg, bg), (r, s) in sorted(worst.items(), key=lambda kv: kv[1][0]):
        print(f'contrast {r:5.2f}:1 fg{fg} on bg{bg} e.g. "{s}"' + ('  <-- FAIL' if r < 4.5 else ''))
    print('\n'.join(PROBLEMS) if PROBLEMS else 'no overflow, orphan or small-text problems detected')
