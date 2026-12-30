"""Read the credited still library locally. Keep named studies separate from personal boards."""
from __future__ import annotations

from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re

from find import words, GROUPS

ASSETS = Path(__file__).resolve().parents[1] / "assets"
CATALOG = ASSETS / "studies/catalog.json"
FORM = r"studies/(boards|beats|fng|tests|overview|practice)/[A-Za-z0-9-]+\.(?:jpg|png)"
SOURCE = (r"https://(?:www\.youtube\.com/watch\?v=[-a-zA-Z0-9_]{11}(?:&t=\d+s)?"
          r"|x\.com/[a-zA-Z0-9_]+/status/\d{15,21})")
KINDS = {"studio": "studios", "subject": "subjects", "pair": "pairs", "practice": "practice"}
ALIASES = [set(row.split()) for row in GROUPS] + [
    {"arms", "arm", "elbow", "bras", "coude", "forearm"},
    {"tool", "pickaxe", "pioche", "outil"}, {"rain", "pluie"}, {"snow", "neige", "flocons"},
    {"boat", "barque", "bateau", "boatman", "rowing", "rame"},
    {"arrow", "fleche", "projectile"}, {"dragon", "dragons"}, {"sprint", "course", "running", "run"},
    {"dinosaurs", "dinosaures", "dinosaur", "dinosaure", "dino"}, {"jump", "saut", "saute"},
    {"bridge", "pont"}, {"lave", "lava"}, {"train", "couloir", "corridor"},
    {"gem", "rune", "cristal", "crystal"}, {"crowd", "foule", "collectif"},
    {"eyelids", "blink", "clignement", "cligne", "paupiere", "paupieres"},
    {"blast", "explosions", "explosion", "debris"}, {"orbit", "orbite", "orbital"},
    {"fng", "atmos"}, {"eclairer", "eclairage", "lighting", "lumiere", "light"},
]


def canonical(code):
    code = code.strip().lower()
    return "ref-" + code if re.fullmatch("[a-z][0-9]+", code) else code


@lru_cache(maxsize=1)
def records():
    data = json.loads(CATALOG.read_text("utf8"))
    if data["schema"] != 1:
        raise ValueError("Unknown studies schema.")
    films = {"ref-" + r["key"].lower(): r for r in data["films"]}
    focuses = {r["key"]: r for r in data["focus"]}
    index = {**focuses, **films}
    if len(index) != len(data["focus"]) + len(data["films"]):
        raise ValueError("Duplicate reference.")
    return data, index


def parent(row):
    if "ref" not in row:
        return row
    return records()[1][canonical(row["ref"])]


def pictures(row):
    if "ref" in row:
        yield from row["views"]
        yield row["first"]
        if "test" in row:
            yield row["test"]["base"]
            yield from row["test"]["without"].values()
    else:
        yield row["board"]
        for name in ("strip", "overview"):
            if name in row:
                yield row[name]


def verify_picture(name):
    data, _ = records()
    if not re.fullmatch(FORM, name) or name not in data["hashes"]:
        raise ValueError("Unexpected still name.")
    p = ASSETS / name
    if p.is_symlink() or not p.resolve().is_relative_to(ASSETS.resolve()) or not p.is_file():
        raise ValueError("Missing still " + name)
    if hashlib.sha256(p.read_bytes()).hexdigest() != data["hashes"][name]:
        raise ValueError("Changed still " + name)
    return name


def spec(row):
    return row if "ref" in row else records()[0]["topics"][row["tags"][0]]


def direction(row):
    marks = row["marks"]
    return dict(clock=24 if "ref" in row else 1000, offsets=[k - marks[0] for k in marks],
                partner=spec(row)["partner"])


def directions(base):
    return {**base, **{k: direction(r) for k, r in records()[1].items()}}


def study(key, lang, detail=True, *, verify=True):
    key = canonical(key)
    row = records()[1].get(key)
    if row is None:
        raise ValueError("Unknown study ID " + key)
    if verify:
        for name in pictures(row):
            verify_picture(name)
    source, how = parent(row), spec(row)
    focus = "ref" in row
    stages = row["marks"]
    fr = lang == "fr"
    if focus:
        fields = row[lang]
        title = fields["title"]
        why = fields["observed"]
        labels = fields["labels"]
        frame, rhythm, check = (fields[k] for k in ("frame", "rhythm", "check"))
    else:
        title, why = row["tag"], row["obs"]
        labels = ["Début", "Repère", "Fin"] if fr else ["Early", "Middle", "Late"]
        frame = row["test"] if fr else how["frame"]
        rhythm = ("Teste les deux intervalles à ton échelle. Repère les coupes avant de poser les clés."
                  if fr else how["rhythm"])
        check = ("Revois la cause et la conséquence à taille de diffusion. Le geste reste-t-il lisible ?"
                 if fr else how["check"])
    clock = 24 if focus else 1000
    item = dict(id=key, title=title, topic=how["topic"], source=source["name"],
                credit=source.get("credit", source["channel"]), channel=source["channel"],
                url=row["url"], frames=stages if focus else None,
                seconds=[round(n / clock, 6) for n in stages], landmark=labels,
                board=row["views"] if focus else row["board"], library="reference",
                observed=why, check=check)
    if detail:
        item.update(trial=frame if focus else row["test"], suggested_framing=frame, suggested_rhythm=rhythm,
                    skill=how["skill"], partner=how["partner"])
        if focus:
            item.update(basis="24 fps, zero-based source ticks", first_pass=row["first"],
                        survey=canonical(row["ref"]))
            if "test" in row:
                item.update(isolation_test=row["test"])
        else:
            item.update(basis="spaced stills in seconds, may cross edits", tags=row["tags"],
                        visual_class=source["ty"], note_language="fr")
            if "beats" in row:
                item.update(strip=row["strip"], beats=[[ms / 1000, t] for ms, t in row["beats"]])
            if "overview" in row:
                item.update(overview=row["overview"])
    return item


def expansions(query):
    return {t: set().union(*(g for g in ALIASES if t in g)) - {t} for t in words(query)}


def score(terms, main, related, body):
    high, mid, low = words(main), words(related), words(body)
    value, hits = 0, 0
    for word, others in terms.items():
        v = (9 if word in high else 6 if word in mid else 4 if word in low
             else 5 if others & high else 3 if others & mid else 1 if others & low else 0)
        value += v
        hits += int(v > 0)
    return (hits, value)


def studio_terms(film):
    name = film["channel"]
    if name == "Minecraft":
        name += " mojang"
    return name + " " + film.get("credit", "")


def search(query, studio, topic, only3d, limit, lang):
    data, index = records()
    terms, exact, requested = expansions(query), canonical(query), words(studio)
    if not (terms or requested or topic or only3d):
        raise ValueError("Name a creator, subject or visible action.")
    matches = []
    for k, row in index.items():
        film, how = parent(row), spec(row)
        focus = "ref" in row
        names = studio_terms(film)
        if (requested and not requested <= words(names)) or (only3d and film["ty"] != "3D"):
            continue
        if topic and topic not in [how["topic"], *([] if focus else row["tags"])]:
            continue
        if exact in index and k != exact:
            continue
        if focus:
            high = row["en"]["title"] + " " + row["fr"]["title"]
            tags = row["words"] + " " + row["topic"]
            text = row["en"]["observed"] + " " + row["fr"]["observed"]
        else:
            high = row["tag"]
            tags = " ".join(row["tags"] + [data["topics"][tag]["en"] for tag in row["tags"]])
            text = row["obs"] + " " + row["test"] + " " + how["words"]
        count, weight = score(terms, high + " " + names, tags + " " + film["name"], text)
        if not count and terms and k != exact:
            continue
        matches.append(((int(k == exact), count, weight, int(focus)), k))
    matches.sort(key=lambda t: t[0], reverse=True)
    if exact not in index and terms and matches:
        # Never silently substitute a different artist when a query contains one.
        named = {w for w in terms if w in {"fng","atmos","mojang","kaz","816kaz","beinbian","redopera",
                                             "froxal","motionairy","borqueh","virshnikov"}}
        if named:
            matches = [item for item in matches if named <= words(studio_terms(parent(index[item[1]])))]
    if not matches:
        return {"matches": [], "suggestion": "Try a creator, a source ID or one visible action."}
    chosen = [study(k, lang, False) for _, k in matches[:limit]]
    top = chosen[0]["id"]
    return dict(matches=chosen, contrast=spec(index[top])["partner"], contrast_role="timing suggestion")


def guide(kind, query, limit):
    data, index = records()
    terms = expansions(query)
    ranked = []
    for row in data[KINDS[kind]]:
        label = row.get("name", row.get("title", ""))
        name = row.get("id", str(row.get("n", "")))
        main = " ".join([name, label, *row["refs"]])
        tags = " ".join(row.get(k, "") for k in ("alias", "focus", "label"))
        text = " ".join(row.get(k, "") for k in ("see", "model", "place", "play", "idea", "check"))
        count, value = score(terms, main, tags, text)
        if count or not query or name == query:
            ranked.append(((bool(name and name == query.strip().lower()), count, value),row))
    results = []
    for _, row in sorted(ranked, key=lambda p: p[0], reverse=True)[:limit]:
        if "views" in row:
            for item in row["views"].values():
                verify_picture(item)
        result = {k:v for k,v in row.items() if k != "alias"}
        result["sources"] = {k:index[canonical(k)]["url"] for k in row["refs"]}
        results.append(result)
    return results


def audit(base):
    data, index = records()
    if set(index).intersection(base):
        raise ValueError("Reference shadows an original board.")
    used = set()
    for key, row in index.items():
        plan = direction(row)
        x,y,z = plan["offsets"]
        if x != 0 or not x < y < z or plan["partner"] not in base:
            raise ValueError("Check marks for " + key)
        if not re.fullmatch(SOURCE,row["url"]):
            raise ValueError("Unexpected source for " + key)
        for lang in ("en", "fr"):
            study(key,lang,verify=False)
        used.update(pictures(row))
    for key in KINDS.values():
        for row in data[key]:
            for k in row["refs"]:
                if canonical(k) not in index:
                    raise ValueError("Unknown source " + k)
    for row in data["practice"]:
        used.update(row["views"].values())
    if used != set(data["hashes"]):
        raise ValueError("Missing or unused study files.")
    for item in sorted(used):
        verify_picture(item)
    return dict(status="OK", sources=len(data["films"]), focus=len(data["focus"]), stills=len(used),
                strips=sum("strip" in r for r in data["films"]), studios=len(data["studios"]),
                subjects=len(data["subjects"]), pairs=len(data["pairs"]), practice=len(data["practice"]))
