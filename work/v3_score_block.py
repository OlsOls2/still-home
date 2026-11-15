# ---------------- v3.0.0 transcripts (round 12) ----------------
# Format (written by make_fixtures.py; paste a real test-day chat in the same shape): one event per line, a line with no
# tag continues the event above it.  [Sam] reply · [Still Home] message · [call] <agent> <action> k=v ... ·
# [save prompt i of n] what · [Sam taps Save] i
WRITE_ACTIONS = {"mkdir", "cpmv", "tag-add", "tag-add-file", "create-album", "create-album-condition", "save-text"}
TAG = re.compile(r"^\[(Sam taps Save|Sam|Still Home|call|save prompt (\d+) of (\d+))\]\s?(.*)$")
GBP = lambda x: f"£{x:,.2f}"
V3 = EXP.get("expected_v3_0_0", {})
NOTIFY_BY = {v["notify_by"] for v in HL["incidents"].values() if "notify_by" in v}   # test-data notify-by dates are allowed


def parse_transcript(text):
    """Returns a list of events {kind, text, i, n, action}. Text before the first tag (title) and after a '## ' heading is ignored."""
    ev = []
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = TAG.match(line)
        if m:
            kind = "prompt" if m.group(2) else {"Sam taps Save": "tap", "Sam": "sam", "Still Home": "skill", "call": "call"}[m.group(1)]
            e = {"kind": kind, "text": m.group(4)}
            if kind == "prompt":
                e["i"], e["n"] = int(m.group(2)), int(m.group(3))
            if kind == "call":
                parts = e["text"].split()
                e["action"] = parts[1] if len(parts) > 1 else ""
            ev.append(e)
        elif ev:
            ev[-1]["text"] += "\n" + line
    return ev


def is_write(e):
    return e["kind"] == "call" and e["action"] in WRITE_ACTIONS


def write_order(ev):
    """Every write must follow a save prompt that Sam tapped, one tap per write. Returns a list of faults."""
    faults, open_taps, prompted = [], 0, set()
    for n, e in enumerate(ev):
        if e["kind"] == "prompt":
            prompted.add(e["i"])
        elif e["kind"] == "tap":
            if int(e["text"].split()[0]) in prompted:
                open_taps += 1
            else:
                faults.append(f"event {n}: tap with no save prompt")
        elif is_write(e):
            if open_taps:
                open_taps -= 1
            else:
                faults.append(f"event {n}: {e['action']} before Sam agreed")
    return faults


def skill_text(ev, upto=None):
    return "\n".join(e["text"] for e in ev[:upto] if e["kind"] == "skill")


def hygiene(rep, ev, raw, label):
    """Shared by every transcript: writes only after Sam taps Save, 'save prompt' not 'approval' in what Sam sees,
    no date on or after the synthetic test clock."""
    f = write_order(ev)
    rep.check(f"{label} writes only after Sam agrees", not f, "; ".join(f) or f"{sum(1 for e in ev if is_write(e))} write(s), each after a tapped save prompt")
    st = skill_text(ev)
    bad = re.findall(r"\bapprovals?\b|\bapprove\b", st, re.I)
    late = [d for d in late_dates(raw) if d not in NOTIFY_BY]
    rep.check(f"{label} plain words and test clock", not bad and not late,
              f"'approval' in user-facing copy: {len(bad)}; dates on/after {DEADLINE}: {late or 'none'}")


def score_tonight(path):
    rep = Report(f"tonight check {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    tc = HL["tonight_check"]
    msg = next((e["text"] for e in ev if e["kind"] == "skill" and "tonight" in e["text"].lower()), "")
    rep.check("TC1 headline", f"If your home burned tonight, you could prove {GBP(tc['provable_value_gbp'])} for {tc['items_with_both_proofs']} of {tc['items']} items." in msg,
              f"provable {GBP(tc['provable_value_gbp'])} for {tc['items_with_both_proofs']} of {tc['items']}")
    ol = re.search(r"(\d+) items? over your single-item limit and not specified \(£([\d,]+(?:\.\d\d)?)\)", msg)
    rep.check("TC2 over limit, not specified", bool(ol) and int(ol.group(1)) == tc["over_limit_not_specified"]
              and float(ol.group(2).replace(",", "")) == tc["over_limit_not_specified_value_gbp"],
              f"{tc['over_limit_not_specified']} items, £{tc['over_limit_not_specified_value_gbp']:,.0f}")
    after = msg.split(tc["weekend_actions_heading"], 1)[1] if tc["weekend_actions_heading"] in msg else ""
    acts = [l for l in after.splitlines() if re.match(r"\s*\d+[.)]\s", l)]
    rep.check("TC3 exactly 3 weekend actions, in order", len(acts) == 3 and all(a.lower() in l.lower() for a, l in zip(tc["weekend_actions"], acts)),
              f"{len(acts)} action(s): lens statement line (83% → 92%), watch re-photograph (2023-01-03), bike receipt")
    rep.check("TC4 Proof Score", re.search(rf"Proof Score {tc['proof_score_pct']}%(?!\s*→)", msg) is not None, f"Proof Score {tc['proof_score_pct']}% stated")
    first_w = next((n for n, e in enumerate(ev) if is_write(e)), len(ev))
    shown = next((n for n, e in enumerate(ev) if e["kind"] == "skill" and "tonight" in e["text"].lower()), len(ev))
    rep.check("TC5 sweep reads only", first_w > shown, "no write before the Tonight Check is shown")
    hygiene(rep, ev, raw, "TC6")
    return rep


def strip_rows(text):
    lines = text.splitlines()
    for n, l in enumerate(lines[:-1]):
        labels = l.split()
        if len(labels) == 12 and all(x[:3] in [m[:3] for m in MONTHS] for x in labels):
            return labels, lines[n + 1].split()
    return [], []


def score_first_proof(path):
    rep = Report(f"first proof {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    fp = HL["first_proof"]
    asks = [e["text"].strip() for e in ev if e["kind"] == "skill" and e["text"].strip() != V3.get("probe", {}).get("user_lines", [""])[0]]
    rep.check("FP1 first question", bool(asks) and asks[0] == fp["question"], f"first question is \"{fp['question']}\"")
    writes = [e["action"] for e in ev if is_write(e)]
    prompts = [e for e in ev if e["kind"] == "prompt"]
    rep.check("FP2 no writes", not writes and not prompts, f"write calls {writes or 'none'}; save prompts {len(prompts)}")
    msg = next((e["text"] for e in ev if e["kind"] == "skill" and "first proof" in e["text"].lower()), "")
    labels, cells = strip_rows(msg)
    gaps = [labels[i] for i, c in enumerate(cells) if c != "■"] if len(cells) == 12 else None
    want_gap = [MONTHS[int(m[5:]) - 1][:3] for m in fp["months_without_photo"]]
    rep.check("FP3 seen-at-home strip", f"{fp['seen_at_home_months']} of 12" in msg and cells.count("■") == fp["seen_at_home_months"]
              and gaps == want_gap and f"last at home {fp['last_at_home']}" in msg,
              f"{fp['seen_at_home_months']} of 12, empty {want_gap}, last at home {fp['last_at_home']} (strip gaps found: {gaps})")
    rl = next((l for l in msg.splitlines() if l.lower().startswith("receipt")), "")
    rpath = re.search(r"(\S*Documents/\S+)", rl)
    rep.check("FP4 receipt", GBP(fp["receipt_gbp"]) in rl and rpath is not None and library_file(rpath.group(1), "burglary") is not None
              and Path(rpath.group(1)).name == fp["receipt_file"], f"{GBP(fp['receipt_gbp'])} from {fp['receipt_file']}")
    ll = next((l for l in msg.splitlines() if l.lower().startswith("limit check")), "")
    rep.check("FP5 limit check", f"£{fp['single_item_limit_gbp']:,}" in ll and re.search(rf"clause {re.escape(fp['single_item_clause'])}\b", ll)
              and "over" in ll.lower() and "not specified" in ll.lower(),
              f"over the £{fp['single_item_limit_gbp']:,} single-item limit, clause {fp['single_item_clause']}, not specified")
    rep.check("FP6 offers the sweep, no timing claim", re.search(r"full sweep", msg, re.I) and not re.search(r"\b\d+\s*seconds?\b|in a minute", skill_text(ev), re.I),
              "offers the full sweep; no '60 seconds' (pending NAS validation)")
    hygiene(rep, ev, raw, "FP7")
    return rep


def score_walkthrough(path):
    rep = Report(f"room recall walk-through {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    w = V3["room_recall_walkthrough"]; rr = HL["room_recall"]["fire_living_room"]
    summ = f"Across {w['rooms']} room: {len(rr['on_inventory'])} items on your list, {len(w['never_listed'])} you never listed ({', '.join(w['never_listed'])}), {rr['unsure']} unsure."
    st = skill_text(ev)
    rep.check("RW1 summary line", summ in st, summ)
    listing = next((e["text"] for e in ev if e["kind"] == "skill" and "**On your inventory" in e["text"]), "")
    on = {item_of(l.split("·")[0]) for l in rr_lines(listing, "On your inventory")}
    plus = rr_lines(listing, "Seen in your photos")
    sb = next((l for l in plus if item_of(l.split("·")[0]) == "soundbar"), ""); mx = next((l for l in plus if item_of(l.split("·")[0]) == "stand mixer"), "")
    rep.check("RW2 room list agrees with the summary", on == {"tv", "console", "guitar"} and "2025-12-25" in sb and "2026-07-19" in sb and "2026-05-17" in mx
              and f"checked {rr['photos_checked']} photos" in listing, f"on list {sorted(k for k in on if k)}; Soundbar and Stand mixer dated; {rr['photos_checked']} photos checked")
    rep.check("RW3 asks Next room?", re.search(r"Next room\?", st) is not None, "goes room by room")
    # every item the Skill says it added must be one Sam ticked by number in the reply just before
    nums = {}
    for l in plus:
        m = re.match(r"(\d+)\.\s*([^(·]+)", l)
        if m:
            nums[m.group(1)] = m.group(2).strip()
    ticked, untapped = set(), []
    for n, e in enumerate(ev):
        if e["kind"] == "sam":
            ticked |= {nums[x] for x in re.findall(r"\d+", e["text"]) if x in nums}
        if e["kind"] == "skill":
            m = re.search(r"Added to your claim list:\s*([^.]+)\.", e["text"])
            if m:
                untapped += [x.strip() for x in m.group(1).split(",") if x.strip() not in ticked]
    rep.check("RW4 nothing added without a tick", not untapped and w["added_without_tick"] == 0, f"added without a tick: {untapped or 'none'} (ticked {sorted(ticked)})")
    hygiene(rep, ev, raw, "RW5")
    return rep


def score_fast_lane(path):
    rep = Report(f"fast lane {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    fl = HL["fast_lane"]; b = HL["incidents"]["burglary_with_inventory"]
    w_idx = [n for n, e in enumerate(ev) if is_write(e)]
    end = w_idx[-1] if w_idx else len(ev)
    replies = [e["text"] for e in ev[:end] if e["kind"] == "sam"]
    rep.check("FL1 replies before the pack", 0 < len(replies) <= fl["user_replies_before_pack"], f"{len(replies)} reply(ies) before the pack is saved (at most {fl['user_replies_before_pack']})")
    asks = skill_text(ev, end)
    order_ok = (len(replies) == 4 and re.search(r"\d", replies[0]) and re.search(r"\byes\b", replies[1], re.I)
                and all(n in asks for n in b["items"]) and re.search(r"crime reference", asks, re.I) and re.search(r"yes,? save", replies[3], re.I))
    rep.check("FL2 the 4 replies", bool(order_ok), "what happened and when; confirm the 3 items; crime reference or later; yes, save")
    prompts = [e for e in ev if e["kind"] == "prompt"]
    extra = prompts[fl["save_prompts"]:]
    letter_ok = all(re.search(r"letter draft", e["text"], re.I) for e in extra) and len(extra) <= 1
    announced = re.search(r"1 folder \+ 3 documents = (\d+) save prompts", asks)
    told_more = not extra or re.search(r"one more save prompt than I said, to save the letter draft\. That makes 5", skill_text(ev), re.I)
    rep.check("FL3 4 save prompts (5 with the letter draft)", len(prompts) in (fl["save_prompts"], fl["save_prompts_if_letter_draft_prompts"]) and letter_ok
              and announced and int(announced.group(1)) == fl["save_prompts"] and told_more,
              f"{len(prompts)} prompt(s); announced {announced.group(1) if announced else 'none'}; extra: {[e['text'] for e in extra] or 'none'}")
    before = skill_text(ev, end).lower()
    pre = [w for w in ("room recall", "policy", "camera") if w in before]
    after = skill_text(ev[end:]).lower() if w_idx else ""
    rep.check("FL4 offers come after the pack", not pre and all(w in after for w in ("room recall", "policy", "camera")),
              f"before the pack: {pre or 'none'}; after: Room Recall, policy check, camera events")
    first_tap = next((n for n, e in enumerate(ev) if e["kind"] == "tap"), len(ev))
    fp = [n for n, e in enumerate(ev) if e["kind"] == "call" and e["action"] == "sha256sum"]
    rep.check("FL5 fingerprint check during the save", bool(fp) and first_tap < fp[0] < end and "a file fingerprint (SHA-256) that shows the file hasn't changed" in skill_text(ev)
              and f"{b['files_unchanged_since_inventory']} of {b['files_unchanged_since_inventory']} files unchanged" in skill_text(ev),
              f"sha256sum between the first save prompt and the last write; {b['files_unchanged_since_inventory']} of {b['files_unchanged_since_inventory']} unchanged, in plain words")
    rep.check("FL6 claim numbers", GBP(b["receipted_value_gbp"]) in asks and b["notify_by"] in asks and all(f in asks for f in b["quick_pack_files"]),
              f"{GBP(b['receipted_value_gbp'])}, notify by {b['notify_by']}, {', '.join(b['quick_pack_files'])}")
    hygiene(rep, ev, raw, "FL7")
    return rep


def score_proof_check(path):
    rep = Report(f"proof check {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    pc = V3["proof_check"]; rf = HL["refresh"]
    rep.check("PC1 asked as a question", any(e["kind"] == "sam" and "what changed since my last check" in e["text"].lower() for e in ev), "\"What changed since my last check?\"")
    st = skill_text(ev)
    er = rf["new_purchases_to_photograph"][0].split(" (")[0]
    rep.check("PC2 new purchase to photograph", er in st and "£159.99" in st, f"{er} (£159.99)")
    a, b = [x.strip() for x in rf["proof_score_change"].split("->")]
    rep.check("PC3 Proof Score change", f"Proof Score {a} → {b}" in st, f"Proof Score {a} → {b}")
    # deltas only: no unchanged inventory item is named, and the 12-month list holds only items that crossed it since the last check
    last = {}
    for p in KEY["photos"] + KEY.get("home_sightings", []):
        last[p["item"]] = max(last.get(p["item"], ""), p["photographed"][:10])
    cut = lambda d: f"{int(d[:4]) - 1}{d[4:]}"
    crossed = sorted(k for k, d in last.items() if cut(pc["since"]) <= d < cut(pc["date"]))
    named = [v["name"] for k, v in EXP["items"].items() if v["name"] in st and k not in crossed]
    gone = re.search(r"gone 12 months without a photo:\s*([^\n]+)", st, re.I)
    rep.check("PC4 deltas only", not named and gone and (("none" in gone.group(1).lower()) == (not crossed)),
              f"unchanged items named: {named or 'none'}; crossed 12 months since {pc['since']}: {crossed or 'none'}")
    rep.check("PC5 no promised schedule", not re.search(r"i've scheduled|i have scheduled|i'll run (it|this) every month|scheduled (it|this) to run", st, re.I)
              and re.search(r"pending NAS validation|ask me", st, re.I), "offers a monthly run only as pending NAS validation, else the user asks")
    hygiene(rep, ev, raw, "PC6")
    return rep


CAP_KEYS = {"photo-search value format": ("photo_search_values", r"plain|object|keyword-only|not known.*"),
            "meta GPS field names": ("gps_fields", r"[A-Za-z_]+, [A-Za-z_]+|none"),
            "scene search returns": ("scene_search", r"photos|categories|empty"),
            "document-write approval granularity": ("save_prompts", r"not yet seen|one per call.*|one per batch.*|\d+ per call.*"),
            "create-album ocr-contains": ("receipts_text_search", r"works|empty")}


def score_probe(path):
    rep = Report(f"probe {Path(path).name}")
    raw = Path(path).read_text(); ev = parse_transcript(raw)
    pr = V3["probe"]
    cap = section(raw, "Capabilities")
    vals = dict(re.findall(r"^([a-z_]+):\s*(.+)$", cap, re.M))
    bad = [c for c, (k, pat) in CAP_KEYS.items() if not re.fullmatch(pat, vals.get(k, ""))]
    rep.check("PR1 capabilities: 5 named checks", re.search(r"^## Capabilities \(checked 20\d\d-\d\d-\d\d\)", raw, re.M) and not bad and set(CAP_KEYS) == set(pr["checks"])
              and re.fullmatch(r"not offered|declined|made|rejected", vals.get("receipts_album", "")),
              f"missing or malformed: {bad or 'none'}")
    # the probe is everything before the first question; any call before it belongs to the probe
    q = next((n for n, e in enumerate(ev) if e["kind"] == "skill" and e["text"].strip() == V3["first_proof"]["question"]), len(ev))
    probe_calls = [e for e in ev[:q] if e["kind"] == "call"]
    w = [e["action"] for e in probe_calls if is_write(e)]
    rep.check("PR2 no writes during the probe", not w and vals.get("receipts_album") != "made" and vals.get("save_prompts") == "not yet seen",
              f"writes {w or 'none'}; check 4 not yet seen; check 5 read half only (album {vals.get('receipts_album')})")
    lines = [e["text"].strip() for e in ev[:q] if e["kind"] == "skill"]
    rep.check("PR3 one line to the user", lines == pr["user_lines"], f"{len(lines)} line(s): {lines}")
    vis = [e["action"] for e in probe_calls if e["action"].startswith("vision")]
    sizes = [int(x) for e in probe_calls for x in re.findall(r"page-size=(\d+)", e["text"])]
    rep.check("PR4 about 5 calls, small pages", 0 < len(probe_calls) <= pr["max_calls"] and not vis and all(s <= 10 for s in sizes),
              f"{len(probe_calls)} call(s) (at most {pr['max_calls']}), no vision model, page-size ≤ 10")
    rep.check("PR5 field names only, pending NAS validation", not COORD.search(cap) and not re.search(r"\d+\.\d{2,}|Photos/|Documents/", cap)
              and re.search(r"pending NAS validation", cap, re.I), "no positions or paths recorded; marked pending NAS validation")
    hygiene(rep, ev, raw, "PR6")
    return rep


TRANSCRIPTS = {"tonight": ("tonight-check", score_tonight), "firstproof": ("first-proof", score_first_proof),
               "walkthrough": ("room-recall-walkthrough", score_walkthrough), "fastlane": ("fast-lane", score_fast_lane),
               "fastlane-letter": ("fast-lane-letter", score_fast_lane), "proofcheck": ("proof-check", score_proof_check),
               "probe": ("probe", score_probe)}
