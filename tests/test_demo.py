import json
import unittest
from pathlib import Path

from scripts.build_report import build
from scripts.demo import sample


class DemoTests(unittest.TestCase):
    def test_published_example_matches_generator(self):
        path = Path(__file__).resolve().parents[1] / "docs" / "demo.html"
        self.assertEqual(path.read_text(encoding="utf-8"), build(sample()))

    def test_distinct_week_shapes_and_backup(self):
        data = sample()
        plans = data["plans"]
        self.assertEqual([p["days"] for p in plans], [2, 3, 4])
        for code, group in plans[0]["groups"].items():
            self.assertNotEqual(group, plans[-1]["groups"][code])

    def test_example_uses_only_invented_courses_and_rooms(self):
        payload = json.loads(build(sample()).split('id="data">')[1].split('</script>')[0])
        self.assertEqual({c["code"] for c in payload["courses"]}, {"X101", "X202", "X303"})
        self.assertEqual(set(payload["venues"]), {"Hall", "Studio", "Grove"})
        self.assertNotIn("image", payload["profile"])
