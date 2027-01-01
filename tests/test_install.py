"""Verify safe installation and package contents in scratch projects."""
import hashlib
import json
from pathlib import Path
import subprocess as sp
import sys
import tempfile
import unittest
from zipfile import ZipFile

from test_scout import S, ROOT

NAME = "minecraft-reference-scout"


class Installer(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.temp = Path(temp.name)
        self.files = json.loads((ROOT / "skill-files.json").read_text("utf8"))

    def install(self, *args, bad=False):
        result = sp.run([sys.executable, "-B", ROOT / "install.py", *args], capture_output=True, timeout=30)
        self.assertEqual(result.returncode, 2 if bad else 0, result.stderr)

    def test_both(self):
        opts = ["--target", "both", "--project", self.temp]
        self.install(*opts, "--dry-run")
        self.assertEqual(list(self.temp.iterdir()), [])
        self.install(*opts)
        for name in [".agents", ".claude"]:
            skill = self.temp / name / "skills" / NAME
            actual = {f.relative_to(skill).as_posix() for f in skill.rglob("*") if f.is_file()}
            expected = {f for f in self.files if name == ".agents" or not f.startswith("agents/")}
            self.assertEqual(expected, actual)
            r = sp.run([sys.executable, "-B", skill / "scripts/scout.py", "check", "--json"],
                       capture_output=True, check=True, timeout=25)
            self.assertEqual(json.loads(r.stdout)["boards"], 28)
        note = self.temp / ".agents" / "skills" / NAME / "SKILL.md"
        note.write_text("Local changes", "utf8")
        self.install(*opts)
        self.assertEqual(note.read_text("utf8"), "Local changes")

    def test_zip(self):
        self.install("--zip-dir", self.temp)
        p = self.temp / (NAME + ".zip")
        with ZipFile(p) as archive:
            expected = {NAME + "/" + f: h for f, h in self.files.items() if not f.startswith("agents/")}
            self.assertEqual(set(expected), set(archive.namelist()))
            for path, digest in expected.items():
                self.assertEqual(hashlib.sha256(archive.read(path)).hexdigest(), digest)
        self.install("--zip-dir", self.temp, bad=True)

    def test_assets(self):
        for path in self.files:
            self.assertIn(Path(path).suffix, {".md", ".py", ".json", ".jpg", ".png", ".yaml"})
        boards = [p for p in self.files if p.startswith("assets/boards/") and p.endswith(".jpg")]
        self.assertEqual(len(boards), 28)
        images = {p for p in self.files if p.endswith((".jpg",".png")) and p not in boards}
        studies = json.loads((S.parent / "assets/studies/catalog.json").read_text("utf8"))
        self.assertEqual(images, {"assets/" + p for p in studies["hashes"]})
        self.assertEqual(len(images), 789)
        for f in self.files:
            raw = (S.parent / f).read_bytes()
            if not f.endswith((".jpg",".png")):
                raw = raw.replace(b"\r\n", b"\n")
            self.assertEqual(hashlib.sha256(raw).hexdigest(), self.files[f])

    def test_project_argument(self):
        self.install("--project", self.temp / "missing", bad=True)
        self.install("--project", self.temp, "--zip-dir", self.temp, bad=True)


if __name__ == "__main__":
    unittest.main()
