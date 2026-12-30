"""Credit, privacy, offline access and source-clock checks for the still library."""
from fractions import Fraction
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

from test_scout import ROOT, S, call, scout
import references as refs


class StillLibrary(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog, cls.index = refs.records()
        cls.lab = scout.library()

    def test_integrity_and_local_mirror(self):
        self.assertEqual(call("check", "--references"),
                         dict(status="OK", sources=617, focus=22, stills=789, strips=44, studios=40,
                              subjects=14, pairs=46, practice=4))
        script = (ROOT / "art/catalog.js").read_text("utf8").strip()
        prefix = '"use strict";\nconst Studies = '
        self.assertTrue(script.startswith(prefix) and script.endswith(";"))
        self.assertEqual(json.loads(script[len(prefix):-1]), self.catalog)
        self.assertEqual(set(self.catalog["hashes"]), {p.relative_to(refs.ASSETS).as_posix()
                         for p in refs.CATALOG.parent.rglob("*") if p.is_file() and p != refs.CATALOG})
        for name in ("../outside.jpg", "studies/../outside.jpg", "studies/fng/nothing.png", "studies/foo.txt"):
            with self.assertRaises(ValueError):
                refs.verify_picture(name)

    def test_static_rasters(self):
        for rel in self.catalog["hashes"]:
            raw = (refs.ASSETS / rel).read_bytes()
            if rel.endswith(".jpg"):
                self.assertTrue(raw.startswith(b"\xff\xd8") and raw.endswith(b"\xff\xd9"))
                self.assertNotIn(b"Exif\0\0", raw)
                self.assertNotIn(b"http://ns.adobe.com/", raw)
                continue
            self.assertTrue(rel.endswith(".png") and raw[:8] == b"\x89PNG\r\n\x1a\n")
            offset = 8
            while offset < len(raw):
                n = int.from_bytes(raw[offset:offset+4],"big")
                self.assertIn(raw[offset+4:offset+8], (b'IHDR',b'sRGB',b'gAMA',b'cHRM',b'PLTE',
                                                       b'tRNS',b'IDAT',b'IEND'))
                offset += n+12
            self.assertEqual(offset, len(raw))

    def test_publication_fields(self):
        for row in self.catalog["films"]:
            self.assertLessEqual(set(row), set("key name channel ty tag tags obs test url credit marks board "
                                                "beats strip overview".split()))
            self.assertTrue(row["channel"] and row["name"] and row["test"] and row["obs"])
            if "beats" in row:
                times = [k for k,_ in row["beats"]]
                self.assertEqual(sorted(set(times)),times)
            self.assertIn(row["tags"][0], self.catalog["topics"])
        for row in self.catalog["focus"]:
            self.assertLessEqual(set(row), set("key ref marks views first url topic partner skill words "
                                                "en fr test".split()))
            self.assertEqual(len(row["views"]),3)
            if "test" in row:
                self.assertIn(row["test"]["tick"],row["marks"])
            self.assertIn(row["ref"], ["F1","F3"])
            for lang in ("en","fr"):
                self.assertEqual(len(row[lang]["labels"]),3)
        self.assertNotRegex(refs.CATALOG.read_text("utf8"),
            r'(?i)(?:file:|(?<![a-z])[a-z]:[\\/]{2}(?!/)|\.(?:blend\d*|miproject|aep|mp4|mov|webm|zip|wav|psd)\b)')

    def test_creator_and_subject(self):
        self.assertEqual(call("refs","FNG lumière rune")["matches"][0]["id"],"fng-l1")
        self.assertEqual(call("refs","Mojang","--3d")["matches"][0]["channel"],"Minecraft")
        self.assertEqual(call("refs","KAZ mangrove","--limit","1")["matches"][0]["id"],"ref-y6")
        self.assertEqual(call("refs","FNG","--studio","KAZ")["matches"],[])
        self.assertTrue(all(q["channel"]=="KAZ" for q in
                            call("refs","--studio","KAZ","--limit","8")["matches"]))
        self.assertEqual(call("show","F1")["id"],"ref-f1")
        self.assertIn("strip", call("show","M3"))
        self.assertIn("isolation_test",call("show","FNG-L1"))
        self.assertEqual(call("guide","studio","fng")[0]["id"],"atmos")
        self.assertEqual(call("guide","subject","pnj")[0]["id"],"pnj")
        self.assertEqual(len(call("guide","practice","161")[0]["views"]),6)
        self.assertTrue(call("guide","pair","M12")[0]["sources"])
        call("show","../../",bad=True)

    def test_actual_source_clocks(self):
        m = call("mix","blade-contact","fng-a3","--fps","30","--start","152")
        self.assertEqual([n["frame"] for n in m["timeline"]],[152,156,165])
        self.assertEqual(m["sources"][1]["frames"],[1154,1157,1164])
        self.assertIn("url",m["sources"][1])
        for key,row in self.index.items():
            how = refs.direction(row)
            t0,t1,t2 = row["marks"]
            unit = 24 if "ref" in row else 1000
            self.assertEqual(how["clock"],unit)
            self.assertEqual(how["offsets"],[0,t1-t0,t2-t0])
            self.assertEqual(scout.beats({},how,Fraction(60),1,Fraction(1)),
                             [1 + (2*(j-t0)*60+unit)//(2*unit) for j in row["marks"]])
            self.assertNotEqual(how["partner"],key)
        call("mix","ref-f1","fng-a3","--fps","1",bad=True)

    def test_book_and_replay(self):
        with TemporaryDirectory() as tmp:
            trial=Path(tmp)/"trial.json"
            book=Path(tmp)/"book.json"
            shot=call("mix","Y6","fng-l1","--fps","60","--start","2","--save",trial)
            self.assertEqual(call("replay",trial),shot)
            row=dict(pair=["ref-y6","fng-l1"],project="New",fps=60,start=2,scale=1.0,verdict="trial",
                     why="A cheek highlight can lead the turn.",date="2026-12-30")
            book.write_text(json.dumps(dict(type="shot-notebook",version=1,entries=[row])),"utf8")
            found=call("recall","--book",book,"--project","New")
            self.assertEqual(found[0]["frames"],[2,22,57])
            self.assertEqual(found[0]["frames"],[f["frame"] for f in shot["timeline"]])

    def test_offline_viewer(self):
        html=(ROOT/"studies.html").read_text("utf8")
        self.assertIn("connect-src 'none'",html)
        self.assertNotRegex(html,r'(?:src|href)="(?:https?:|//)')
        ids=re.findall(r' id="([^"]+)"',html)
        self.assertEqual(len(ids),len(set(ids)))
        for name in ("shelf","studies"):
            js=(ROOT/("art/"+name+".js")).read_text("utf8")
            self.assertNotRegex(js,r'\.innerHTML|localStorage|sessionStorage|XMLHttpRequest|\bfetch\(')
            self.assertTrue(set(re.findall(r"\$\('([^']+)'\)",js)) <= set(ids))
