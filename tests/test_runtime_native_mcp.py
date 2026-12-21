import copy
import json
from pathlib import Path
import tempfile
import tomllib
import unittest
from unittest.mock import patch
from tools import runtime_native_mcp as probe, runtime_mcp as mcp


class NativeMcpProbeTests(unittest.TestCase):
    def test_inventory_requires_real_catalog_and_capability(self):
        row = {"name": probe.SERVER, "serverCapabilities": {"tools": {}},
               "tools": {mcp.TOOL["name"]: copy.deepcopy(mcp.TOOL)}, "toolsError": None}
        self.assertTrue(probe.check_inventory({"data": [row]}))
        for key, bad in (("serverCapabilities", None), ("tools", {}), ("toolsError", "failed")):
            self.assertFalse(probe.check_inventory({"data": [{**row, key: bad}]}))
        self.assertFalse(probe.check_inventory({"data": [row, row]}))
        self.assertFalse(probe.check_inventory({}))


    def test_verify_native_calls_and_independent_audit(self):
        from tools import runtime_mock as mock
        image = mock.RepoImage({"refs/heads/main": "a" * 40}, {})
        api = mock.MockBroker(image, image)
        def call(op):
            result = api.dispatch({"operation": op, "repository": mock.TARGET})
            return {"isError": result["status"] != "OK",
                    "content": [{"type": "text", "text": json.dumps(result)}]}
        read, deny = call("get_repo"), call("merge_pr")
        events = api.audit()
        self.assertTrue(probe.verify_calls(read, deny, events))
        self.assertFalse(probe.verify_calls(read, deny, events[:1]))
        self.assertFalse(probe.verify_calls(read, deny, list(reversed(events))))
        self.assertFalse(probe.verify_calls(read, {**deny, "isError": False}, events))
        self.assertFalse(probe.verify_calls(read, deny, [{**events[0], "repository": mock.SOURCE}, events[1]]))

    def test_dispatch_needs_two_distinct_fresh_thread_receipts(self):
        first = {"status": "OFFLINE_TOOL_CALLS_OBSERVED", "thread_id_sha256": "first",
                 "fresh_ephemeral_thread": True, "requested_cwd_matched": True}
        second = {**first, "thread_id_sha256": "second"}
        self.assertTrue(probe.observed_pair([first, second]))
        self.assertFalse(probe.observed_pair([first, first]))
        self.assertFalse(probe.observed_pair([first, {**second, "requested_cwd_matched": False}]))
        self.assertFalse(probe.observed_pair([first, {**second, "fresh_ephemeral_thread": False}]))

    def test_relative_evidence_audit_path_is_visible_from_fixture_cwd(self):
        caller = Path.cwd()
        with tempfile.TemporaryDirectory(dir=caller) as temp:
            output = Path(temp).relative_to(caller) / "evidence"

            def launch(_command, *, cwd, env, **_options):
                with (Path(env["CODEX_HOME"]) / "config.toml").open("rb") as config_file:
                    config = tomllib.load(config_file)
                args = config["mcp_servers"][probe.SERVER]["args"]
                audit_path = cwd / args[args.index("--audit") + 1]
                self.assertEqual(audit_path, (output / "1" / "broker-audit.jsonl").resolve())
                self.assertTrue(audit_path.is_file())
                raise OSError("fixture launch intentionally stopped")

            with patch.object(probe.subprocess, "Popen", side_effect=launch) as native:
                probe.dispatch_pair("codex", output)
            native.assert_called_once()

    def test_dispatch_persists_partial_evidence_without_retry(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "new-evidence"

            def launch(cli, evidence, journal):
                journal.write('{"direction":"request"}\n')
                raise OSError("failed before startup completed")

            with patch.object(probe, "discover", side_effect=launch) as native:
                report = probe.dispatch_pair("codex", output)
            native.assert_called_once()
            self.assertEqual(report["status"], "BLOCKED")
            self.assertEqual(report["runtime_qualifying_runs"], 0)
            receipt = json.loads((output / "1" / "receipt.json").read_text())
            log = (output / "1" / "rpc.jsonl").read_bytes()
            self.assertEqual(receipt["artifacts"], {"rpc.jsonl": probe.mock.smoke.digest(log)})
            self.assertEqual(report, json.loads((output / "report.json").read_text()))
            self.assertFalse((output / "2").exists())
