"""Owner decision, 6 Dec 2026 01:34 Europe/London: the last visible
"Solar Design Studio" labels (the Electrical Scene Explorer sub-heading and the
ticker label) read "Grid Explorer". IDs, URLs and releases are unchanged and no
solar section is added. Audit records (promotion reasons) and the privacy
statement are left as written."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SANDBOX = "https://globalgrid2050.com/solar-bess-topology-v7/gis-sld-financial-sandbox/index.html"


class GridExplorerLabelTests(unittest.TestCase):
    def test_sub_heading(self):
        d = json.loads((ROOT / "data/homepage.json").read_text(encoding="utf-8"))
        by = {e["id"]: e for e in d["entities"]}
        e = by["electrical-scene-explorer"]
        self.assertEqual(e["subtitle"], "Grid Explorer drawing prototype")
        self.assertEqual(e["parent_id"], "solar-design-studio")
        self.assertEqual(e["operative_release_id"], "world-202609262041")
        for entity in d["entities"]:
            for key in ("title", "subtitle", "launch_label", "description"):
                self.assertNotIn("Solar Design Studio", entity.get(key, ""), (entity["id"], key))
        roots = [i["entity_id"] for i in d["view"]["items"]]
        self.assertEqual(len(roots), 15)
        self.assertEqual(d["view"]["items"][14], {"entity_id": "grid-constraints", "open": False})
        self.assertFalse([r for r in roots if "solar" in by[r]["title"].lower()], "no separate solar section")

    def test_fallback_html(self):
        h = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertEqual(h.count("Grid Explorer drawing prototype"), 2)
        body = h[:h.index('<details id="privacy"')]
        self.assertNotIn("Solar Design Studio", body)

    def test_ticker_label(self):
        for path in ("data/active-pages.json", "config/active-pages.yaml"):
            data = json.loads((ROOT / path).read_text(encoding="utf-8"))
            rows = data.get("items") or data.get("candidates")
            labels = {row["url"]: row["label"] for row in rows if "url" in row}
            self.assertEqual(labels[SANDBOX], "Grid Explorer", path)
            self.assertNotIn("Solar Design Studio", labels.values(), path)


if __name__ == "__main__":
    unittest.main()
