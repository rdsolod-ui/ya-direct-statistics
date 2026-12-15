import json
from pathlib import Path
from runpy import run_path
import unittest

root = Path(__file__).resolve().parents[1]/"skills"/"ya-direct-statistics"
audit = run_path(str(root/"scripts/reconcile_reports.py"))["audit"]


class Check(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((root/"references/reconcile-example.json").read_text("utf8"))

    def test_pass(self):
        self.assertTrue(audit(self.d)["ok"])

    def test_opposite_dates(self):
        for row, delta in zip(self.d["detail"]["rows"], [1, -1]):
            row["clicks"] += delta
        self.assertEqual(len(audit(self.d)["differences_by_day"]), 2)

    def test_missing(self):
        self.d["control"]["rows"].pop()
        self.assertFalse(audit(self.d)["ok"])

    def test_scope(self):
        self.d["control"]["scope"]["vat"] = "gross"
        self.assertEqual(audit(self.d)["state"], "scope_mismatch")

    def test_duplicate(self):
        rows = self.d["control"]["rows"]
        rows.append(rows[0])
        with self.assertRaises(ValueError):
            audit(self.d)

    def test_empty_vs_error(self):
        for name in ("detail","control"):
            self.d[name]["rows"] = []
        self.assertEqual(audit(self.d)["state"], "empty")
        self.d["detail"]["status"] = "timeout"
        self.assertEqual(audit(self.d)["state"], "unavailable")
