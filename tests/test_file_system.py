import unittest
from unittest.mock import patch
from tools.filesystem import (
    read_file,
    list_files,
    WORKSPACE,
    write_file,
    edit_file,
    delete_file
)

class TestFileSystem(unittest.TestCase):

    def test_list_files(self):
        result = list_files(WORKSPACE)
        self.assertIsInstance(result, list)

    def test_read_file(self):
        result = read_file("README.md")
        self.assertIsInstance(result, str)

    def test_read_invalid_file(self):
        with self.assertRaises(ValueError):
            read_file("invalid_file.txt")

    def test_path_traversal(self):
        with self.assertRaises(ValueError):
            read_file("../../secret.txt")
    

    @patch("tools.filesystem.request_approval", return_value=True)
    def test_write_file(self,mock_approval):
        test_path = "test_write.txt"
        file_path = WORKSPACE / test_path

        if file_path.exists():
            file_path.unlink()

        result = write_file(test_path, "Hello Agent")

        self.assertTrue(file_path.exists())
        file_path.unlink()

    @patch("tools.filesystem.request_approval", return_value=True)
    def test_edit_file(self,mock_approval):
        # Create a dedicated test file
        test_file = WORKSPACE / "test_edit.txt"
        test_file.write_text("Hello Python", encoding="utf-8")

        result = edit_file(
            "test_edit.txt",
            "Hello Python",
            "Hello AI"
        )
        

        self.assertEqual(
            read_file("test_edit.txt"),
            "Hello AI"
        )
        test_path = "test_edit.txt"
        file_path = WORKSPACE / test_path
        file_path.unlink()


    @patch("tools.filesystem.request_approval", return_value=True)
    def test_delete_file(self,mock_approval):
        test_file = WORKSPACE / "test_delete.txt"
        test_file.write_text("Temporary content", encoding="utf-8")

        result = delete_file("test_delete.txt")

        self.assertFalse(test_file.exists())


if __name__ == "__main__":
    unittest.main()