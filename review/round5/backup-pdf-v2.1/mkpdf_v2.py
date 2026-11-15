# Builds the v2 proposal PDF and answers-v2.txt from answers_v2.py.
# Run from repo/proposal:  python3 mkpdf_v2.py
import re, shutil
from reportlab.lib.pagesizes import A4 as PAGE
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
                                TableStyle, Flowable, KeepTogether)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon, PolyLine
from reportlab.graphics import renderPDF
from xml.sax.saxutils import escape

exec(open('answers_v2.py').read())

pdfmetrics.registerFont(TTFont('DV', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))

GREEN = colors.HexColor('#0B5D3B'); PALE = colors.HexColor('#E8F3ED'); TEXT = colors.HexColor('#1E1E1E')
GREY = colors.HexColor('#555555'); AMBER = colors.HexColor('#8A5A00'); AMBERBG = colors.HexColor('#FFF1D6')
USERBG = colors.HexColor('#EEEEEE'); RULE = colors.HexColor('#BBBBBB')

SYMS = '\u2192\u2713\u2715\u2265\u25cb'
def mark(t, bold=False):
    """Escape and wrap glyphs Helvetica lacks in DejaVu."""
    t = escape(t)
    f = 'DVB' if bold else 'DV'
    return re.sub('([' + SYMS + '])', r'<font name="%s">\1</font>' % f, t)

# ---------- word count ----------
def wc(s): return len([t for t in s.split() if re.search(r'[A-Za-z0-9]', t)])
def wc_strict(s): return len([t for t in re.split(r'[\s/\u2013\u2014-]+', s) if re.search(r'[A-Za-z0-9]', t)])
ANS = answer_texts(); FIGT = figure_texts()
WC_ANS = sum(wc(a) for a in ANS); WC_FIG = sum(wc(v) for v in FIGT.values())
WC_TOTAL = WC_ANS + WC_FIG
WC_STRICT = sum(wc_strict(a) for a in ANS)
assert WC_ANS <= 490 and WC_STRICT <= 495, (WC_ANS, WC_STRICT)

# ---------- styles ----------
B = ParagraphStyle('b', fontName='Helvetica', fontSize=10.8, leading=15, textColor=TEXT)
H = ParagraphStyle('h', fontName='Helvetica-Bold', fontSize=11.2, leading=13.6, textColor=GREEN, spaceBefore=10, spaceAfter=2.6)
SMALL = ParagraphStyle('s', parent=B, fontSize=8.3, leading=10.4)
CELL = ParagraphStyle('c', parent=B, fontSize=9.3, leading=11.8)
CELLH = ParagraphStyle('ch', parent=CELL, fontName='Helvetica-Bold', textColor=colors.white)
FOOT = ParagraphStyle('f', parent=B, fontSize=8.0, leading=10.1, textColor=colors.HexColor('#333333'))
TNUM = ParagraphStyle('tn', parent=B, fontName='Helvetica-Bold', fontSize=17, leading=19, textColor=GREEN, alignment=1)
TCAP = ParagraphStyle('tc', parent=B, fontSize=8.3, leading=10.2, alignment=1)
TLAB = ParagraphStyle('tl', parent=B, fontName='Helvetica-Bold', fontSize=7.6, leading=9, textColor=GREY, alignment=1)

PW, PH = PAGE; LM = RM = 16 * mm; TM = 12 * mm; BM = 12 * mm; CW = PW - LM - RM

class Band(Flowable):
    """Full-bleed header band: title, promise line, meta line."""
    def __init__(self, h=27 * mm): super().__init__(); self.h = h
    def wrap(self, aw, ah): return aw, self.h
    def draw(self):
        c = self.canv; c.saveState()
        c.setFillColor(GREEN); c.rect(-LM, 0, PW, self.h + TM, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont('Helvetica-Bold', 21); c.drawString(0, self.h - 10.5 * mm, TITLE)
        c.setFont('Helvetica-Bold', 12.2); c.drawString(0, self.h - 17.6 * mm, PROMISE)
        c.setFillColor(colors.HexColor('#CFE5D9')); c.setFont('Helvetica', 7.6)
        c.drawString(0, self.h - 23.2 * mm, META)
        c.restoreState()

def tiles():
    cells = [[Paragraph(mark(TILE_LABEL.upper()), TLAB)] + [
        [Paragraph(mark(n), TNUM), Paragraph(mark(t), TCAP)] for n, t in TILES]]
    w0 = 20 * mm; w = (CW - w0 - 3 * 2.5 * mm) / 4
    cols = [w0]
    data = [[cells[0][0]]]
    for i, cell in enumerate(cells[0][1:]):
        if i: data[0].append(''); cols.append(2.5 * mm)
        data[0].append(cell); cols.append(w)
    t = Table(data, colWidths=cols, rowHeights=[22 * mm])
    st = [('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('LEFTPADDING', (0, 0), (-1, -1), 4), ('RIGHTPADDING', (0, 0), (-1, -1), 4),
          ('TOPPADDING', (0, 0), (-1, -1), 1), ('BOTTOMPADDING', (0, 0), (-1, -1), 1)]
    for k in range(4):
        col = 1 + 2 * k
        st += [('BACKGROUND', (col, 0), (col, 0), PALE), ('BOX', (col, 0), (col, 0), 0.6, GREEN)]
    t.setStyle(TableStyle(st)); return t

def figure():
    W = CW; Hh = 68 * mm; d = Drawing(W, Hh)
    def box(x, y, w, h, title, lines, solid=False):
        d.add(Rect(x, y, w, h, rx=5, ry=5, fillColor=GREEN if solid else colors.white, strokeColor=GREEN, strokeWidth=1))
        col = colors.white if solid else GREEN
        n = len(lines); cy = y + h / 2 + (n * 9.2) / 2
        d.add(String(x + w / 2, cy - 2, title, fontName='Helvetica-Bold', fontSize=9.6, fillColor=col, textAnchor='middle'))
        for i, l in enumerate(lines):
            d.add(String(x + w / 2, cy - 12.5 - i * 9.2, l, fontName='Helvetica', fontSize=8.2,
                         fillColor=colors.white if solid else TEXT, textAnchor='middle'))
    def arrow(x1, y1, x2, y2, col=GREEN, dash=None):
        d.add(Line(x1, y1, x2 - 6, y2, strokeColor=col, strokeWidth=1.4, strokeDashArray=dash))
        d.add(Polygon([x2, y2, x2 - 7, y2 + 3.5, x2 - 7, y2 - 3.5], fillColor=col, strokeColor=col))
    def pill(cx, cy, text):
        w = 26 + pdfmetrics.stringWidth(text, 'Helvetica-Bold', 8.4); h = 15
        d.add(Rect(cx - w / 2, cy - h / 2, w, h, rx=7.5, ry=7.5, fillColor=AMBERBG, strokeColor=AMBER, strokeWidth=0.8))
        d.add(String(cx - w / 2 + 8, cy - 3.2, '\u2713', fontName='DVB', fontSize=8.6, fillColor=AMBER))
        d.add(String(cx - w / 2 + 19, cy - 3.2, text, fontName='Helvetica-Bold', fontSize=8.4, fillColor=AMBER))
    bh = 18 * mm; y1 = Hh - bh - 1; y2 = 1
    sx, sw = 0, 30 * mm
    d.add(Rect(sx, y2, sw, Hh - 2, rx=5, ry=5, fillColor=PALE, strokeColor=GREEN, strokeWidth=1))
    d.add(String(sx + sw / 2, Hh / 2 + 9, FIG['src_t'], fontName='Helvetica-Bold', fontSize=9.6, fillColor=GREEN, textAnchor='middle'))
    for i, l in enumerate(FIG['src_b']):
        d.add(String(sx + sw / 2, Hh / 2 - 3 - i * 9.6, l, fontName='Helvetica', fontSize=8.2, fillColor=TEXT, textAnchor='middle'))
    mx, mw = 41 * mm, 40 * mm; ox, ow = 124 * mm, W - 124 * mm
    box(mx, y1, mw, bh, FIG['inv_t'], [FIG['inv_b']])
    box(mx, y2, mw, bh, FIG['inc_t'], [FIG['inc_b']])
    box(ox, y1, ow, bh, FIG['out1_t'], [FIG['out1_b']], solid=True)
    box(ox, y2, ow, bh, FIG['out2_t'], [FIG['out2_b']], solid=True)
    arrow(sw + 1, y1 + bh / 2, mx, y1 + bh / 2)
    arrow(sw + 1, y2 + bh / 2, mx, y2 + bh / 2)
    arrow(mx + mw + 1, y1 + bh / 2, ox, y1 + bh / 2)
    arrow(mx + mw + 1, y2 + bh / 2, ox, y2 + bh / 2)
    pill((mx + mw + ox) / 2, y1 + bh / 2, FIG['chk1'])
    pill((mx + mw + ox) / 2, y2 + bh / 2, FIG['chk2'])
    # dashed link: Home Inventory -> Incident mode, "after a loss"
    ymid = (y1 + y2 + bh) / 2
    px = ox + ow / 2
    d.add(PolyLine([px, y1, px, ymid, mx + mw / 2, ymid, mx + mw / 2, y2 + bh + 6], strokeColor=GREY, strokeWidth=1, strokeDashArray=[3, 2]))
    d.add(Polygon([mx + mw / 2, y2 + bh + 1, mx + mw / 2 - 3.5, y2 + bh + 7.5, mx + mw / 2 + 3.5, y2 + bh + 7.5], fillColor=GREY, strokeColor=GREY))
    lx = (mx + mw / 2 + px) / 2
    d.add(Rect(lx - 30, ymid - 5.5, 60, 11, fillColor=colors.white, strokeColor=None))
    d.add(String(lx, ymid - 3, FIG['down'], fontName='Helvetica-Oblique', fontSize=8.2, fillColor=GREY, textAnchor='middle'))
    return d

def bubbles():
    out = []
    for sp, t in A4:
        txt = '<b>%s</b> \u00a0%s' % (mark(sp), mark('\u201c' + t + '\u201d'))
        p = Paragraph(txt, CELL)
        plain = sp + '  \u201c' + t + '\u201d'
        w = min(pdfmetrics.stringWidth(plain, 'Helvetica', CELL.fontSize) + 16, CW * 0.66)
        b = Table([[p]], colWidths=[w], hAlign='RIGHT' if sp == 'You' else 'LEFT')
        b.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), USERBG if sp == 'You' else PALE),
                               ('TOPPADDING', (0, 0), (-1, -1), 3.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 4.2),
                               ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                               ('LINEBEFORE' if sp != 'You' else 'LINEAFTER', (0, 0), (0, 0), 2.2, GREEN if sp != 'You' else colors.HexColor('#9A9A9A'))]))
        out += [b, Spacer(1, 4.5)]
    return out

def captable():
    data = [[Paragraph(mark(h), CELLH) for h in A6_HEAD]]
    for r in A6:
        data.append([Paragraph('<b>%s</b>' % mark(r[0], True), CELL), Paragraph(mark(r[1]), CELL), Paragraph(mark(r[2]), CELL)])
    t = Table(data, colWidths=[47 * mm, 52 * mm, CW - 99 * mm])
    st = [('BACKGROUND', (0, 0), (-1, 0), GREEN), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
          ('TOPPADDING', (0, 0), (-1, -1), 2.6), ('BOTTOMPADDING', (0, 0), (-1, -1), 3.4),
          ('LINEBELOW', (0, 1), (-1, -1), 0.4, RULE)]
    for i in range(1, len(data)):
        if i % 2 == 0: st.append(('BACKGROUND', (0, i), (-1, i), colors.HexColor('#F5FAF7')))
    t.setStyle(TableStyle(st)); return t

def status():
    rows = []
    for kind, label, text in A8:
        if kind == 'done':
            lab = '<font name="DVB" color="#0B5D3B">\u2713</font> <font color="#0B5D3B"><b>%s</b></font>' % escape(label)
        elif kind == 'not':
            lab = '<font name="DVB" color="#B42318">\u2715</font> <font color="#B42318"><b>%s</b></font>' % escape(label)
        else:
            lab = '<font name="DVB" color="#8A5A00">\u25cb</font> <font color="#8A5A00"><b>%s</b></font>' % escape(label)
        rows.append([Paragraph(lab + ' ' + mark(text), B)])
    t = Table(rows, colWidths=[CW])
    t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('TOPPADDING', (0, 0), (-1, -1), 0.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 1)]))
    return t

def tests():
    rows = [[Paragraph('<font name="DV">\u2022</font>', B), Paragraph('<b>%s</b> %s' % (mark(n), mark(t)), B)] for n, t in A9]
    t = Table(rows, colWidths=[4 * mm, CW - 4 * mm])
    t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('TOPPADDING', (0, 0), (-1, -1), 1), ('BOTTOMPADDING', (0, 0), (-1, -1), 1.6), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
    return t

def qh(i): return Paragraph(mark(Q[i]), H)

story = [Band(), Spacer(1, 3.2 * mm), tiles(), Spacer(1, 3 * mm), figure(),
         Paragraph('<i>Figure 1. How it works. Illustrative.</i>' if False else '', SMALL)]
story = [Band(), Spacer(1, 5.5 * mm), tiles(), Spacer(1, 6 * mm), figure(), Spacer(1, 2.5 * mm)]
story += [qh(0), Paragraph(mark(A1), B), qh(1), Paragraph(mark(A2), B), qh(2), Paragraph(mark(A3), B),
          KeepTogether([qh(3)] + bubbles()), qh(4), Paragraph(mark(A5), B),
          KeepTogether([qh(5), captable()]), qh(6), Paragraph(mark(A7), B),
          KeepTogether([qh(7), status()]), KeepTogether([qh(8), tests()]), qh(9), Paragraph(mark(A10), B)]

foot = [
 Paragraph('<b>Excluded from the word limit.</b> Word count of the ten substantive responses: <b>%d</b> whitespace-separated words; <b>%d</b> if hyphenated and slashed names are split (limit 500); status symbols and bullets are not counted. Question headings follow the rules\u2019 ten questions.' % (WC_ANS, WC_STRICT), FOOT),
 Paragraph('<b>Entrant:</b> ' + escape(ENTRANT), FOOT),
 Paragraph('<b>Third-party components and licences:</b> ' + escape(LICENCES), FOOT),
 Paragraph('<b>External services and data flows:</b> ' + escape(DATAFLOWS), FOOT),
 Paragraph('<b>AI tools disclosure:</b> ' + escape(AI_DISCLOSURE), FOOT),
 Paragraph('<b>Declaration:</b> ' + escape(DECLARATION) + ' \u00a0 ' + escape(SIGNED), FOOT),
]
ft = Table([[f] for f in foot], colWidths=[CW])
ft.setStyle(TableStyle([('BOX', (0, 0), (-1, -1), 0.5, RULE), ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#FAFAFA')),
                        ('TOPPADDING', (0, 0), (-1, -1), 1.6), ('BOTTOMPADDING', (0, 0), (-1, -1), 1.6), ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 5)]))
story += [Spacer(1, 4 * mm), KeepTogether([ft])]

def later(c, doc):
    c.saveState(); c.setFont('Helvetica', 7); c.setFillColor(GREY)
    c.drawRightString(PW - RM, 7 * mm, 'Home Inventory Claim Pack \u00b7 Round 1 proposal \u00b7 page %d of 2' % doc.page)
    c.restoreState()

OUT = 'home-inventory-claim-pack-proposal.pdf'
doc = BaseDocTemplate(OUT, pagesize=PAGE, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                      title='Home Inventory Claim Pack: Round 1 Proposal', author='Olly McBride', subject='UGREEN Hackathon 2026 on AI NAS')
f1 = Frame(LM, BM, CW, PH - BM, id='f1', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
f2 = Frame(LM, BM, CW, PH - TM - BM, id='f2', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id='first', frames=[f1], onPage=later, autoNextPageTemplate='rest'),
                      PageTemplate(id='rest', frames=[f2], onPage=later)])
doc.build(story)
shutil.copy(OUT, '/workspace/work/ugreen/home-inventory-claim-pack-proposal.pdf')

# plain-text answers
with open('answers-v2.txt', 'w') as fh:
    fh.write('Home Inventory Claim Pack: Round 1 proposal answers (Skill v2.1.0, 3 November 2026)\n\n')
    fh.write('Header line: ' + PROMISE + '\n')
    fh.write('Tiles (' + TILE_LABEL + '): ' + '; '.join(a + ' ' + b for a, b in TILES) + '\n\n')
    plain = {3: '\n'.join(f'{s}: "{t}"' for s, t in A4),
             5: '\n'.join(' | '.join(r) for r in [A6_HEAD] + A6),
             7: '\n'.join(f'{l} {t}' for _, l, t in A8),
             8: '\n'.join(f'- {n} {t}' for n, t in A9)}
    for i, q in enumerate(Q):
        fh.write(q + '\n' + plain.get(i, ANS[i]) + '\n\n')
    fh.write('Figure 1 text: ' + FIGT['Figure 1 (flow diagram)'] + '\n\n')
    fh.write(f'Word count of the ten substantive responses: {WC_ANS} whitespace-separated; {WC_STRICT} strict (limit 500).\n')
print('answers', WC_ANS, 'total', WC_TOTAL, 'strict', sum(wc_strict(a) for a in ANS) + sum(wc_strict(v) for v in FIGT.values()))
