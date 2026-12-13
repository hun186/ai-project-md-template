import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import todo


class TodoTests(unittest.TestCase):
    def test_add_and_list_persist(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.json"
            self.assertEqual(todo.main(["--file", str(path), "add", "First task"]), 0)
            self.assertEqual(todo.main(["--file", str(path), "add", "Second task"]), 0)
            self.assertEqual([t["id"] for t in todo.load(path)], [1, 2])
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                todo.main(["--file", str(path), "list"])
            self.assertIn("1: First task [open]", out.getvalue())
            self.assertIn("2: Second task [open]", out.getvalue())

    def test_empty_list_does_not_create_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.json"
            with contextlib.redirect_stdout(io.StringIO()):
                todo.main(["--file", str(path), "list"])
            self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()
