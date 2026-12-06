"""Section 01 is Grid Explorer: renamed from Solar Design Studio, links kept.
Drone View moved to its own section, 14 (owner request 6 Dec 2026); 01 keeps a
short pointer to it."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = "solar-design-studio"
SEE = "https://ventusltd.github.io/kuiper-belt/see-through/"
KEPT = [
    "https://globalgrid2050.com/energy-transition-simulator/202609282123/overlay.html",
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
        self.assertEqual(g["operative_release_id"], "ets-202609282123")
        self.assertEqual(len(g["releases"]), 13)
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
        self.assertIn('<strong>Grid Explorer</strong>', h)
        self.assertEqual(h.count('id="drone-view"'), 1)
        self.assertNotIn('id="drone-view"', nest)
        self.assertTrue(g["description"].endswith("Drone View now has its own section, 14."))
        self.assertIn("Drone View now has its own section, 14.", nest)
        roots = [i["entity_id"] for i in d["view"]["items"]]
        self.assertEqual(len(roots), 14)
        self.assertFalse([r for r in roots if "solar" in by[r]["title"].lower()], "no separate solar section")
        self.assertIn("network researchers", m["records"][ID]["audience"])


if __name__ == "__main__":
    unittest.main()
