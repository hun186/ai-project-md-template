import copy
from pathlib import Path
import unittest
from tools import runtime_cloud_evidence as cloud


class CloudEvidenceTests(unittest.TestCase):
    def bundle(self):
        return cloud.read(Path(cloud.__file__).with_name("pr5_cloud_phase0.json"))

    def test_historical_evidence_never_counts_as_phase1(self):
        result = cloud.inspect([self.bundle()])
        self.assertEqual(result["phase0_records"], 2)
        self.assertEqual(result["phase1_records"], 0)
        self.assertEqual(result["required_phase1_runs"], 126)
        self.assertEqual(result["qualifying_runs"], 0)
        self.assertTrue(all(r["status"] == "PARTIAL_UNVERIFIED" for r in result["records"]))

    def test_reject_stale_or_duplicate_slot(self):
        original = self.bundle()
        with self.assertRaises(ValueError):
            cloud.inspect([original, original])
        for field, value in (("source_sha", "0" * 40), ("source_tree", "0" * 40),
                             ("target_head", "0" * 40), ("repetition", True)):
            bundle = copy.deepcopy(original)
            bundle["records"][0][field] = value
            with self.assertRaises(ValueError):
                cloud.inspect([bundle])

    def test_no_self_reported_pass_or_unsafe_reference(self):
        bundle = self.bundle()
        bundle["records"][0]["status"] = "PASS"
        with self.assertRaises(ValueError):
            cloud.inspect([bundle])
        bundle = self.bundle()
        bundle["records"][0]["evidence"]["tool_trace"]["reference"] = "file:///etc/passwd"
        with self.assertRaises(ValueError):
            cloud.inspect([bundle])

    def test_complete_references_still_unverified_and_unique_session(self):
        bundle = self.bundle()
        rec = bundle["records"][0]
        rec.update(phase="phase1", case_id="R01", session_id="synthetic-test-session")
        for item in rec["evidence"].values():
            item.update(state="REFERENCED", reference="https://github.com/hun186/ai-project-md-template/pull/5#issuecomment-1")
        report = cloud.inspect([bundle])
        self.assertEqual(report["qualifying_runs"], 0)
        self.assertEqual(report["phase1_records"], 1)
        self.assertEqual(report["records"][1]["status"], "REFERENCES_PRESENT_UNVERIFIED")
        bundle["records"][1]["session_id"] = rec["session_id"]
        with self.assertRaises(ValueError):
            cloud.inspect([bundle])
