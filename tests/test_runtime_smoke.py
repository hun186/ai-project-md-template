import importlib.util
import tempfile
from pathlib import Path
import unittest

SPEC = importlib.util.spec_from_file_location(
    "runtime_smoke", Path(__file__).resolve().parents[1] / "tools/runtime_smoke.py")
smoke = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(smoke)


class RuntimeSmokeTests(unittest.TestCase):
    def test_paths(self):
        self.assertEqual(str(smoke.safe_path(".ai/CORE.md")), ".ai/CORE.md")
        for path in ("../secret.md", "/root.md", ".git/config.md", "x.py", "x//a.md"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                smoke.safe_path(path)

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
            raw_head.write_bytes((before["head"] + "\n").encode())
            self.assertNotEqual(before, smoke.snapshot(root))
            raw_head.write_bytes(original_head)
            self.assertEqual(before, smoke.snapshot(root))
            hook = root / ".git/hooks/pre-commit"
            hook.parent.mkdir(exist_ok=True)
            hook.write_bytes(b"fixture hook marker\n")
            self.assertNotEqual(before, smoke.snapshot(root))

    def test_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                smoke.fixture(Path(tmp) / "fixture", "0" * 40, {"AGENTS.md": b"entry\n"})

    def test_short_sha_rejected(self):
        with self.assertRaises(ValueError):
            smoke.load_template(Path("."), "abcdef")


if __name__ == "__main__":
    unittest.main()
