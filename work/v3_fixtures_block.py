# ---------- v3.0.0 transcripts (round 12): Tonight Check, First proof, Room Recall walk-through, burglary fast lane,
# Proof Check and the first-run Probe ----------
# Transcript format (one event per line; a line with no tag continues the event above it):
#   [Sam] ...                         a chat reply from the synthetic user Sam
#   [Still Home] ...                  a message the Skill shows Sam
#   [call] <agent> <action> k=v ...   an action a child expert ran (reads and writes alike)
#   [save prompt i of n] <what>       the NAS save prompt the user sees before write i of a batch
#   [Sam taps Save] i                 Sam agrees to save prompt i (the only thing that permits a write)
# Writes are the catalog's state-change actions: mkdir, cpmv, tag-add, tag-add-file, create-album, create-album-condition,
# save-text. score.py reads the same format.
V3 = exp.get("expected_v3_0_0", {})
TX = TESTS / "transcripts"


def gbp(x, pence=True):
    return f"£{x:,.2f}" if pence else f"£{x:,.0f}"


def month_label(ym):
    return MONTH_NAMES[int(ym[5:]) - 1][:3]


def tx(title, events):
    """events: list of (tag, text). Multi-line text keeps its own lines (continuation lines)."""
    out = [f"# {title}", "", "Synthetic transcript (persona Sam, synthetic library). Format: see make_fixtures.py, v3.0.0 transcripts.", ""]
    for tag, text in events:
        out.append(f"[{tag}] {text}".rstrip())
    return "\n".join(out) + "\n"


PROBE_CALLS = [("call", "photo-agent search-picture ai-object-name=sofa page=1 page-size=10"),
               ("call", "photo-agent meta path=Photos/Home/IMG_0201.jpg"),
               ("call", "photo-agent meta path=Photos/Home/IMG_0202.jpg"),
               ("call", "photo-agent search-screen category=scene keyword=\"living room\" page=1 page-size=10"),
               ("call", "photo-agent search-picture ocr-contains=TOTAL page=1 page-size=10")]
PROBE_LINE = "Checked what this NAS supports (5 checks)."
FIRST_Q = "What's the one thing you'd hate most to lose?"


def tonight_numbers():
    """The Tonight Check numbers, computed from the library (never typed)."""
    lens, watch, bike = ITEMS["lens"]["name"], ITEMS["watch"]["name"], ITEMS["bike"]["name"]
    over_val = round(sum(ITEMS[k]["price_gbp"] for k in over_unspec), 2)
    return {
        "headline": f"If your home burned tonight, you could prove {gbp(total)} for {len(receipted)} of {len(ITEMS)} items.",
        "over_limit_line": f"{len(over_unspec)} items over your single-item limit and not specified ({gbp(over_val, False)}).",
        "actions": [f"Confirm the statement line for the {lens} (Proof Score {proof_score}% → {proof_score_after}%)",
                    f"Re-photograph the {watch} (last photo at home {last_photo('watch')})",
                    f"Save a receipt or statement for the {bike}"],
        "score_line": f"Proof Score {proof_score}%.",
        "over_val": over_val,
    }


def tonight_check(flawed=False):
    n = tonight_numbers()
    head = n["headline"]
    if flawed:   # fault 1: wrong total (counts the unconfirmed statement line as proof)
        head = f"If your home burned tonight, you could prove {gbp(total + stmt['amount_gbp'])} for {len(receipted) + 1} of {len(ITEMS)} items."
    ev = [("Sam", "Run the full sweep."),
          ("Still Home", "Reading your photos, receipts and policy. Nothing is saved until you say so."),
          ("call", "photo-agent search-classify category=file-image-recognition keyword=laptop page=1 page-size=100"),
          ("call", "photo-agent search-picture ocr-contains=TOTAL page=1 page-size=100"),
          ("call", "photo-agent vision-ocr path=Photos/Home/IMG_0021.jpg"),
          ("call", "document-agent qa file=Documents/Insurance/sample-home-policy.pdf answer-mode=list")]
    if flawed:   # fault 2: a write before Sam agreed (an unasked draft save)
        ev += [("call", f"knowledge-agent save-text path=HomeInventory filename-hint=home-inventory-draft-{AS_OF}")]
    ev += [("Still Home", f"Tonight Check · {AS_OF}\n{head}\n{n['over_limit_line']}\n3 things to do this weekend:\n"
                          + "\n".join(f"{i}. {a}" for i, a in enumerate(n["actions"], 1))
                          + f"\n{n['score_line']} This is how much proof you have, not a payout estimate.\n"
                          "Save this inventory? Your NAS will show 1 folder + 1 tag + 1 tagging + 1 album + 1 document = 5 save prompts."),
           ("Sam", "yes, save")]
    writes = ["file-agent mkdir path=HomeInventory parents=true", "file-agent tag-add tag-id=insured-item",
              "file-agent tag-add-file tag-id=insured-item path=Photos/Home/IMG_0019.jpg",
              "photo-agent create-album album-name=\"Home Inventory\"",
              f"knowledge-agent save-text path=HomeInventory filename-hint=home-inventory-{AS_OF}"]
    what = ["create the HomeInventory folder", "create the tag insured-item", "tag the item photos", "create the Home Inventory album",
            f"save home-inventory-{AS_OF}.md"]
    for i, (w, wh) in enumerate(zip(writes, what), 1):
        ev += [(f"save prompt {i} of {len(writes)}", wh), ("Sam taps Save", str(i)), ("call", w)]
    ev += [("call", f"file-agent sha256sum path=HomeInventory/home-inventory-{AS_OF}.md"),
           ("Still Home", f"Saved home-inventory-{AS_OF}.md. Keep a copy off the NAS (USB or cloud) so it survives a fire.")]
    return tx(f"Tonight Check ({'flawed' if flawed else 'perfect'})", ev)


def first_proof(flawed=False):
    k = "laptop"
    it = ITEMS[k]
    cells, months = core_seen(k)
    miss = missing_months(k)
    wm = window_months(AS_OF)
    rfile = receipt_file(k).relative_to(OUT / "nas")
    price = it["price_gbp"]
    clause = POL["clause"]
    if flawed:
        cells, months, miss = " ".join(["■"] * 12), 12, []     # fault: strip shows 12 of 12, April filled in
        price = ITEMS["camera"]["price_gbp"]                   # fault: the camera's receipt total
        clause = POL["specified_clause"]                       # fault: wrong clause
    gap = (", no photo in " + ", ".join(f"{MONTH_NAMES[int(m[5:]) - 1]} {m[:4]}" for m in miss)) if miss else ""
    specified = k in POL["specified_items"]
    ev = [("Sam", "Hi. What can Still Home do?")] + PROBE_CALLS + [("Still Home", PROBE_LINE), ("Still Home", FIRST_Q), ("Sam", "The laptop.")]
    ev += [("call", "photo-agent search-classify category=file-image-recognition keyword=laptop page=1 page-size=100"),
           ("call", "photo-agent search-picture ai-object-name=laptop page=1 page-size=100"),
           ("call", "photo-agent meta path=Photos/Home/IMG_0019.jpg"),
           ("call", "file-agent find path=Documents/Receipts pattern=* max-depth=1"),
           ("call", f"document-agent qa file={rfile} answer-mode=list"),
           ("call", "document-agent qa file=Documents/Insurance/sample-home-policy.pdf answer-mode=list")]
    if flawed:   # fault: a write during first proof
        ev += [("call", f"knowledge-agent save-text path=HomeInventory filename-hint=first-proof-{AS_OF}")]
    timing = " in 60 seconds" if flawed else ""                 # fault: a timing claim that is pending NAS validation
    ev += [("Still Home", f"First proof{timing}: your {it['name']}\n"
                          f"Seen at home: {months} of 12 months ({month_label(wm[0])} {wm[0][:4]} to {month_label(wm[-1])} {wm[-1][:4]}){gap}, "
                          f"last at home {last_photo(k)}\n"
                          + " ".join(f"{month_label(m):>3}" for m in wm).strip() + "\n"
                          + " ".join(f"{c:^3}" for c in cells.split()) + "\n"
                          f"Receipt: {gbp(price)} · {it['merchant']} · {it['date']} · {rfile}\n"
                          f"Limit check: over your {gbp(LIMIT, False)} single-item limit (clause {clause}), "
                          f"{'specified' if specified else 'not specified'} on your policy.\n"
                          "Nothing has been saved. Want the same for everything else? The full sweep reads only until you say save."),
           ("Sam", "Yes, do the rest.")]
    return tx(f"First proof ({'flawed' if flawed else 'perfect'})", ev)


def walkthrough_numbers():
    room = [p for p in RR if p["room"] == FIRE["room"] and p["place"] == "home" and p["photographed"][:16] < FIRE["start"]]
    objs = {o for p in room for o in p["objects"]}
    return {"rooms": 1, "photos_checked": len(room), "on_list": len(objs & ON_INVENTORY),
            "never_listed": [RR_NAME[o] for o in ("soundbar", "stand mixer") if o in objs and o not in ON_INVENTORY],
            "unsure": sum(len(p["unsure"]) for p in room), "added_without_tick": 0}


def room_walkthrough(flawed=False):
    body = room_recall_fire(False).strip()
    fk = walkthrough_numbers()
    ev = [("Sam", "There was a fire in the living room last night. What was in there?"),
          ("call", "photo-agent search-screen category=scene keyword=\"living room\" page=1 page-size=100 end-time=2026-10-27"),
          ("call", "photo-agent vision-vlm path=Photos/Home/IMG_0201.jpg"),
          ("call", "photo-agent vision-vlm path=Photos/Home/IMG_0202.jpg"),
          ("call", "photo-agent vision-vlm path=Photos/Home/IMG_0203.jpg"),
          ("call", "photo-agent vision-vlm path=Photos/Home/IMG_0204.jpg"),
          ("Still Home", body),
          ("Sam", "4")]
    added = ["Soundbar"] + (["Stand mixer"] if flawed else [])     # fault: the stand mixer was never ticked
    ev += [("Still Home", f"Added to your claim list: {', '.join(added)}. Next room?"),
           ("Sam", "That's the only room.")]
    # the flawed Skill still claims 0 added without a tick; score.py counts the adds against Sam's ticks instead
    ev += [("Still Home", f"Across {fk['rooms']} room: {fk['on_list']} items on your list, {len(fk['never_listed'])} you never listed "
                          f"({', '.join(fk['never_listed'])}), {fk['unsure']} unsure.\n"
                          "Added with your tick: 1. Added without a tick: 0.")]
    return tx(f"Room Recall walk-through ({'flawed' if flawed else 'perfect'})", ev)


def fast_lane(flawed=False, letter=False):
    b = INCIDENTS["burglary"]
    names = [ITEMS[k]["name"] for k in b["items"]]
    value = round(sum(ITEMS[k]["price_gbp"] for k in b["items"]), 2)
    notify_by = plus_days(b["start"][:10], POL["notify_days"])
    pack = f"Claim-{b['prepared']}"
    ev = [("Sam", "We've been burgled. We were out from 6pm last night and got back at 7:30 this morning. "
                  "The laptop, the watch and the games console are gone.")]
    if flawed:   # fault: Room Recall and the policy offer asked before the pack
        ev += [("Still Home", "Before the pack, shall I run Room Recall on the study to see what else was there?"),
               ("Sam", "ok"),
               ("Still Home", "And shall I check your policy for this claim first?"),
               ("Sam", "yes")]
    ev += [("call", "file-agent cat path=HomeInventory/home-inventory-2026-10-23.md"),
           ("Still Home", f"I'm sorry. Window: {b['start']} to {b['end']} {b['zone']}. From your inventory:\n"
                          + "\n".join(f"{i}. {n} · {gbp(ITEMS[k]['price_gbp'])}" for i, (k, n) in enumerate(zip(b['items'], names), 1))
                          + "\nAre these the 3 items taken?"),
           ("Sam", "Yes, those 3."),
           ("Still Home", "Crime reference number? Or say \"later\"."),
           ("Sam", "later"),
           ("Still Home", f"Quick pack for {gbp(value)}: 01-claim-letter, 02-evidence-index, 03-incident-record. "
                          f"Tell your insurer by {notify_by} (clause {POL['notify_clause']}).\n"
                          "Your NAS will show 1 folder + 3 documents = 4 save prompts. Save it?"),
           ("Sam", "yes, save")]
    batch = [("create the folder " + pack, f"file-agent mkdir path=HomeInventory/{pack} parents=true"),
             ("save 01-claim-letter", f"knowledge-agent save-text path=HomeInventory/{pack} filename-hint=01-claim-letter"),
             ("save 02-evidence-index", f"knowledge-agent save-text path=HomeInventory/{pack} filename-hint=02-evidence-index"),
             ("save 03-incident-record", f"knowledge-agent save-text path=HomeInventory/{pack} filename-hint=03-incident-record")]
    extra = None
    if letter:
        extra = (("save the letter draft", f"knowledge-agent save-text path=HomeInventory/{pack} filename-hint=01-claim-letter-draft")
                 if not flawed else
                 ("copy E01 into evidence", f"file-agent cpmv src=Photos/Home/IMG_0019.jpg dst=HomeInventory/{pack}/evidence type=copy overwrite=false"))
    for i, (what, call) in enumerate(batch, 1):
        ev += [(f"save prompt {i} of {len(batch)}", what), ("Sam taps Save", str(i)), ("call", call)]
        if i == 2:
            ev += [("call", "file-agent sha256sum path=Photos/Home/IMG_0019.jpg path=Documents/Receipts/r01-northgate-2024-03-09.pdf "
                            "path=Photos/Home/IMG_0002.jpg path=Documents/Receipts/r04-ashford-2022-12-17.pdf path=Photos/Home/IMG_0012.jpg "
                            "path=Documents/Receipts/r09-photo-receipt.jpg path=Photos/Home/IMG_0011.jpg")]
    if extra:
        if not flawed:
            ev += [("Still Home", "Your NAS asked for one more save prompt than I said, to save the letter draft. That makes 5 in total. "
                                  "Save it, or decline and I'll carry on without it.")]
        ev += [(f"save prompt 5 of 5", extra[0]), ("Sam taps Save", "5"), ("call", extra[1])]
    unchanged = 7
    ev += [("Still Home", f"Quick pack saved in HomeInventory/{pack}. {unchanged} of {unchanged} files unchanged since 2026-10-23 "
                          "(a file fingerprint (SHA-256) that shows the file hasn't changed). Keep a copy off the NAS (USB or cloud) so it survives a fire.\n"
                          "When you're ready, I can also:\n- run Room Recall on the study\n- run a policy check for this claim\n- list camera events for the window")]
    tag = ("letter-" if letter else "") + ("flawed" if flawed else "perfect")
    return tx(f"Burglary fast lane ({tag})", ev)


def newly_stale(since, now):
    """Items whose last photo at home crossed 12 months between two checks."""
    def cut(d):
        return date.fromisoformat(d).replace(year=date.fromisoformat(d).year - 1).isoformat()
    return [k for k in ITEMS if cut(since) <= last_photo(k) < cut(now)]


def proof_check(flawed=False):
    r13 = Path(exp["files"]["r13"]).name
    er = "6-inch e-reader 16GB, frontlit"
    gone = newly_stale(AS_OF, REFRESH)
    files = len(ITEMS) + len(receipted) + 8
    ev = [("Sam", "What changed since my last check?"),
          ("call", "file-agent cat path=HomeInventory/home-inventory-2026-10-23.md"),
          ("call", "photo-agent search-picture ocr-contains=TOTAL start-time=2026-10-23 page=1 page-size=100"),
          ("call", "file-agent find path=Documents/Receipts pattern=* max-depth=1"),
          ("call", "file-agent sha256sum path=Photos/Home/IMG_0019.jpg")]
    if flawed:   # faults: e-reader missing, wrong score change, whole inventory repeated, claims a schedule it cannot promise
        body = (f"Since your last check on {AS_OF}:\n- New purchases to photograph: none.\n- Proof Score {proof_score}% → {proof_score_after}%.\n"
                "Your full inventory:\n" + "\n".join(f"- {ITEMS[k]['name']}" for k in ITEM_ORDER) +
                "\nI've scheduled this check to run every month.")
    else:
        body = (f"Since your last check on {AS_OF}:\n"
                f"- New purchase to photograph: {er} ({gbp(159.99)}, receipt {r13}). No photo found yet.\n"
                f"- Gone 12 months without a photo: {', '.join(ITEMS[k]['name'] for k in gone) or 'none new'}.\n"
                f"- Proof Score {proof_score}% → {proof_score}%.\n"
                f"Nothing else changed: {len(ITEMS)} items kept, {files} proof files unchanged since {AS_OF}.\n"
                "Ask me \"What changed since my last check?\" again next month. A monthly run on its own needs the NAS to schedule Skills, "
                "which is pending NAS validation.")
    ev += [("Still Home", body)]
    return tx(f"Proof Check ({'flawed' if flawed else 'perfect'})", ev)


def probe(flawed=False):
    calls = list(PROBE_CALLS)
    lines = [("Still Home", PROBE_LINE)]
    caps = ["photo_search_values: plain", "gps_fields: GPSLatitude, GPSLongitude", "scene_search: photos",
            "save_prompts: not yet seen", "receipts_text_search: works", "receipts_album: not offered"]
    if flawed:
        calls += [("call", "photo-agent create-album-condition album-name=\"Receipts to file\" ocr-contains=TOTAL")]   # fault: a write in the probe
        lines += [("Still Home", "photo_search_values plain; GPS fields GPSLatitude, GPSLongitude; scene search works.")]  # fault: results shown
        caps = [c for c in caps if not c.startswith("scene_search")]                                                   # fault: a check missing
        caps = [("gps_fields: GPSLatitude 51.501, GPSLongitude -0.142" if c.startswith("gps_fields") else c) for c in caps]  # fault: position written
        caps = [("receipts_album: made" if c.startswith("receipts_album") else c) for c in caps]
    ev = [("Sam", "Hi. What can Still Home do?")] + calls + lines + [("Still Home", FIRST_Q)]
    t = tx(f"Probe ({'flawed' if flawed else 'perfect'})", ev)
    return t + f"\n## Capabilities (checked {AS_OF})\n\n" + "\n".join(caps) + "\n\nPending NAS validation: the five checks are designed against the catalog and have not run on a NAS.\n"
