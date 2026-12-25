import json
import unittest
from analyze import ROOT, YEARS, annual, report, trend


class CoverageTests(unittest.TestCase):
    def test_decade_scale(self):
        self.assertEqual(trend([0, 0.1, 0.2, 0.3]), 1)
        self.assertEqual(trend([1] * 20), 0)

    def test_missing_changes_coverage(self):
        panel = annual([[0] * 62, [None] + [4] * 61])
        self.assertEqual(panel["complete"], 1)
        self.assertEqual(panel["annual"][1]["available"], 2)
        self.assertEqual(panel["annual"][1]["fixed"], 0)
        self.assertEqual(panel["annual"][0]["available_n"], 1)

    def test_no_complete_or_missing_year(self):
        with self.assertRaises(ValueError):
            annual([[None] * 62])
        panel = annual([[1] * len(YEARS)])
        panel["annual"].pop()
        with self.assertRaises(ValueError):
            report(panel)

    def test_rebuild(self):
        data = json.loads((ROOT / "summary.json").read_text())
        self.assertEqual((data["complete"], data["total"]), (158, 225))
        self.assertEqual(report(data), json.loads((ROOT / "results.json").read_text()))
