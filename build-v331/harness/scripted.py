"""Scripted fake model (offline): replays the model side of a scorer fixture transcript (the [Still Home] messages,
[delegate] lines and [call]s), while the mock NAS produces every [result], save prompt and fingerprint itself.
Fixture user lines ([Sam]) are NOT replayed: the scenario's scripted user replies drive the run."""
import json, shlex, sys
from pathlib import Path
from catalog import Catalog

SYN = Path(__file__).resolve().parent.parent.parent / "build-v321" / "synthetic-library"
sys.path.insert(0, str(SYN))
import score as S          # the project scorer: transcript parser reused, never modified

CAT = Catalog()


def fixture_events(name):
    p = Path(name)
    if not p.is_absolute() and (Path(__file__).resolve().parent / p).exists():
        p = Path(__file__).resolve().parent / p
    if not p.exists():
        p = SYN / "tests" / "transcripts" / (name if name.endswith(".md") else name + ".md")
    return S.parse_transcript(p.read_text())


def args_of(e):
    """dict of a fixture [call]'s arguments; repeatable catalog parameters become lists; None if unparsable."""
    pairs = S.call_args(e)
    if pairs is None:
        return None
    spec = CAT.actions.get((e["agent"], e["action"]), {"params": {}})["params"]
    out = {}
    for k, v in pairs:
        if spec.get(k, {}).get("repeatable"):
            out.setdefault(k, []).append(v)
        else:
            out[k] = v
    return out


class ScriptedModel:
    name = "scripted"

    def __init__(self, fixture, contents=None):
        """contents: {filename-hint: text} used for save-text content=<elided> in the fixture."""
        self.contents = contents or {}
        self.plan, self.i, self.sub_calls, self.n = [], 0, [], 0
        cur = None
        for e in fixture_events(fixture):
            k = e["kind"]
            if k == "skill":
                self.plan.append(("say", e["text"])); cur = None
            elif k == "sam":
                self.plan.append(("user", e["text"])); cur = None
            elif k == "delegate":
                cur = ["delegate", "--target " + e["text"].split("--target ", 1)[1], []]; self.plan.append(cur)
            elif k == "call":
                if cur is None or (cur[1].startswith("--target ") and cur[1].split()[1] != e["agent"]):
                    cur = ["delegate", f"--target {e['agent']} --instruction 'Scripted replay: calls the fixture shows without a delegation line. Change nothing unless the user agreed.'", []]
                    self.plan.append(cur)
                cur[2].append(e)
            # save prompts and taps are produced by the harness, results by the mock NAS

    def _id(self):
        self.n += 1
        return f"call_{self.n}"

    def chat(self, role, messages, tools, **kw):
        if role == "sub":
            if self.sub_calls:
                e = self.sub_calls.pop(0)
                a = args_of(e) or {}
                for key in ("content",):
                    if a.get(key) == "<elided>":
                        a[key] = self.contents.get(str(a.get("filename-hint")), "Confirmed facts from this conversation only.")
                return {"content": None, "tool_calls": [{"id": self._id(), "name": e["action"], "arguments": json.dumps(a, ensure_ascii=False)}]}
            return {"content": "Done. Results are in the tool outputs above.", "tool_calls": []}
        while self.i < len(self.plan) and self.plan[self.i][0] == "user":
            self.i += 1            # the harness has already given the scenario's reply
        if self.i >= len(self.plan):
            return {"content": None, "tool_calls": [], "done": True}
        step = self.plan[self.i]
        self.i += 1
        if step[0] == "say":
            nxt = self.plan[self.i][0] if self.i < len(self.plan) else "end"
            return {"content": step[1], "tool_calls": [], "continue": nxt in ("delegate", "say")}
        self.sub_calls = list(step[2])
        return {"content": None, "tool_calls": [{"id": self._id(), "name": "delegate", "arguments": json.dumps({"command": step[1]})}]}
