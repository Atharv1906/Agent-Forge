import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from tools import file_tools


class FileToolsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "workspace"
        patcher = patch.object(file_tools, "WORKSPACE", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_roundtrip_and_overwrite(self):
        file_tools.write_file("nested/hello.py", "hello \u2603")
        self.assertEqual(file_tools.read_file("nested/hello.py"), "hello \u2603")
        self.assertEqual(file_tools.list_files(), ["nested/hello.py"])
        file_tools.write_file("nested/hello.py", "changed")
        self.assertEqual(file_tools.read_file("nested/hello.py"), "changed")

    def test_escape_and_windows_paths(self):
        for path in ["../outside.txt", "C:/outside.txt", "/outside.txt", "file.txt:stream", "", "."]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                file_tools.write_file(path, "blocked")
        self.assertFalse((self.root.parent / "outside.txt").exists())

    def test_missing_and_oversized(self):
        with self.assertRaises(FileNotFoundError):
            file_tools.read_file("missing.txt")
        with self.assertRaises(ValueError):
            file_tools.write_file("large.txt", "x" * (file_tools.MAX_FILE_BYTES + 1))

    def test_external_symlink(self):
        self.root.mkdir()
        outside = self.root.parent / "outside.txt"
        outside.write_text("private")
        try:
            (self.root / "link.txt").symlink_to(outside)
        except OSError:
            self.skipTest("Symlink creation is unavailable on this Windows account")
        with self.assertRaises(ValueError):
            file_tools.read_file("link.txt")
        self.assertEqual(file_tools.list_files(), [])


if __name__ == "__main__":
    unittest.main()
