#!/usr/bin/env python3
"""Backend fidelity: replay every [call] of a scorer fixture against the mock NAS and diff our result with the fixture's.
Usage: python3 fidelity.py tonight-check-perfect [--layers nas] [--preload burglary]"""
import argparse, json, sys, tempfile
from pathlib import Path
import nas as N
from scripted import fixture_events, args_of

ap = argparse.ArgumentParser()
ap.add_argument("fixture"); ap.add_argument("--layers", default="nas"); ap.add_argument("--preload", default=None)
ap.add_argument("-v", action="store_true")
o = ap.parse_args()
from scenarios import preload_files
m = N.MockNAS(o.layers.split(","), tempfile.mkdtemp(), approval=lambda *x: True, preload=preload_files(o.preload))
ev = fixture_events(o.fixture)
same = diff = 0
for e in ev:
    if e["kind"] != "call" or "result" not in e:
        continue
    args = args_of(e)
    if args is None:
        continue
    for k in ("content",):
        if args.get(k) == "<elided>":
            args[k] = "x" * 10
    got = m.call(e["agent"], e["action"], args)
    if got == e["result"]:
        same += 1
    else:
        diff += 1
        print("DIFF", e["text"][:110]); print("   fixture:", json.dumps(e["result"])[:300]); print("   mock:   ", json.dumps(got)[:300])
print(f"{same} identical, {diff} different")
