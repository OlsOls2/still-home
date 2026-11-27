"""Tool layer generated from the official UGREEN capability catalog (uliya-skill-kit/data/capability-catalog.json).
Each expert agent gets its catalog actions as chat-completions tools; arguments are validated with the same rules as
synthetic-library/score.py catalog_faults (unknown action or parameter, enum, integer, boolean, required, repeatable)."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT.parent / "uliya-skill-kit" / "data" / "capability-catalog.json"
AGENTS = ["photo-agent", "document-agent", "file-agent", "knowledge-agent", "security-monitor-agent"]
WRITE_ACTIONS = {"mkdir", "cpmv", "tag-add", "tag-add-file", "create-album", "create-album-condition", "save-text",   # score.py set
                 "echo", "touch", "del", "rename", "restore", "chtimes", "tag-delete", "tag-delete-file", "tag-set",
                 "batch-del", "batch-move", "share-mkdir", "create-album-anniversary", "create-album-baby", "create-album-custom"}
DESTRUCTIVE = {"del", "batch-del", "rename", "restore", "chtimes", "batch-move", "tag-delete", "tag-delete-file"}


class Catalog:
    def __init__(self, path=CATALOG_PATH):
        data = json.loads(Path(path).read_text())
        self.actions = {}          # (agent, action) -> {"cli", "description", "params": {name: spec}}
        for cli in data["clis"]:
            if cli["agent"] not in AGENTS:
                continue
            for a in cli["actions"]:
                key = (cli["agent"], a["name"])
                if key in self.actions:
                    raise ValueError(f"duplicate action {key}")
                self.actions[key] = {"cli": cli["name"], "description": a.get("description", ""),
                                     "params": {p["name"]: p for p in a["parameters"]}}

    def tools(self, agent):
        out = []
        for (ag, name), a in sorted(self.actions.items()):
            if ag != agent:
                continue
            props, req = {}, []
            for pn, p in a["params"].items():
                base = {"string": {"type": "string"}, "integer": {"type": "integer"}, "boolean": {"type": "boolean"}}.get(p["type"], {})
                if p.get("enum"):
                    base = dict(base, enum=p["enum"]) if base else {"enum": p["enum"]}
                sch = {"type": "array", "items": base} if p["repeatable"] else dict(base)
                sch["description"] = p.get("description", "")[:200]
                props[pn] = sch
                if p["required"]:
                    req.append(pn)
            desc = f"{a['cli']} {name}. {a['description']}".strip()[:300]
            if name in WRITE_ACTIONS:
                desc += " WRITE: the NAS shows the user a save prompt first."
            out.append({"type": "function", "function": {"name": name, "description": desc,
                                                         "parameters": {"type": "object", "properties": props, "required": req}}})
        return out

    def validate(self, agent, action, args):
        """Faults for one call, as score.py would report them. args: dict name -> value or list of values."""
        a = self.actions.get((agent, action))
        if a is None:
            return [f"{agent} {action}: not in the catalog for this agent"]
        f = []
        if not isinstance(args, dict):
            return [f"{agent} {action}: arguments are not an object"]
        for k, v in args.items():
            p = a["params"].get(k)
            if p is None:
                f.append(f"{agent} {action}: unknown parameter {k}")
                continue
            vals = v if isinstance(v, list) else [v]
            if len(vals) > 1 and not p["repeatable"]:
                f.append(f"{agent} {action}: {k} is not repeatable but given {len(vals)} times")
            for x in vals:
                s = fmt_value(x)
                if s == "<elided>":
                    continue
                if p.get("enum") and s not in [str(e) for e in p["enum"]]:
                    f.append(f"{agent} {action}: {k}={s} not in enum")
                if p["type"] == "integer" and (not re.fullmatch(r"-?\d+", s) or ("minimum" in p and int(s) < p["minimum"])):
                    f.append(f"{agent} {action}: {k}={s} is not a valid integer")
                if p["type"] == "boolean" and s not in ("true", "false"):
                    f.append(f"{agent} {action}: {k}={s} is not a boolean")
        f += [f"{agent} {action}: required {k} missing" for k, p in a["params"].items() if p["required"] and k not in args]
        return f


def fmt_value(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    return str(v)


def qv(v):
    """Quote a value for a transcript [call] line exactly as make_fixtures.qv does."""
    return '"' + v.replace('"', "'") + '"' if (" " in v or not v) else v


ELIDE = {("save-text", "content"), ("writing", "content"), ("translate", "content"), ("echo", "content"), ("touch", "content")}


def call_line(agent, action, args):
    parts = [f"{agent} {action}"]
    for k, v in (args or {}).items():
        for x in (v if isinstance(v, list) else [v]):
            s = "<elided>" if (action, k) in ELIDE else fmt_value(x).replace("\n", " ")
            parts.append(f"{k}={qv(s)}")
    return " ".join(parts)
