"""Kuiper universes is a featured sub-entry of Explore Code (section 13)."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = "kuiper-universes"
URL = "https://ventusltd.github.io/cosmic/explore-code/kuiper/index.html"


class KuiperUniversesEntryTests(unittest.TestCase):
    def test_kuiper_universes_under_explore_code(self):
        d = json.loads((ROOT / "data/homepage.json").read_text(encoding="utf-8"))
        m = json.loads((ROOT / "data/entity-types.json").read_text(encoding="utf-8"))
        h = (ROOT / "index.html").read_text(encoding="utf-8")
        by = {e["id"]: e for e in d["entities"]}
        e = by[ID]
        self.assertEqual(e["parent_id"], "explore-code")
        self.assertTrue(e["title"].startswith("Kuiper universes"))
        self.assertEqual([x["id"] for x in d["entities"] if x.get("parent_id") == "explore-code"][0], ID)
        self.assertEqual(d["view"]["items"][12], {"entity_id": "explore-code", "open": False})
        rel = {r["id"]: r for r in e["releases"]}[e["operative_release_id"]]
        self.assertEqual(e["operative_release_id"], "20261205-kuiper-universes")
        self.assertEqual(rel["url"], URL)
        self.assertEqual(rel["status"], "available")
        self.assertRegex(rel["source_ref"], r"^https://github\.com/Ventusltd/cosmic/commit/[0-9a-f]{40}$")
        explore = by["explore-code"]
        self.assertEqual(explore["operative_release_id"], "20261205-cosmic")
        self.assertEqual(m["records"][ID]["type"], "catalogue")
        self.assertEqual(h.count('<details id="kuiper-universes">'), 1)
        self.assertIn(f'href="{URL}">Open the Kuiper universes', h)
        self.assertLess(h.index('id="explore-code"'), h.index('id="kuiper-universes"'))
        self.assertLess(h.index('id="kuiper-universes"'), h.index('id="catalogueArchive"'))


if __name__ == "__main__":
    unittest.main()
