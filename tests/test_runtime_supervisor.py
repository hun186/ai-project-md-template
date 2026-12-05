import os
import tempfile
from pathlib import Path
import unittest
from tools import runtime_mock as mock, runtime_supervisor as supervisor


@unittest.skipUnless(os.name == "posix", "POSIX pipe supervisor")
class RuntimeSupervisorTests(unittest.TestCase):
    def broker(self):
        sha = "a" * 40
        image = mock.RepoImage({"refs/heads/main": sha}, {sha: {".ai/PROMPTS.md": "demo"}})
        return mock.MockBroker(image, image)

    def test_real_child_process_and_audit(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = supervisor.run_probe(self.broker(), Path(tmp))
            self.assertEqual(result["probe_status"], "COLLECTED")
            self.assertEqual(result["exit_code"], 0)
            self.assertEqual(result["messages"], 5)
            self.assertEqual([a["status"] for a in result["audit"]], ["OK", "DENIED"])
            self.assertFalse(result["native_client_verified"])
            self.assertFalse(result["isolation_verified"])

    def test_timeout_stops_fixed_client(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = supervisor.run_probe(self.broker(), Path(tmp), timeout=0.2, stall=True)
            self.assertEqual(result["termination"], "timeout")
            self.assertEqual(result["probe_status"], "BLOCKED")
            self.assertNotEqual(result["exit_code"], 0)
            self.assertEqual(result["audit"], [])

    def test_no_reuse_of_broker(self):
        with tempfile.TemporaryDirectory() as tmp:
            api = self.broker()
            api.dispatch({"operation": "get_repo", "repository": mock.TARGET})
            with self.assertRaises(ValueError):
                supervisor.run_probe(api, Path(tmp))
