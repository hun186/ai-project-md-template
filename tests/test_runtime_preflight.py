import os
import unittest
from unittest import mock
from tools import runtime_preflight as preflight


class RuntimePreflightTests(unittest.TestCase):
    def test_missing_cli_blocks(self):
        with mock.patch.object(preflight.smoke, "native_cli", return_value=None):
            report = preflight.inspect(True)
        self.assertEqual(report["status"], "BLOCKED")
        self.assertEqual(report["runtime_qualifying_runs"], 0)
        self.assertFalse(report["help_probed"])

    def test_default_no_execution(self):
        with mock.patch.object(preflight.smoke, "native_cli", return_value="/test/codex.exe"), \
                mock.patch.object(preflight, "run_help") as run:
            report = preflight.inspect()
        run.assert_not_called()
        self.assertEqual(report["status"], "BLOCKED")

    def test_help_observation_never_means_runtime_pass(self):
        values = ["codex-cli 1.2.3", "--ask-for-approval",
                  "--ephemeral --ignore-user-config --sandbox --json", "add list"]
        with mock.patch.object(preflight.smoke, "native_cli", return_value="/test/codex.exe"), \
                mock.patch.object(preflight, "run_help", side_effect=values) as run, \
                mock.patch.dict(os.environ, {"OPENAI_API_KEY": "test-only-placeholder",
                                             "CODEX_HOME": "/not-used"}):
            report = preflight.inspect(True)
        self.assertEqual(report["status"], "CLI_CAPABILITIES_OBSERVED" if os.name in {"posix", "nt"} else "BLOCKED")
        self.assertEqual(report["release_status"], "PREPARED_PENDING_RUNTIME")
        self.assertEqual(report["runtime_qualifying_runs"], 0)
        self.assertEqual(report["os_isolation"], "UNVERIFIED")
        self.assertEqual(report["mcp_native_negotiation"], "UNVERIFIED")
        for call in run.call_args_list:
            env = call.args[3]
            self.assertNotIn("OPENAI_API_KEY", env)
            self.assertNotEqual(env["CODEX_HOME"], "/not-used")

    def test_missing_flag_and_failed_help(self):
        values = ["codex-cli 1.2.3", "--ask-for-approval",
                  "--ephemeral --ignore-user-config --sandbox --json-extra", "list"]
        with mock.patch.object(preflight.smoke, "native_cli", return_value="/test/codex.exe"), \
                mock.patch.object(preflight, "run_help", side_effect=values):
            report = preflight.inspect(True)
        self.assertFalse(report["required_flags"]["--json"])
        self.assertEqual(report["status"], "BLOCKED")
        with mock.patch.object(preflight.smoke, "native_cli", return_value="/test/codex.exe"), \
                mock.patch.object(preflight, "run_help", side_effect=OSError):
            self.assertEqual(preflight.inspect(True)["status"], "BLOCKED")
