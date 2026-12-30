"""Plain local decisions. No indexer or network is involved."""
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import uuid

from discovery import plain, public_link
from find import words

SKILL = Path(__file__).resolve().parents[1]
KINDS = ("observation", "trial", "keep", "avoid")
TEXT = ("project", "topic", "source", "credit", "marker", "note")


def private_path(p):
    file = p.expanduser()
    if file.is_symlink():
        raise ValueError("Choose a regular file outside the shared kit.")
    file = file.resolve()
    pkg = SKILL.parent.parent
    if file.is_relative_to(SKILL) or ((pkg / "index.html").is_file() and file.is_relative_to(pkg)):
        raise ValueError("Store personal files outside this distribution.")
    return file


def history(book):
    p = private_path(book)
    if p.suffix.lower() != ".jsonl":
        raise ValueError("Use a separate .jsonl notebook.")
    if not p.exists():
        return []
    if not p.is_file() or p.stat().st_size > 8_000_000:
        raise ValueError("Check the notebook path or start another volume.")
    items = []
    seen = {}
    for line in p.read_text("utf-8-sig").splitlines():
        row = json.loads(line)
        if (not isinstance(row, dict) or row.get("kind") not in KINDS
                or not re.fullmatch("[a-f0-9]{12}", row.get("id", ""))
                or row["id"] in seen or any(not isinstance(row.get(k), str) for k in TEXT)):
            raise ValueError("Invalid notebook row. Keep the original and review a copy.")
        if row.get("page") and public_link(row["page"]) != row["page"]:
            raise ValueError("A source link is malformed.")
        if row.get("replaces") and seen.get(row["replaces"]) != row["project"]:
            raise ValueError("Replacement needs an earlier entry in the same project.")
        seen[row["id"]] = row["project"]
        items.append(row)
    return items


def remember(args):
    p = private_path(args.book)
    rows = history(p)
    values = {}
    for k in TEXT:
        s = getattr(args, k)
        if len(s) > (820 if k == "note" else 172):
            raise ValueError(f"Shorten the {k} field.")
        values[k] = plain(s, 820)
    if not all(values[k] for k in ("project", "topic", "note")):
        raise ValueError("Give the project, topic and a short note.")
    if args.kind == "observation" and not (values["source"] and values["marker"]):
        raise ValueError("An observation needs a source and a frame or time.")
    if args.kind in ("keep", "avoid") and not args.confirmed:
        raise ValueError("Use --confirmed only for a choice the creator actually made.")
    if args.replaces:
        replaced = {r.get("replaces") for r in rows}
        if args.replaces in replaced or not any(r["id"] == args.replaces and
                r["project"] == values["project"] for r in rows):
            raise ValueError("Choose a current ID from this project.")
    link = public_link(args.page)
    if args.page and (not link or not values["credit"]):
        raise ValueError("External links need an HTTPS source page and a credit.")
    item = dict(id=uuid.uuid4().hex[:12], date=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                kind=args.kind, page=link, replaces=args.replaces, **values)
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.is_file() and p.stat().st_size:
        with p.open("rb") as previous:
            previous.seek(-1, 2)
            if previous.read(1) not in (b"\r", b"\n"):
                raise ValueError("Notebook has an unfinished last line.")
    with p.open("a", encoding="utf8", newline="\n") as out:
        out.write(json.dumps(item, ensure_ascii=False) + "\n")
    return item


def recall(args):
    rows = history(args.book)
    replaced = {r.get("replaces") for r in rows}
    out = []
    terms = words(args.query)
    for row in reversed(rows):
        if row["project"] != args.project or (row["id"] in replaced and not args.history):
            continue
        if args.kind and row["kind"] != args.kind:
            continue
        if args.decisions and row["kind"] not in ("keep", "avoid"):
            continue
        if terms and not terms & words(" ".join(row[k] for k in TEXT if k != "project")):
            continue
        out.append(row)
        if len(out) == args.limit:
            break
    return out
