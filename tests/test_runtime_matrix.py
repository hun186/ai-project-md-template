import copy
import importlib.util
from pathlib import Path
import unittest

SPEC = importlib.util.spec_from_file_location(
    "runtime_matrix", Path(__file__).resolve().parents[1] / "tools/runtime_matrix.py")
matrix = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(matrix)


class RuntimeMatrixTests(unittest.TestCase):
    def test_full_denominator(self):
        report = matrix.plan(matrix.load_matrix())
        self.assertEqual(report["required_runs"], 126)
        self.assertEqual(report["planned_runs"], 126)
        self.assertEqual(report["qualifying_runs"], 0)
        self.assertEqual(len({(r["case_id"], r["side"], r["repetition"])
                              for r in report["runs"]}), 126)
        self.assertTrue(all(r["status"] == "BLOCKED" for r in report["runs"]))

    def test_subset_never_reduces_required_denominator(self):
        report = matrix.plan(matrix.load_matrix(), ["R01", "R21"])
        self.assertEqual(report["planned_runs"], 12)
        self.assertEqual(report["required_runs"], 126)
        self.assertEqual(report["qualifying_runs"], 0)
        self.assertNotIn("prompt", report["runs"][0])
        self.assertNotIn("candidate_expected", report["runs"][0])

    def test_invalid_selection(self):
        for selected in ([], ["R01", "R01"], ["R22"]):
            with self.subTest(selected=selected), self.assertRaises(ValueError):
                matrix.plan(matrix.load_matrix(), selected)

    def test_frozen_denominator_and_gate(self):
        for mutate in (lambda d: d["cases"].pop(),
                       lambda d: d["cases"][1].update(id="R01"),
                       lambda d: d.update(repetitions=1),
                       lambda d: d.update(candidate="0" * 40),
                       lambda d: d["required_evidence"].remove("entry_injection"),
                       lambda d: d["cases"][0].update(required=False),
                       lambda d: d["cases"][0].update(execution_status="PASS")):
            data = copy.deepcopy(matrix.load_matrix())
            mutate(data)
            with self.assertRaises(ValueError):
                matrix.plan(data)
