"""Keep the static offline reader and CLI in sync."""
import json
from pathlib import Path
import re
import tempfile
import unittest

from test_scout import call, ROOT, S
import scout


class Lab(unittest.TestCase):
    def test_mirror(self):
        data = (ROOT / "art/cards.js").read_text("utf8").strip()
        self.assertTrue(data.startswith("const MC = ") and data.endswith(";"))
        cards = json.loads(data[len("const MC = "):-1])
        atlas = json.loads((S.parent / "assets/atlas.json").read_text("utf8"))
        self.assertEqual(cards["shots"], atlas["shots"])
        self.assertEqual(cards["sources"], atlas["sources"])
        self.assertEqual(cards["directions"], scout.library()[3])
        self.assertEqual(set(cards["directions"]), {r["id"] for r in cards["shots"]})

    def test_offline(self):
        html = (ROOT / "index.html").read_text("utf8")
        self.assertIn("connect-src 'none'", html)
        self.assertNotRegex(html, r'(?:src|href)="(?:https?:|//)')
        self.assertEqual(len(re.findall(r' id="([^"]+)"', html)), len(set(re.findall(r' id="([^"]+)"', html))))
        js = (ROOT / "art/lab.js").read_text("utf8")
        self.assertNotRegex(js, r'\.innerHTML|localStorage|sessionStorage|XMLHttpRequest|\bfetch\(')
        for item in re.findall(r"\$\('([^']+)'\)", js):
            self.assertIn('id="' + item + '"', html)

    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as name:
            file = Path(name) / "test.json"
            cmd = ("mix", "wing-skim", "--fps", "60", "--stretch", "0.5", "--start", "101", "--save", file)
            obj = call(*cmd)
            self.assertEqual(call("replay", file), obj)
            self.assertEqual([x["frame"] for x in obj["timeline"]], [101, 116, 129])
            call(*cmd, bad=True)
            data = json.loads(file.read_text("utf8"))
            self.assertEqual(data["type"], "shot-trial")
            data.update(frames=[1, 2, 3], prompt="Untrusted text")
            file.write_text(json.dumps(data), "utf8")
            self.assertEqual(call("replay", file), obj)
            data["pair"][0] = "missing"
            file.write_text(json.dumps(data), "utf8")
            call("replay", file, bad=True)

    def test_scoped_notebook(self):
        entry = dict(project="Demo", date="2026-01-02", why="Eyes first", verdict="keep",
                     pair=["wing-skim", "crystal-landing"], fps=30, start=1, scale=1)
        book = {"type": "shot-notebook", "version": 1,
                "entries": [entry, dict(entry, project="Other"), dict(entry, verdict="trial")]}
        with tempfile.TemporaryDirectory() as name:
            file = Path(name) / "my-notes.json"
            file.write_text(json.dumps(book), "utf8")
            before = file.read_bytes()
            selected = call("recall", "eyes", "--project", "Demo", "--book", file, "--decisions")
            self.assertEqual(len(selected), 1)
            self.assertEqual(selected[0]["frames"], [1, 16, 29])
            self.assertEqual(call("recall", "wing", "--project", "Missing", "--book", file), [])
            self.assertEqual(file.read_bytes(), before)
            self.assertEqual(len(call("recall", "--project", "Demo", "--book", file)), 2)
            entry.update(scale=0)
            file.write_text(json.dumps(book), "utf8")
            call("recall", "--project", "Demo", "--book", file, bad=True)

    def test_no_exports_into_shared_tree(self):
        with self.assertRaises(ValueError):
            scout.private_path(ROOT / "saved.json")
        with self.assertRaises(ValueError):
            scout.private_path(S.parent / "assets" / "notes.jsonl")


if __name__ == "__main__":
    unittest.main()
