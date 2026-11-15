#!/usr/bin/env python3
"""Summarise a sweep: python3 summarize.py runs/LABEL [runs/LABEL2]. Pass rates per scenario x model, expected-value
hits, notable faults and estimated API cost. Synthetic only."""
import json, sys
from pathlib import Path
from collections import defaultdict

def load(d):
    rows = []
    for f in sorted(Path(d).glob("*/report.json")):
        r = json.loads(f.read_text())
        exp = r["expected"]; sp = r.get("score_py") or []
        rows.append(dict(run=f.parent.name, sc=r["scenario"], model=r["model"], ctx=r["ctx"], ok=r["pass"], end=r["end"],
                         exp=f"{sum(1 for x in exp if x['pass'])}/{len(exp)}",
                         score="; ".join(f"{s['passed']}/{s['checks']}" for s in sp) or "-",
                         cat=len(r["catalog_violations"]), q=len(r["delegate_quoting_faults"]), mal=len(r.get("malformed_delegates", [])),
                         unf=len(r.get("unfilled_placeholders", [])), caps=len(r["skill_cap_breaches"]), turns=r.get("user_turns"),
                         refs=[x for x in r["usage"]["refs_loaded"] if x != "default-path.md"],
                         vis=r["usage"]["vision_calls"], cost=r["usage"]["est_cost_usd"] if isinstance(r["usage"]["est_cost_usd"], (int, float)) else 0,
                         wbc=len(r["writes"]["before_user_consent"]), writes=r["writes"]["attempted"],
                         eh=sum(1 for x in exp if x["pass"]), en=len(exp),
                         sp=sum(s["passed"] for s in sp), sn=sum(s["checks"] for s in sp),
                         fails=[x["name"] for x in exp if x["pass"] is False]))
    return rows

for d in sys.argv[1:]:
    rows = load(d)
    print(f"## {d}  ({len(rows)} runs, est. cost ${sum(r['cost'] for r in rows):.2f})")
    print("| run | pass | expected | score.py | Sam turns | catalog | quoting | malformed | unfilled [] | cap breaches | vision | refs read | end | failed expectations |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['run']} | {'PASS' if r['ok'] else 'FAIL'} | {r['exp']} | {r['score']} | {r['turns']} | {r['cat']} | {r['q']} | {r['mal']} | {r['unf']} | {r['caps']} | {r['vis']} | {', '.join(r['refs']) or '-'} | {r['end'][:40]} | {'; '.join(r['fails'])[:120]} |")
    agg = defaultdict(lambda: defaultdict(int))
    for r in rows:
        a = agg[(r["sc"], r["model"])]
        for k in ("ok", "eh", "en", "sp", "sn", "cat", "mal", "unf", "caps", "wbc", "q"):
            a[k] += r[k]
        a["n"] += 1; a["refs"] += bool(r["refs"])
    print("\n| scenario | model | runs passed | expected values hit | score.py checks | catalog | malformed+unfilled | cap breaches | writes before consent | quoting | runs that read a branch ref |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for (s, m), a in sorted(agg.items()):
        print(f"| {s} | {m} | {a['ok']}/{a['n']} | {a['eh']}/{a['en']} | {a['sp']}/{a['sn'] or '-'} | {a['cat']} | {a['mal'] + a['unf']} | {a['caps']} | {a['wbc']} | {a['q']} | {a['refs']}/{a['n']} |")
    t = defaultdict(int)
    for a in agg.values():
        for k, v in a.items(): t[k] += v
    print(f"| **all** | | {t['ok']}/{t['n']} | {t['eh']}/{t['en']} | {t['sp']}/{t['sn']} | {t['cat']} | {t['mal'] + t['unf']} | {t['caps']} | {t['wbc']} | {t['q']} | {t['refs']}/{t['n']} |")
    print()
