"""Drone View (Pilot) is its own homepage section, 14 (owner request,
6 Dec 2026 11:07 Europe/London). The entity ID is kept; it moved from under
Grid Explorer (01), which keeps a short pointer. The earlier release is kept."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = "drone-view"
URL = "https://code.globalgrid2050.com/explore-code/pilot/"


class DroneViewEntryTests(unittest.TestCase):
    def test_drone_view_section(self):
        d = json.loads((ROOT / "data/homepage.json").read_text(encoding="utf-8"))
        m = json.loads((ROOT / "data/entity-types.json").read_text(encoding="utf-8"))
        h = (ROOT / "index.html").read_text(encoding="utf-8")
        by = {e["id"]: e for e in d["entities"]}
        e = by[ID]
        self.assertNotIn("parent_id", e)
        self.assertEqual(e["title"], "Drone View")
        self.assertEqual(d["view"]["items"][13], {"entity_id": ID, "open": False})
        self.assertEqual(d["view"]["items"][12]["entity_id"], "explore-code")
        self.assertEqual(len(d["view"]["items"]), 15)
        self.assertEqual(d["view"]["items"][14], {"entity_id": "grid-constraints", "open": False})
        rel = {r["id"]: r for r in e["releases"]}
        self.assertEqual(e["operative_release_id"], "20261207-drone-view-5")
        self.assertEqual(rel["20261207-drone-view-5"]["url"], URL)
        self.assertEqual(rel["20261207-drone-view-5"]["status"], "available")
        self.assertRegex(rel["20261207-drone-view-5"]["source_ref"], r"^https://github\.com/Ventusltd/cosmic/commit/[0-9a-f]{40}$")
        self.assertIn("20261206-drone-view-4", rel, "Drone View 4 retained")
        self.assertEqual(rel["20261206-drone-view-4"]["url"], URL)
        # each sealed Drone View generation keeps its own immutable address (GV1 seal, IG6 generations); the section's
        # launch link stays the live route, which the pointer pilot-live.json decides
        self.assertEqual(rel["20261206-drone-view-4"]["archive_url"], "https://code.globalgrid2050.com/explore-code/pilot-202612070045-05bac4e/")
        self.assertEqual(rel["20261206-drone-view-4"]["archive_kind"], "app")
        self.assertEqual(rel["20261207-drone-view-5"]["archive_url"], "https://code.globalgrid2050.com/explore-code/pilot-202612070246-a6ce9a7/")
        self.assertEqual(rel["20261207-drone-view-5"]["archive_kind"], "app")
        self.assertEqual(rel["20261206-drone-view-4"]["status"], "available")
        self.assertRegex(rel["20261206-drone-view-4"]["source_ref"], r"^https://github\.com/Ventusltd/cosmic/commit/[0-9a-f]{40}$")
        self.assertIn("from a child explorer to a power systems engineer", e["description"])
        self.assertIn("not for engineering studies", e["description"])
        self.assertEqual(rel["20261206-pilot"]["url"], URL)
        self.assertEqual(rel["20261206-pilot"]["status"], "available")
        self.assertRegex(rel["20261206-pilot"]["source_ref"], r"^https://github\.com/Ventusltd/cosmic/commit/[0-9a-f]{40}$")
        self.assertIn("20261205-drone-view", rel, "earlier release retained")
        self.assertIn("20261206-pilot", rel, "6 December release retained")
        self.assertEqual([p for p in d["promotions"] if p["entity_id"] == ID][-1]["to_release_id"], "20261207-drone-view-5")
        self.assertEqual([p for p in d["promotions"] if p["entity_id"] == ID][-2]["to_release_id"], "20261206-drone-view-4")
        self.assertEqual(m["records"][ID]["type"], "application")
        self.assertEqual(h.count('<details id="drone-view">'), 1)
        self.assertIn('<span class="number">14</span><span class="title">Drone View<small>', h)
        self.assertIn(f'href="{URL}">Open Drone View', h)
        self.assertLess(h.index('id="explore-code"'), h.index('id="drone-view"'))
        self.assertLess(h.index('id="drone-view"'), h.index('id="catalogueArchive"'))
        for word in ("lightning", "REPD", "substations"):
            self.assertIn(word, e["description"])


if __name__ == "__main__":
    unittest.main()
