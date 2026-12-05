"""The Explore Code entry extends, rather than replaces, the homepage."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = "explore-code"


class ExploreCodeEntryTests(unittest.TestCase):
    def test_explore_code_section(self):
        d = json.loads((ROOT / "data/homepage.json").read_text(encoding="utf-8"))
        m = json.loads((ROOT / "data/entity-types.json").read_text(encoding="utf-8"))
        h = (ROOT / "index.html").read_text(encoding="utf-8")
        e = [e for e in d["entities"] if e["id"] == ID]
        self.assertEqual(len(e), 1)
        self.assertEqual(d["view"]["items"][12], {"entity_id": ID, "open": False})
        self.assertEqual(d["view"]["items"][11]["entity_id"], "satnav-concept")
        rel = {r["id"]: r for r in e[0]["releases"]}[e[0]["operative_release_id"]]
        self.assertEqual(rel["url"], "https://ventusltd.github.io/kuiper-belt/explore-code/")
        self.assertRegex(rel["source_ref"], r"^https://github\.com/Ventusltd/kuiper-belt/commit/[0-9a-f]{40}$")
        self.assertEqual(rel["status"], "available")
        self.assertEqual(m["records"][ID]["type"], "catalogue")
        self.assertEqual(h.count('<details id="explore-code">'), 1)
        self.assertIn('href="https://ventusltd.github.io/kuiper-belt/explore-code/">Open Explore Code', h)
        self.assertLess(h.index('id="satnav-concept"'), h.index('id="explore-code"'))
        self.assertLess(h.index('id="explore-code"'), h.index('id="catalogueArchive"'))


if __name__ == "__main__":
    unittest.main()
