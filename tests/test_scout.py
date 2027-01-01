"""Offline tests for the bundled boards, exercise timing and private notes."""
from fractions import Fraction
import json
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "skills" / "minecraft-reference-scout" / "scripts"
sys.path.insert(0, str(S))
import discovery
import scout


def call(*args, bad=False):
    result = sp.run([sys.executable, "-B", S / "scout.py", *args, "--json"],
                    capture_output=True, env=dict(os.environ, PYTHONUTF8="1"), timeout=25)
    assert (result.returncode == 2 if bad else result.returncode == 0), result.stderr[-540:]
    assert b"Traceback" not in result.stderr
    return None if bad else json.loads(result.stdout)


class ReferenceScout(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = scout.library()

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.dir = Path(temp.name)
        self.addCleanup(temp.cleanup)

    def test_index(self):
        self.assertEqual(call("check"), {"boards": 28, "exercises": 28, "status": "OK"})
        self.assertEqual(len(self.data[1]), 5)
        for key, item in self.data[3].items():
            self.assertNotEqual(key, item["partner"])
            for lang in ("en", "fr"):
                card = scout.study(self.data, key, lang)
                self.assertEqual(len(card["landmark"]), 3)
                self.assertTrue(card["observed"] and item[lang]["check"])
                self.assertEqual(len(scout.mix(self.data, key, lang=lang)["sources"]), 2)

    def test_find(self):
        result = call("find", "vol au ras de l’eau", "--lang", "fr", "--limit", "1")
        self.assertEqual(result["matches"][0]["id"], "wing-skim")
        self.assertEqual(result["contrast"], "crystal-landing")
        self.assertIn("canal", result["matches"][0]["observed"])
        self.assertEqual(call("find", "flèche contre épée")["matches"][0]["id"], "blade-contact")
        self.assertEqual(call("find", "noSuchGesture")["matches"], [])
        self.assertEqual(call("show", "blade-contact")["frames"], [264, 265, 268])

    def test_staggered_gaze_and_stride(self):
        for query, name in (("regard louche", "soft-glance"), ("caneton imitation", "duck-echo")):
            match = call("find", query, "--lang", "fr", "--limit", "1")["matches"][0]
            self.assertEqual(match["id"], name)
        for fps, expected in (("30", [1, 7, 13]), ("60", [1, 12, 24])):
            trial = call("mix", "soft-glance", "sole-roll", "--fps", fps, "--start", "1")
            self.assertEqual([m["frame"] for m in trial["timeline"]], expected)
            self.assertEqual(trial["status"], "trial")

    def test_flight_and_loop(self):
        r = call("mix", "wing-skim", "crystal-landing", "--lang", "fr")
        self.assertEqual([x["frame"] for x in r["timeline"]], [1, 16, 29])
        self.assertEqual(r["delay_frames"], 13)
        p = scout.mix(self.data, "wing-skim", "forge-loop", fps=Fraction(60), start=40)
        self.assertEqual(p["timing_wrap"], 180)
        self.assertEqual([x["frame"] for x in p["timeline"]], [40, 58, 66])
        t = call("mix", "wing-skim", "--fps", "30000/1001")
        self.assertEqual(t["fps"], "30000/1001")

    def test_half_frames(self):
        for scale in ("1", "3/2", "1/10"):
            obj = call("mix", "wing-skim", "--stretch", scale)
            self.assertEqual(obj["timeline"][1]["frame"], {"1": 16, "3/2": 24, "1/10": 3}[scale])
        call("mix", "wing-skim", "--fps", "1", "--stretch", "0.1", bad=True)
        call("mix", "wing-skim", "wing-skim", bad=True)
        call("mix", "unknown", bad=True)

    def test_source_and_consent(self):
        book = self.dir / "book.jsonl"
        def entry(kind, *extra, bad=False):
            return call("note", "Watch the low wing.", "--topic", "camera", "--project", "River",
                        "--book", book, "--kind", kind, *extra, bad=bad)
        entry("observation", bad=True)
        entry("keep", bad=True)
        entry("avoid", bad=True)
        self.assertFalse(book.exists())
        row = entry("observation", "--source", "my clip", "--marker", "00:02.880")
        self.assertEqual(row["marker"], "00:02.880")
        entry("trial", "--page", "https://example.org/clip", bad=True)
        row = entry("trial", "--page", "https://example.org/clip?track=a#b", "--credit", "Author")
        self.assertEqual(row["page"], "https://example.org/clip")
        entry("trial", "--page", "file:///example", "--credit", "Author", bad=True)

    def test_project_history(self):
        book = self.dir / "book.jsonl"
        common = ("--project", "River", "--book", book)
        initial = call("note", "Test the wing.", "--kind", "trial", "--topic", "eyes", *common)
        arg = ("--topic", "eyes", "--kind", "keep", "--confirmed", "--replaces", initial["id"])
        call("note", "Keep this wing.", "--project", "Other", "--book", book, *arg, bad=True)
        new = call("note", "Keep this wing.", *common, *arg)
        call("note", "Repeat.", *common, *arg, bad=True)
        self.assertEqual(call("recall", "wing", *common), [new])
        self.assertEqual(call("recall", "--history", *common), [new, initial])
        self.assertEqual(call("recall", "--decisions", *common), [new])
        self.assertEqual(call("recall", "--project", "Other", "--book", book), [])
        with book.open("ab") as f:
            f.write(b"{")
        before = book.read_bytes()
        call("note", "Nothing.", "--kind", "trial", "--topic", "eyes", *common, bad=True)
        self.assertEqual(book.read_bytes(), before)

    def test_private_clip(self):
        if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
            self.skipTest("Install FFmpeg to test personal clip extraction.")
        clip = self.dir / "personalclip.mkv"
        sp.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=192x108:r=24:d=1",
                "-c:v", "ffv1", clip], check=True, timeout=30)
        out = self.dir / "my-boards"
        def extract(k, dst, *args):
            return sp.run([sys.executable, "-B", S / "build_board.py", clip, "--out", dst, "--id", k,
                           "--title", "My local trial", "--tags", "qshape", "--frames", "1", "7", "19", *args],
                          capture_output=True, timeout=35)
        self.assertNotEqual(extract("test-a", ROOT / "personal").returncode, 0)
        first = extract("test-a", out)
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertNotEqual(extract("test-a", out, "--append").returncode, 0)
        self.assertEqual(extract("test-b", out, "--append").returncode, 0)
        manifest = out / "atlas.json"
        self.assertNotIn(clip.name, manifest.read_text("utf8"))
        args = ("--atlas", manifest)
        self.assertEqual(call("check", *args)["boards"], 30)
        self.assertEqual(call("find", "qshape", *args)["matches"][0]["library"], "personal")
        m = call("mix", "wing-skim", "test-b", "--fps", "24", *args)
        self.assertEqual([c["frame"] for c in m["timeline"]], [1, 7, 19])
        with (out / "boards" / "test-a.jpg").open("ab") as f:
            f.write(b"extra")
        call("check", *args, bad=True)

    def test_links_are_explicit(self):
        with patch.object(discovery, "build_opener", side_effect=AssertionError()):
            r = discovery.links("low flight")
            self.assertEqual(len(r), 3)
            self.assertIn("low+flight", r["motion"])
            for term in ("./project", "https://example.org", "@someone", "a" * 140, "token", "x"):
                with self.assertRaises(ValueError):
                    discovery.safe_query(term)
            with patch.dict(os.environ, {"YOUTUBE_API_KEY": ""}):
                with self.assertRaises(ValueError):
                    discovery.fetch("youtube", "low flight", 2)

    def test_metadata_only(self):
        a = dict(nsfw=False, name="<i>Example</i>", url="https://example.org/p?share=q",
                 channel={"displayName": "Author"})
        matches = discovery.normalize("peertube", {"data": [a, a, dict(a, nsfw=True), None]}, 3)
        self.assertEqual(matches, [dict(source="peertube", title="Example", uploader="Author",
                                        page="https://example.org/p", status="unreviewed", medium="video")])
        img = {"title": "Sky", "creator": "Artist", "foreign_landing_url": "https://example.org/img"}
        row = discovery.normalize("openverse", {"results": [dict(img, mature=True), img]}, 3)
        self.assertEqual([s["medium"] for s in row], ["still"])
        hit = {"id": {"videoId": "ExampleOnly"}, "snippet": {"title": "Court", "channelTitle": "Studio"}}
        y = discovery.normalize("youtube", {"items": [hit]}, 2)
        self.assertEqual(y[0]["status"], "unreviewed")
        self.assertEqual(y[0]["uploader"], "Studio")
        for value in ("http://example.org", "https://u@example.org", "https://127.0.0.1/a", "//example.org"):
            self.assertFalse(discovery.public_link(value))

    def test_no_forwarding(self):
        from urllib.error import URLError
        with patch.dict(os.environ, {"YOUTUBE_API_KEY": "sample-only"}), patch.object(discovery, "build_opener") as op:
            op.return_value.open.side_effect = URLError("Unavailable")
            with self.assertRaisesRegex(ValueError, "could not be read"):
                discovery.fetch("youtube", "flight", 2)
            request = op.return_value.open.call_args.args[0]
            self.assertNotIn("sample-only", request.full_url)
            self.assertEqual(op.return_value.open.call_count, 1)
            self.assertIsNone(op.call_args.args[0].redirect_request(None, None, 302, "", {}, "https://example.org"))


if __name__ == "__main__":
    unittest.main()
