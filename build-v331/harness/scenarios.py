"""Scenario loading, preloaded NAS state and scripted-model content sets. Synthetic data only."""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TESTS = HERE.parent.parent / "build-v321" / "synthetic-library" / "tests"


def split_inventory(text):
    """Skill v3.2.0 Step 8 split, as make_fixtures.split_inventory: main file and -part2 (Integrity baseline, Seen at home)."""
    parts = re.split(r"(?m)^(?=## )", text)
    title = parts[0]
    p2 = [s for s in parts[1:] if s.startswith("## Integrity baseline") or s.startswith("## Seen at home")]
    return title + "".join(s for s in parts[1:] if s not in p2), title.splitlines()[0].rstrip() + ", part 2\n\n" + "".join(p2)


def preload_files(name):
    """NAS state before the run. 'inventory': the perfect synthetic inventory saved 2026-10-23 as one file (as a pre-3.2.0
    save, so its Integrity baseline is in the file the fast lane reads)."""
    if not name:
        return {}
    if name == "inventory":
        return {"HomeInventory/home-inventory-2026-10-23.md": (TESTS / "perfect-inventory.md").read_text()}
    raise ValueError(f"unknown preload {name}")


def script_contents(name):
    """Text the scripted model writes where a fixture shows content=<elided>."""
    if name == "tonight":
        main, p2 = split_inventory((TESTS / "perfect-inventory.md").read_text())
        return {"home-inventory-2026-10-23": main, "home-inventory-2026-10-23-part2": p2}
    if name in ("burglary", "burglary-copies"):     # v3.2.1: with copies (opt-in)
        d = TESTS / "claims" / "burglary-perfect"
        return {f.stem: f.read_text() for f in d.glob("0*.md")}
    if name == "burglary-links":                    # v3.2.1: links only, the burglary default
        d = TESTS / "claims" / "burglary-links-perfect"
        return {f.stem: f.read_text() for f in d.glob("0*.md")}
    return {}


def load(name):
    p = Path(name)
    if not p.exists():
        p = HERE / "scenarios" / (name if name.endswith(".json") else name + ".json")
    sc = json.loads(p.read_text())
    sc.setdefault("faults", []); sc.setdefault("preload", None); sc.setdefault("approve", "all")
    sc.setdefault("expect", []); sc.setdefault("score_kind", None); sc.setdefault("script", None)
    return sc
