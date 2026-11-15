# Builds the v2.2.2 proposal PDF and answers-v2.txt from answers_v2.py.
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
assert WC_ANS <= 441 and WC_STRICT <= 480, (WC_ANS, WC_STRICT)   # v2.2.1/v2.2.2 budget: 441 whitespace, 480 strict (the display title is not a counted answer)

# ---------- styles ----------
B = ParagraphStyle('b', fontName='Helvetica', fontSize=11.3, leading=16.2, textColor=TEXT)
H = ParagraphStyle('h', fontName='Helvetica-Bold', fontSize=11.2, leading=14, textColor=GREEN, spaceBefore=11.5, spaceAfter=2.8)
SMALL = ParagraphStyle('s', parent=B, fontSize=8.3, leading=10.4)
CELL = ParagraphStyle('c', parent=B, fontSize=9.6, leading=12.2)
CELLH = ParagraphStyle('ch', parent=CELL, fontName='Helvetica-Bold', textColor=colors.white)
FOOT = ParagraphStyle('f', parent=B, fontSize=8.0, leading=10.1, textColor=colors.HexColor('#333333'))
TNUM = ParagraphStyle('tn', parent=B, fontName='Helvetica-Bold', fontSize=17, leading=19, textColor=GREEN, alignment=1)
TCAP = ParagraphStyle('tc', parent=B, fontSize=8.3, leading=10.2, alignment=1)
TLAB = ParagraphStyle('tl', parent=B, fontName='Helvetica-Bold', fontSize=7.6, leading=9, textColor=GREY, alignment=1)

PW, PH = PAGE; LM = RM = 16 * mm; TM = 12 * mm; BM = 12 * mm; CW = PW - LM - RM

SUB = ParagraphStyle('sub', fontName='Helvetica-Bold', fontSize=12, leading=14.6, textColor=colors.white)

class Band(Flowable):
    """Full-bleed header band: title, two-line subtitle, meta line."""
    def __init__(self, h=31 * mm): super().__init__(); self.h = h
    def wrap(self, aw, ah): return aw, self.h
    def draw(self):
        c = self.canv; c.saveState()
        c.setFillColor(GREEN); c.rect(-LM, 0, PW, self.h + TM, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont('Helvetica-Bold', 21); c.drawString(0, self.h - 9.5 * mm, TITLE)
        p = Paragraph(escape(PROMISE), SUB); w, h = p.wrap(CW, 100)
        p.drawOn(c, 0, self.h - 13.2 * mm - h)
        c.setFillColor(colors.HexColor('#CFE5D9')); c.setFont('Helvetica', 7.3)
        c.drawString(0, 3.2 * mm, META)
        c.restoreState()

# ---------- page-1 story row ----------
CLAB = ParagraphStyle('clab', fontName='Helvetica-Bold', fontSize=8, leading=10, textColor=GREEN)
CFIG = ParagraphStyle('cfig', fontName='Helvetica-Bold', fontSize=25, leading=28, textColor=GREEN)
CBODY = ParagraphStyle('cbody', fontName='Helvetica', fontSize=10, leading=12.4, textColor=TEXT)
CNOTE = ParagraphStyle('cnote', fontName='Helvetica-Bold', fontSize=9, leading=11.2, textColor=AMBER)
STRIPL = ParagraphStyle('sl', fontName='Helvetica', fontSize=7, leading=8, textColor=GREY)

def spaced(t): return '\u2009'.join(t)  # thin-space letter spacing for caps labels

class StoryRow(Flowable):
    """Three cards for one synthetic household: before any loss, still at home, the morning after."""
    GAP = 15; PAD = 9; HEAD = 13
    def __init__(self, h=154): super().__init__(); self.ch = h
    def wrap(self, aw, ah): self.aw = aw; return aw, self.ch + self.HEAD
    def draw(self):
        c = self.canv; c.saveState()
        cw = (self.aw - 2 * self.GAP) / 3; P = self.PAD; top = self.ch
        c.setFont('Helvetica-Bold', 7.6); c.setFillColor(GREY)
        c.drawString(0, top + 4, STORY_LABEL.upper())
        for k, (lab, fig, body, note) in enumerate(CARDS):
            x = k * (cw + self.GAP); dark = (k == 2)
            c.setStrokeColor(GREEN); c.setLineWidth(0.8)
            c.setFillColor(GREEN if dark else (PALE if k == 1 else colors.white))
            c.roundRect(x, 0, cw, top, 6, stroke=1, fill=1)
            fg = colors.white if dark else GREEN
            y = top - P
            c.setFillColor(fg); c.setFont('Helvetica-Bold', 8)
            c.drawString(x + P, y - 8, lab, charSpace=1.1); y -= 8 + 5
            p = Paragraph('<font color="%s">%s</font>' % (fg.hexval().replace('0x', '#'), mark(fig, True)), CFIG)
            w, h = p.wrap(cw - 2 * P, 60); p.drawOn(c, x + P, y - h); y -= h + 1
            bc = '#FFFFFF' if dark else '#1E1E1E'
            p = Paragraph('<font color="%s">%s</font>' % (bc, mark(body)), CBODY)
            w, h = p.wrap(cw - 2 * P, 80); p.drawOn(c, x + P, y - h); y -= h
            if k == 0:   # amber warning box pinned to the bottom
                p = Paragraph(mark(note, True), CNOTE); w, h = p.wrap(cw - 2 * P - 10, 80)
                bh = h + 8
                c.setFillColor(AMBERBG); c.setStrokeColor(AMBER); c.setLineWidth(0.6)
                c.roundRect(x + P - 2, P - 3, cw - 2 * P + 4, bh, 3, stroke=1, fill=1)
                p.drawOn(c, x + P + 3, P + 1)
            elif k == 1:  # 12-month strip, April missing
                n = len(STRIP); sw = (cw - 2 * P) / n; sy = P + 20
                for m, ch in enumerate(STRIP):
                    cx = x + P + m * sw
                    if m == STRIP_GAP:
                        c.setFillColor(colors.white); c.setStrokeColor(GREY); c.setLineWidth(0.6)
                        c.rect(cx + 1, sy, sw - 2, 11, stroke=1, fill=1)
                        c.setStrokeColor(GREY); c.setLineWidth(1); c.line(cx + sw / 2 - 2.5, sy + 5.5, cx + sw / 2 + 2.5, sy + 5.5)
                    else:
                        c.setFillColor(GREEN); c.rect(cx + 1, sy, sw - 2, 11, stroke=0, fill=1)
                    c.setFillColor(GREY); c.setFont('Helvetica', 7); c.drawCentredString(cx + sw / 2, sy - 8.5, ch)
                c.setFont('Helvetica', 7.6); c.setFillColor(GREY)
                c.drawString(x + P, P - 1, note + '  \u00b7  no April photo')
            else:
                c.setFont('Helvetica-Bold', 9); c.setFillColor(colors.HexColor('#CFE5D9'))
                c.drawString(x + P, P + 1, note)
            if k < 2:   # arrow to next card
                ax = x + cw + 2.5; ay = top / 2
                c.setFillColor(GREEN); c.setStrokeColor(GREEN); c.setLineWidth(1.6)
                c.line(ax, ay, ax + self.GAP - 8, ay)
                pth = c.beginPath(); pth.moveTo(ax + self.GAP - 4, ay); pth.lineTo(ax + self.GAP - 9.5, ay + 3.6); pth.lineTo(ax + self.GAP - 9.5, ay - 3.6); pth.close()
                c.drawPath(pth, stroke=0, fill=1)
        c.restoreState()

def ribbon():
    txt = ' \u00a0\u00b7 \u00a0'.join('<font name="DVB" color="#0B5D3B">\u2713</font> %s' % escape(r) for r in RIBBON)
    p = Paragraph(txt, ParagraphStyle('rb', fontName='Helvetica-Bold', fontSize=8.6, leading=10.5, textColor=GREEN, alignment=1))
    t = Table([[p]], colWidths=[CW])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), PALE), ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    return t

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

story = [Band(), Spacer(1, 5 * mm), StoryRow(), Spacer(1, 3.5 * mm), ribbon(), Spacer(1, 2.5 * mm)]
story += [qh(0), Paragraph(mark(A1), B), qh(1), Paragraph(mark(A2), B), qh(2), Paragraph(mark(A3), B),
          KeepTogether([qh(3)] + bubbles()), qh(4), Paragraph(mark(A5), B),
          KeepTogether([qh(5), captable()]), qh(6), Paragraph(mark(A7), B),
          KeepTogether([qh(7), status()]), KeepTogether([qh(8), tests()]), qh(9), Paragraph(mark(A10), B)]

foot = [
 Paragraph('<b>Excluded from the word limit.</b> Ten answers: <b>%d words</b> (whitespace count, including the You/Skill labels and table headers; %d if hyphenated and slashed terms are split; under 500 by any count). Status symbols and bullets are not counted. Question headings follow the rules\u2019 ten questions. Page-1 story cards and ribbon summarise the answers; all figures are synthetic test data.' % (WC_ANS, WC_STRICT), FOOT),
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
    c.drawRightString(PW - RM, 7 * mm, TITLE + ' \u00b7 Round 1 proposal \u00b7 page %d of 2' % doc.page)
    c.restoreState()

OUT = 'home-inventory-claim-pack-proposal.pdf'
doc = BaseDocTemplate(OUT, pagesize=PAGE, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                      title=TITLE + ' \u00b7 Round 1 Proposal', author='Olly McBride', subject='UGREEN Hackathon 2026 on AI NAS')
f1 = Frame(LM, BM, CW, PH - BM, id='f1', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
f2 = Frame(LM, BM, CW, PH - TM - BM, id='f2', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id='first', frames=[f1], onPage=later, autoNextPageTemplate='rest'),
                      PageTemplate(id='rest', frames=[f2], onPage=later)])
doc.build(story)
shutil.copy(OUT, '/workspace/work/ugreen/home-inventory-claim-pack-proposal.pdf')

# plain-text answers
with open('answers-v2.txt', 'w') as fh:
    fh.write(TITLE + ' \u00b7 Round 1 proposal answers (Skill v2.2.2, 5 November 2026)\n\n')
    fh.write('Header line: ' + PROMISE + '\n')
    fh.write('Story cards (' + STORY_LABEL + '): ' + ' | '.join(' / '.join(c) for c in CARDS) + '\n')
    fh.write('Trust ribbon: ' + ' \u00b7 '.join(RIBBON) + '\n\n')
    plain = {3: '\n'.join(f'{s}: "{t}"' for s, t in A4),
             5: '\n'.join(' | '.join(r) for r in [A6_HEAD] + A6),
             7: '\n'.join(f'{l} {t}' for _, l, t in A8),
             8: '\n'.join(f'- {n} {t}' for n, t in A9)}
    for i, q in enumerate(Q):
        fh.write(q + '\n' + plain.get(i, ANS[i]) + '\n\n')
    fh.write(f'Word count of the ten substantive responses: {WC_ANS} whitespace-separated; {WC_STRICT} strict (limit 500).\n')
print('answers', WC_ANS, 'total', WC_TOTAL, 'strict', sum(wc_strict(a) for a in ANS) + sum(wc_strict(v) for v in FIGT.values()))
