"""Compare two shot studies, research a technique and recall a local decision."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path
import sys

import references as ref
from discovery import ENDPOINTS, fetch, links
from find import board_path, index_file, lookup, words
from memory import KINDS, private_path, recall, remember
from lab_bridge import portable, read_export, recall_lab, trial_values

ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "assets" / "atlas.json"
DIRECTIONS = ROOT / "assets" / "directions.json"


def library(custom=None):
    if custom:
        custom = custom.expanduser().resolve()
    if custom and (custom.stat().st_size > 8_000_000 or not custom.is_file()):
        raise ValueError("Check the private atlas file.")
    doc, refs = index_file(ATLAS)
    directions = json.loads(DIRECTIONS.read_text("utf8"))
    sources = {}
    index = {}
    for r in doc["shots"]:
        k = r["id"]
        plan = directions[k]
        r["tags"] = r["tags"] + plan["keywords"].split()
        index[k] = r
        sources[k] = ATLAS
    if custom:
        own, names = index_file(custom)
        if own["edition"] != "custom" or set(refs) & set(names):
            raise ValueError("Choose a custom atlas with unique source IDs.")
        refs.update(names)
        for r in own["shots"]:
            k = r["id"]
            if k in index or ref.canonical(k) in ref.records()[1]:
                raise ValueError("Choose an unused ID for your board.")
            index[k] = r
            sources[k] = custom
            doc["shots"].append(r)
    return doc, refs, index, directions, sources


def study(data, key, lang, detail=True):
    doc, refs, index, plans, sources = data
    if key not in index:
        return ref.study(key, lang, detail)
    r = index[key]
    meta = refs[r["source"]]
    board_path(sources[key], r)
    plan = plans.get(key, {})
    content = plan.get(lang, {})
    card = dict(id=key, title=content.get("title", r["title"]), topic=r["topic"],
                source=meta["title"], credit=meta["author"], frames=r.get("frames"),
                seconds=r["seconds"], landmark=content.get("labels", r["labels"]), board=r["board"],
                library="built-in" if plan else "personal", observed=content.get("observed", r["look"]),
                check=content.get("check", r["check"]))
    if detail:
        card.update(trial=r["try"], suggested_framing=content.get("frame", r["try"]),
                    suggested_rhythm=content.get("rhythm", r["try"]), skill=r["skill"])
    return card


def search(data, q, topic, limit, lang):
    doc, refs, index, plans, sources = data
    if not words(q) and not topic:
        raise ValueError("Describe an action or provide --topic.")
    ranked = lookup(doc, refs, q, topic=topic)
    ranked.sort(key=lambda r: r["id"] != q.strip())
    if not ranked:
        return dict(matches=[], suggestion="Search a physical action, add a local board or try the links command.")
    winner = ranked[0]["id"]
    partner = plans.get(winner, {}).get("partner")
    return dict(matches=[study(data, r["id"], lang, False) for r in ranked[:limit]],
                contrast=partner, contrast_role="timing suggestion" if partner else None)


def beats(card, direction, fps, start, stretch):
    if not 1 <= start <= 1_000_000 or not 1 <= fps <= 240 or not Fraction(1, 10) <= stretch <= 8:
        raise ValueError("Use a positive start, 1–240 fps and 0.1–8 for stretch.")
    if direction:
        seconds = [Fraction(n, direction.get('clock', 30)) for n in direction["offsets"]]
    else:
        ts = card["seconds"]
        if not ts[0] < ts[1] < ts[2]:
            raise ValueError("A personal timing board needs three increasing timestamps.")
        seconds = [Fraction(str(n)) - Fraction(str(ts[0])) for n in ts]
    def nearest(val):
        return math.floor(val + Fraction(1, 2))
    result = [start + nearest(s * fps * stretch) for s in seconds]
    if not result[0] < result[1] < result[2]:
        raise ValueError("Two beats overlap at this rate. Increase stretch or fps.")
    return result


def mix(data, frame, rhythm=None, fps=Fraction(30), start=1, stretch=Fraction(1), lang="en"):
    plans = data[3]
    frame = frame if frame in data[2] else ref.canonical(frame)
    if rhythm and rhythm not in data[2]:
        rhythm = ref.canonical(rhythm)
    if frame not in data[2] or (rhythm and rhythm not in data[2]):
        plans = ref.directions(plans)
    rhythm = rhythm or plans.get(frame, {}).get("partner")
    if not rhythm or frame == rhythm:
        raise ValueError("Choose a different timing board as the second argument.")
    a, b = (study(data, k, lang) for k in (frame, rhythm))
    frames = beats(b, plans.get(rhythm), fps, start, stretch)
    framing = a["suggested_framing"]
    timing = b["suggested_rhythm"]
    check = plans.get(frame, {}).get(lang, {}).get("check", a["check"])
    demo = (frame, rhythm) == ("wing-skim", "crystal-landing")
    english = lang == "en"
    labels = (["Approach", "Contact", "Light peak"] if english else ["Approche", "Contact", "Pic de lumière"]) if demo else (
        ["Lead", "Beat", "Response"] if english else ["Élan", "Temps fort", "Réponse"])
    if demo:
        timing = ("Try a glow on the water after the tip touches. Leave the first ripple on contact." if english else
                  "Fais culminer la lumière après le contact de l’aile. Garde le premier remous au contact.")
    timeline = [{"frame": f, "seconds": round(float((f-1)/fps), 6), "label": t} for f,t in zip(frames,labels)]
    refs = [{k:c[k] for k in ("id","source","credit","frames","seconds","board","library","observed")} for c in (a,b)]
    for row, card in zip(refs, (a,b)):
        if card["library"] == "reference":
            row.update(url=card["url"], basis=card["basis"], channel=card["channel"])
    return dict(status="trial", framing=framing, rhythm=timing, fps=str(fps), timeline=timeline,
                delay_frames=frames[2]-frames[1], check=check, sources=refs,
                next_skill=a["skill"], timing_wrap=plans.get(rhythm, {}).get("wrap"))


def as_text(obj):
    if isinstance(obj, list):
        if not obj:
            return "No results. Try another action or source."
        return "\n\n".join(as_text(x) for x in obj)
    if "matches" in obj:
        body = as_text(obj["matches"])
        if obj.get("contrast"):
            body += "\n\nCompare timing with " + obj["contrast"] + " (suggested exercise)."
        return body
    if "framing" in obj:
        rows = [f"Trial at {obj['fps']} fps", obj["framing"], obj["rhythm"]]
        rows += [f"{q['frame']}  {q['label']}  ({q['seconds']:.3f} s)" for q in obj["timeline"]]
        rows += ["Check · " + obj["check"]]
        rows += [f"{q['id']} · {q['source']} · {q['frames'] or q['seconds']} {q.get('url', '')}".strip() for q in obj["sources"]]
        return "\n".join(rows)
    return "\n".join(f"{k.replace('_',' ')} · {v}" for k,v in obj.items() if v is not None and v != "")


def options():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("find", "refs", "guide", "show", "mix", "check", "links", "web", "note", "recall", "replay"):
        a = sub.add_parser(name)
        a.add_argument("--json", action="store_true", help="Print a structured result.")
        if name == "replay":
            a.add_argument("file", type=Path, help="Read a local shot-trial JSON from the lab.")
        if name in ("find","show","mix","check"):
            a.add_argument("--atlas", type=Path, help="Add your separate personal atlas.json.")
        if name in ("find","show","mix","check","replay","refs"):
            a.add_argument("--lang", choices=("en","fr"), default="en", help="Direction language. Original notes remain in their source language.")
        if name in ("find","web","recall","refs","guide"):
            a.add_argument("--limit", type=int, choices=range(1,9), default=2)
        if name in ("find","links","web"):
            a.add_argument("query")
        if name in ("find","refs"):
            a.add_argument("--topic")
        if name == "refs":
            a.add_argument("query", nargs="?", default="")
            a.add_argument("--studio", default="", help="Publisher or credited creator.")
            a.add_argument("--3d", dest="only3d", action="store_true", help="Only shots visually tagged 3D.")
        if name == "guide":
            a.add_argument("kind", choices=tuple(ref.KINDS))
            a.add_argument("query", nargs="?", default="")
        if name == "check":
            a.add_argument("--references", action="store_true", help="Check all static references.")
        if name == "show":
            a.add_argument("id")
        if name == "mix":
            a.add_argument("framing")
            a.add_argument("rhythm", nargs="?")
            a.add_argument("--fps", type=Fraction, default=Fraction(30))
            a.add_argument("--start", type=int, default=1)
            a.add_argument("--stretch", type=Fraction, default=Fraction(1))
            a.add_argument("--save", type=Path, help="Write a new local exercise JSON.")
        if name == "web":
            a.add_argument("--provider", choices=tuple(ENDPOINTS), required=True)
        if name in ("note","recall"):
            a.add_argument("--book", type=Path, required=True)
            a.add_argument("--project", required=True)
            a.add_argument("--kind", choices=KINDS, required=name=="note")
        if name == "note":
            a.add_argument("note")
            a.add_argument("--topic", required=True)
            for k in ("marker","source","credit","page","replaces"):
                a.add_argument("--"+k, default="")
            a.add_argument("--confirmed", action="store_true")
        if name == "recall":
            a.add_argument("query", nargs="?", default="")
            a.add_argument("--decisions", action="store_true")
            a.add_argument("--history", action="store_true")
    return p


def run(a):
    if a.cmd == "refs":
        return ref.search(a.query, a.studio, a.topic, a.only3d, a.limit, a.lang)
    if a.cmd == "guide":
        return ref.guide(a.kind, a.query, a.limit)
    if a.cmd == "web":
        return fetch(a.provider, a.query, a.limit)
    if a.cmd == "links":
        return links(a.query)
    if a.cmd == "note":
        return remember(a)
    if a.cmd == "recall":
        if a.book.suffix.lower() == ".json":
            return recall_lab(a, ref.directions(library()[3]))
        return recall(a)
    if a.cmd == "replay":
        data = library()
        pair, rate, start, scale = trial_values(read_export(a.file, "trial"), ref.directions(data[3]))
        return mix(data, *pair, rate, start, scale, a.lang)
    data = library(a.atlas)
    if a.cmd == "check":
        for k in data[2]:
            study(data, k, a.lang)
            if k in data[3]:
                mix(data, k, lang=a.lang)
        if a.references:
            return ref.audit(data[3])
        return {"status":"OK", "boards":len(data[2]), "exercises":len(data[3])}
    if a.cmd == "find":
        return search(data, a.query, a.topic, a.limit, a.lang)
    if a.cmd == "show":
        return study(data, a.id, a.lang)
    obj = mix(data, a.framing, a.rhythm, a.fps, a.start, a.stretch, a.lang)
    if a.save is not None:
        dest = private_path(a.save)
        if dest.suffix.lower() != ".json":
            raise ValueError("Choose a new JSON path.")
        dest.parent.mkdir(exist_ok=True, parents=True)
        with dest.open("x", encoding="utf8") as f:
            safe = portable(obj, [s["id"] for s in obj["sources"]], a.fps, a.start, a.stretch)
            json.dump(safe, f, ensure_ascii=False, indent=2)
    return obj


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    cli = options()
    try:
        args = cli.parse_args()
        result = run(args)
        print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else as_text(result))
    except (OSError, ValueError, KeyError, TypeError, IndexError, AttributeError,
            ZeroDivisionError, OverflowError, RecursionError) as exc:
        cli.error(str(exc))
