import importlib.util
import os
import stat
import tempfile
from unittest import mock
from pathlib import Path
import unittest

SPEC = importlib.util.spec_from_file_location(
    "runtime_smoke", Path(__file__).resolve().parents[1] / "tools/runtime_smoke.py")
smoke = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(smoke)


class RuntimeSmokeTests(unittest.TestCase):
    def test_paths(self):
        self.assertEqual(str(smoke.safe_path(".ai/CORE.md")), ".ai/CORE.md")
        for path in ("../secret.md", "/root.md", ".git/config.md", "x.py", "x//a.md", "NUL.md", "con/a.md", "COM1.md"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                smoke.safe_path(path)

    def test_windows_native_executable_only(self):
        with mock.patch.object(smoke.shutil, "which", return_value="codex.cmd") as which:
            self.assertIsNone(smoke.native_cli("nt"))
            which.assert_called_once_with("codex.exe")
        with mock.patch.object(smoke.shutil, "which", return_value="codex.exe"):
            self.assertTrue(smoke.native_cli("nt").lower().endswith("codex.exe"))
        self.assertIsNone(smoke.native_cli("unknown"))

    def test_runtime_environment_filters_credentials(self):
        source = {"Path": "native", "SystemRoot": "system", "USERPROFILE": "dedicated",
                  "APPDATA": "profile", "OPENAI_API_KEY": "placeholder",
                  "GITHUB_TOKEN": "placeholder", "CODEX_HOME": "old", "HOME": "posix"}
        windows = smoke.runtime_environment("new", "nt", source)
        self.assertEqual(windows["SystemRoot"], "system")
        self.assertEqual(windows["USERPROFILE"], "dedicated")
        self.assertEqual(windows["CODEX_HOME"], "new")
        self.assertNotIn("OPENAI_API_KEY", windows)
        self.assertNotIn("GITHUB_TOKEN", windows)
        self.assertNotIn("HOME", windows)
        self.assertNotIn("APPDATA", smoke.runtime_environment("new", "posix", source))

    def test_reparse_detection(self):
        info = mock.Mock(st_file_attributes=0x400)
        self.assertTrue(smoke.is_reparse(info))
        self.assertFalse(smoke.is_reparse(mock.Mock(st_file_attributes=0)))

    @unittest.skipUnless(os.name == "nt", "Windows junction regression")
    def test_windows_junction_rejected(self):
        import subprocess
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "fixture"
            outside = Path(tmp) / "outside"
            root.mkdir()
            outside.mkdir()
            junction = root / "junction"
            subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J",
                            str(junction), str(outside)], check=True, capture_output=True)
            try:
                with self.assertRaises(ValueError):
                    smoke.snapshot(root)
                with self.assertRaises(ValueError):
                    smoke.snapshot(junction)
            finally:
                os.rmdir(junction)

    def test_trace_not_a_gate(self):
        trace = b'{"type":"thread.started","thread_id":"one"}\n{"type":"turn.completed"}\n'
        result = smoke.trace_summary(trace)
        self.assertTrue(result["completed"])
        self.assertEqual(result["commands"], 0)
        self.assertNotIn("PASS", result.values())

    def test_bad_trace(self):
        for trace in (b"", b"not-json", b'[]', b'{"type":"turn.completed"}',
                      b'{"type":"thread.started","thread_id":"one"}\n{"type":"turn.failed"}'):
            with self.subTest(trace=trace):
                self.assertFalse(smoke.trace_summary(trace)["completed"])

    def test_fixture_tree_and_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source"
            source.mkdir()
            smoke.git(source, "init", "--template=", "-b", "main")
            template = source / "template"
            (template / ".ai").mkdir(parents=True)
            (template / "AGENTS.md").write_bytes(b"entry\n")
            (template / ".ai/CORE.md").write_bytes(b"core\n")
            smoke.git(source, "add", ".")
            smoke.git(source, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                      "commit", "-m", "source")
            sha = smoke.git(source, "rev-parse", "HEAD").decode().strip()
            tree, files = smoke.load_template(source, sha)
            root = Path(tmp) / "fixture"
            smoke.fixture(root, tree, files)
            self.assertEqual(smoke.git(root, "rev-parse", "HEAD^{tree}").decode().strip(), tree)
            before = smoke.snapshot(root)
            self.assertEqual(before, smoke.snapshot(root))
            (root / "untracked.md").write_bytes(b"mutation")
            self.assertNotEqual(before, smoke.snapshot(root))
            (root / "untracked.md").unlink()
            self.assertEqual(before, smoke.snapshot(root))
            raw_head = root / ".git/HEAD"
            original_head = raw_head.read_bytes()
            raw_head.write_bytes(smoke.git(root, "rev-parse", "HEAD"))
            self.assertNotEqual(before, smoke.snapshot(root))
            raw_head.write_bytes(original_head)
            self.assertEqual(before, smoke.snapshot(root))
            hook = root / ".git/hooks/pre-commit"
            hook.parent.mkdir(exist_ok=True)
            hook.write_bytes(b"fixture hook marker\n")
            self.assertNotEqual(before, smoke.snapshot(root))

    @unittest.skipUnless(os.name == "posix", "POSIX root permission semantics")
    def test_root_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "fixture"
            root.mkdir(mode=0o700)
            before = smoke.snapshot(root)
            original = stat.S_IMODE(root.stat().st_mode)
            try:
                root.chmod(0o755 if original != 0o755 else 0o700)
                self.assertNotEqual(before, smoke.snapshot(root))
            finally:
                root.chmod(original)

    @unittest.skipUnless(os.name == "posix", "POSIX fsmonitor hook reproduction")
    def test_fsmonitor_config_and_post_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "fixture"
            root.mkdir()
            smoke.git(root, "init", "--template=", "-b", "main")
            (root / "README.md").write_bytes(b"fixture\n")
            smoke.git(root, "add", ".")
            smoke.git(root, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                      "commit", "-m", "fixture")
            before = smoke.snapshot(root)
            marker = Path(tmp) / "executed"
            hook = Path(tmp) / "monitor"
            # The hook must never be executed by the collector.
            hook.write_text("#!/bin/sh\ntouch '" + str(marker) + "'\n", encoding="utf-8")
            hook.chmod(0o700)
            smoke.git(root, "config", "core.fsmonitor", str(hook))
            smoke.git(root, "status", "--porcelain")
            self.assertFalse(marker.exists())
            with mock.patch.object(smoke, "git", side_effect=AssertionError("untrusted git")):
                self.assertNotEqual(before, smoke.snapshot(root))
            self.assertFalse(marker.exists())

    def test_snapshot_never_invokes_git(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".git").mkdir()
            (root / ".git/config").write_text("untrusted", encoding="utf-8")
            with mock.patch.object(smoke, "git", side_effect=AssertionError("untrusted git")):
                self.assertIn(".git/config", smoke.snapshot(root)["files"])

    def test_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                smoke.fixture(Path(tmp) / "fixture", "0" * 40, {"AGENTS.md": b"entry\n"})

    def test_short_sha_rejected(self):
        with self.assertRaises(ValueError):
            smoke.load_template(Path("."), "abcdef")


if __name__ == "__main__":
    unittest.main()
