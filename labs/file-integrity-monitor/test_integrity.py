import tempfile
import unittest
from pathlib import Path
from integrity import manifest, compare

class Tests(unittest.TestCase):
    def test_detect_changes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p/"old.txt").write_text("old")
            (p/"changed.txt").write_text("first")
            before = manifest(p)
            (p/"old.txt").unlink()
            (p/"changed.txt").write_text("second")
            (p/"added.txt").write_text("new")
            self.assertEqual(compare(before,manifest(p)), {"added":["added.txt"],"removed":["old.txt"],"changed":["changed.txt"]})
    def test_no_changes(self):
        self.assertEqual(compare({"x":"a"},{"x":"a"}), {"added":[],"removed":[],"changed":[]})
    def test_nested_path(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            (p/"nested").mkdir()
            (p/"nested"/"example.txt").write_text("content")
            self.assertIn("nested/example.txt",manifest(p))
    def test_symlink_ignored(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            (p/"target").write_text("content")
            try:
                (p/"link").symlink_to(p/"target")
            except (OSError, NotImplementedError):
                self.skipTest("symlinks unavailable")
            self.assertNotIn("link",manifest(p))

if __name__ == "__main__":
    unittest.main()
