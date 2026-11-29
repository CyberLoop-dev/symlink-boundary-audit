import tempfile
import unittest
from pathlib import Path
from symlink_boundary_audit.cli import scan

class ScanTests(unittest.TestCase):
    def test_reports_broken_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "broken").symlink_to(root / "missing")
            result = scan(root)
            self.assertEqual(result[0]["status"], "broken")

    def test_does_not_follow_directory_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "root"
            outside = Path(tmp) / "outside"
            root.mkdir(); outside.mkdir()
            (outside / "inner").symlink_to(outside / "missing")
            (root / "external-dir").symlink_to(outside, target_is_directory=True)
            result = scan(root)
            self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()
