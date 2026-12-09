"""Section 01 is Grid Explorer: renamed from Solar Design Studio, links kept.
Drone View moved to its own section, 14 (owner request 6 Dec 2026); 01 keeps a
short pointer to it. Since 6 Dec 2026 it launches overlay 202612062324 (GridAtlas data from
its own domain, so pylons load again in Safari); 202609282123 stays listed."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = "solar-design-studio"
SEE = "https://ventusltd.github.io/kuiper-belt/see-through/"
NEW = "https://globalgrid2050.com/energy-transition-simulator/202612062324/overlay.html"
OLD = "https://globalgrid2050.com/energy-transition-simulator/202609282123/overlay.html"
KEPT = [
    NEW,
    "https://globalgrid2050.com/solar-design-studio/202609262041-site-world/",
]


class GridExplorerEntryTests(unittest.TestCase):
    def test_grid_explorer_section(self):
        d = json.loads((ROOT / "data/homepage.json").read_text(encoding="utf-8"))
        m = json.loads((ROOT / "data/entity-types.json").read_text(encoding="utf-8"))
        h = (ROOT / "index.html").read_text(encoding="utf-8")
        by = {e["id"]: e for e in d["entities"]}
        g = by[ID]
        self.assertEqual(g["title"], "Grid Explorer")
        self.assertEqual(g["operative_release_id"], "ets-202612062324")
        self.assertEqual(len(g["releases"]), 14)
        rels = {r["id"]: r for r in g["releases"]}
        self.assertEqual(rels["ets-202612062324"]["url"], NEW)
        self.assertEqual(rels["ets-202612062324"]["status"], "available")
        self.assertIn("ets-202609282123", rels, "earlier release retained")
        self.assertEqual(by["energy-transition-simulator"]["operative_release_id"], "ets-202612062324")
        self.assertEqual(d["view"]["items"][0], {"entity_id": ID, "open": False})
        children = [e["id"] for e in d["entities"] if e.get("parent_id") == ID]
        self.assertEqual(children, ["electrical-scene-explorer", "energy-transition-simulator", "grid-explorer-see-through"])
        for cid, url in (("grid-explorer-see-through", SEE),):
            rel = {r["id"]: r for r in by[cid]["releases"]}[by[cid]["operative_release_id"]]
            self.assertEqual(rel["url"], url)
            self.assertEqual(rel["status"], "available")
            self.assertIn(cid, m["records"])
        self.assertEqual(by["see-through"]["parent_id"], "kuiper")
        self.assertNotIn("Solar Design Studio", [e["title"] for e in d["entities"]])
        nest = h[h.index('<details id="solar-design-studio">'):h.index('<details id="kuiper">')]
        self.assertIn('<span class="title">Grid Explorer<small>', nest)
        self.assertNotIn(">Solar Design Studio<", nest)
        for url in [SEE] + KEPT:
            self.assertIn(f'href="{url}"', nest)
        self.assertIn(f'href="{OLD}"', h[h.index('id="catalogueArchive"'):], "older release still listed")
        self.assertIn('<strong>Grid Explorer</strong>', h)
        self.assertEqual(h.count('id="drone-view"'), 1)
        self.assertNotIn('id="drone-view"', nest)
        self.assertTrue(g["description"].endswith("Drone View now has its own section, 14."))
        self.assertIn("Drone View now has its own section, 14.", nest)
        roots = [i["entity_id"] for i in d["view"]["items"]]
        self.assertEqual(len(roots), 15)
        self.assertEqual(d["view"]["items"][14], {"entity_id": "grid-constraints", "open": False})
        self.assertFalse([r for r in roots if "solar" in by[r]["title"].lower()], "no separate solar section")
        self.assertIn("network researchers", m["records"][ID]["audience"])


if __name__ == "__main__":
    unittest.main()
