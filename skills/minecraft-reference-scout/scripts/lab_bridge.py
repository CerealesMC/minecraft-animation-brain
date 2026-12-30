"""Read the optional offline lab's local files. Never execute text or write back."""
from __future__ import annotations

import json
import math
from datetime import date
from fractions import Fraction

from discovery import plain
from find import words
from memory import private_path

RATES = (24, 25, 30, 48, 50, 60, 120)


def read_export(path, kind):
    file = private_path(path)
    if file.suffix.lower() != ".json" or not file.is_file() or file.stat().st_size > 2_000_000:
        raise ValueError("Choose a lab JSON smaller than 2 MB.")
    obj = json.loads(file.read_text("utf-8-sig"))
    if (not isinstance(obj, dict) or obj.get("type") != "shot-" + kind
            or type(obj.get("version")) is not int or obj["version"] != 1):
        raise ValueError("Expected a lab " + kind + " in version 1.")
    return obj


def trial_values(row, directions):
    if not isinstance(row, dict):
        raise ValueError("Expected a trial object.")
    pair, rate, start, scale = (row.get(k) for k in ("pair", "fps", "start", "scale"))
    if (not isinstance(pair, list) or len(pair) != 2 or pair[0] == pair[1]
            or any(type(k) is not str or k not in directions for k in pair)
            or type(rate) is not int or rate not in RATES
            or type(start) is not int or not 1 <= start <= 1_000_000
            or type(scale) not in (int, float) or not 0.1 <= scale <= 8):
        raise ValueError("Check the two board IDs, fps, start and stretch.")
    return pair, Fraction(rate), start, Fraction(str(scale))


def portable(study, pair, rate, start, stretch):
    if rate not in RATES or not all(q["library"] in ("built-in", "reference") for q in study["sources"]):
        return study
    # Do not flatten fractional rates or a stretch at a rounding boundary.
    scale = float(stretch)
    if Fraction(str(scale)) != stretch:
        return study
    return dict(study, type="shot-trial", version=1, pair=pair, fps=int(rate),
                start=start, scale=scale, frames=[q["frame"] for q in study["timeline"]])


def recall_lab(args, directions):
    rows = read_export(args.book, "notebook").get("entries")
    if not isinstance(rows, list) or len(rows) > 300:
        raise ValueError("Invalid lab notebook.")
    terms = words(args.query)
    found = []
    for row in rows:  # Lab files list the newest additions first.
        pair, fps, start, scale = trial_values(row, directions)
        for key, size in (("project", 60), ("date", 10), ("why", 500)):
            val = row.get(key)
            if not isinstance(val, str) or not val.strip() or len(val) > size:
                raise ValueError("Check the project, date and note.")
        day = date.fromisoformat(row["date"])
        kind = row.get("verdict")
        if kind not in ("trial", "keep", "avoid"):
            raise ValueError("Check the decision on each row.")
        if row["project"] != args.project or (args.kind and kind != args.kind):
            continue
        if args.decisions and kind == "trial":
            continue
        offsets = directions[pair[1]]["offsets"]
        markers = [start + math.floor(Fraction(n, directions[pair[1]].get("clock",30)) * fps * scale + Fraction(1, 2)) for n in offsets]
        if not markers[0] < markers[1] < markers[2]:
            raise ValueError("These frames overlap.")
        note = plain(row["why"], 500)
        if terms and not terms & words(note + " " + " ".join(pair)):
            continue
        found.append(dict(project=plain(row["project"]), date=day.isoformat(), kind=kind,
                          note=note, pair=pair, fps=int(fps), frames=markers, origin="lab"))
        if len(found) >= args.limit:
            break
    return found
