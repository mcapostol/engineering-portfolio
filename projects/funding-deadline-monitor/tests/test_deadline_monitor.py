import importlib.util
import unittest
from datetime import date
from pathlib import Path


MODULE_PATH = Path(__file__).parents[1] / "src" / "deadline_monitor.py"
SPEC = importlib.util.spec_from_file_location("deadline_monitor", MODULE_PATH)
deadline_monitor = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(deadline_monitor)


class DeadlineMonitorTests(unittest.TestCase):
    def record(self, identifier: str, deadline):
        return {
            "id": identifier,
            "title": f"Opportunity {identifier}",
            "source_url": f"https://example.invalid/{identifier}",
            "review_status": "verified",
            "deadline": deadline,
        }

    def test_classifies_boundaries_and_orders_actionable_items_first(self):
        report = deadline_monitor.build_report(
            [
                self.record("closed", "2026-11-26"),
                self.record("later", "2026-12-12"),
                self.record("today", "2026-11-27"),
                self.record("unknown", None),
                self.record("edge", "2026-12-11"),
            ],
            date(2026, 11, 27),
            14,
        )

        self.assertEqual(
            [item["id"] for item in report["items"]],
            ["today", "edge", "later", "unknown", "closed"],
        )
        self.assertEqual(
            report["counts"],
            {"urgent": 2, "upcoming": 1, "unscheduled": 1, "closed": 1},
        )

    def test_rejects_invalid_review_status(self):
        invalid = self.record("bad", "2026-12-01")
        invalid["review_status"] = "trusted"
        with self.assertRaisesRegex(deadline_monitor.InputError, "review_status"):
            deadline_monitor.build_report(
                [invalid], date(2026, 11, 27), urgent_days=14
            )

    def test_rejects_invalid_date(self):
        with self.assertRaisesRegex(deadline_monitor.InputError, "YYYY-MM-DD"):
            deadline_monitor.build_report(
                [self.record("bad-date", "27-11-2026")],
                date(2026, 11, 27),
                urgent_days=14,
            )

    def test_rejects_negative_urgent_window(self):
        with self.assertRaisesRegex(deadline_monitor.InputError, "zero or greater"):
            deadline_monitor.build_report([], date(2026, 11, 27), urgent_days=-1)


if __name__ == "__main__":
    unittest.main()
