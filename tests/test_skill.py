import json
import unittest
from pathlib import Path

from scripts.check_units import reconcile
from scripts.optimize import recommend
from scripts.build_report import build


class PlanningTests(unittest.TestCase):
    def setUp(self):
        example = Path(__file__).resolve().parents[1] / "examples" / "credits.json"
        self.data = json.loads(example.read_text())
        self.courses = json.loads(example.with_name("week.json").read_text())["courses"]
        self.courses[0]["url"] = "https://nusmods.com/courses/TEST"

    def test_split_credit_and_future_course(self):
        result = reconcile(self.data)
        self.assertEqual(result["earned_units"], "12")
        self.assertEqual(result["credit_records"], 2)
        self.assertEqual(result["excluded"], {"planned": 1})

    def test_duplicate_completion(self):
        self.data["transcript"].append(self.data["transcript"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            reconcile(self.data)

    def test_balanced_total_can_hide_wrong_allocations(self):
        self.data["audit"][0]["parts"]["core"] += 1
        self.data["audit"][1]["parts"]["programme"] -= 1
        with self.assertRaisesRegex(ValueError, "unequal"):
            reconcile(self.data)

    def test_transfer_buffer_and_backup(self):
        plans = recommend(self.courses, min_transfer=20)
        self.assertEqual([p["groups"]["TEST"] for p in plans], ["02", "03"])
        self.assertEqual(plans[0]["gap"], 60)
        self.assertEqual(plans[1]["days"], 2)

    def test_grade_fields_rejected(self):
        with self.assertRaisesRegex(ValueError, "Remove grades"):
            build({"grade": "example"})

    def test_template_is_blank_and_escapes_user_text(self):
        page = build(dict(courses=self.courses, plans=recommend(self.courses),
                          counts={"transferMinutes": 20}, note="</script><test>"))
        self.assertIn(r"\u003c/script>\u003ctest>", page)
