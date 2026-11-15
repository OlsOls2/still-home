import re
exec(open('answers_v2.py').read())
def wc(s): return len([t for t in s.split() if re.search(r'[A-Za-z0-9]',t)])
def wc_strict(s): return len([t for t in re.split(r'[\s/\u2013\u2014-]+',s) if re.search(r'[A-Za-z0-9]',t)])
tot=0;tots=0
for q,a in zip(Q,answer_texts()):
    print(f"{wc(a):4d} {wc_strict(a):4d}  {q}"); tot+=wc(a); tots+=wc_strict(a)
print("answers",tot,tots)
ft=0;fts=0
for k,v in figure_texts().items(): print(f"{wc(v):4d} {wc_strict(v):4d}  {k}"); ft+=wc(v); fts+=wc_strict(v)
print("TOTAL counted",tot+ft,"strict",tots+fts, "with headings", tot+ft+sum(wc(q) for q in Q))
