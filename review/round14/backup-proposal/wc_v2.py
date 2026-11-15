# Word counter for the v3.0.0 proposal. Run from repo/proposal:  python3 wc_v2.py
# Same rules mkpdf_v2.py enforces: strict count splits hyphens, slashes and dashes; a token counts if it holds a letter or digit.
# Counted: the ten answers (incl. You/Skill labels, Q4 note, Q6 caption and table headers, Q8 labels, Q9 intro and test names)
# plus page-1 subtitle, story label, story cards and ribbon. Not counted: question headings, title, meta line, footer box.
import re, sys

def wc(s): return len([t for t in s.split() if re.search(r'[A-Za-z0-9]', t)])
def wc_strict(s): return len([t for t in re.split(r'[\s/\u2013\u2014-]+', s) if re.search(r'[A-Za-z0-9]', t)])

def counts(ns):
    ans = ns['answer_texts'](); fig = ns['figure_texts']()
    per = [(f"Q{i + 1}", wc_strict(a), wc(a)) for i, a in enumerate(ans)]
    per += [(k, wc_strict(v), wc(v)) for k, v in fig.items()]
    a_s = sum(wc_strict(a) for a in ans); f_s = sum(wc_strict(v) for v in fig.values())
    a_w = sum(wc(a) for a in ans); f_w = sum(wc(v) for v in fig.values())
    return per, a_s, f_s, a_w + f_w

if __name__ == '__main__':
    ns = {}; exec(open('answers_v2.py').read(), ns)
    per, a_s, f_s, ws = counts(ns)
    for name, s, w in per: print(f"{name:16s} strict {s:4d}  whitespace {w:4d}")
    print(f"answers {a_s} + page-1 {f_s} = combined strict {a_s + f_s} (cap 490); whitespace {ws}")
    sys.exit(0 if a_s + f_s <= 490 else 1)
