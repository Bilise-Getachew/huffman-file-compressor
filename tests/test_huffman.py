import os
import shutil
import subprocess
import sys
import unittest

from tests.generate_test_files import generate_test_files


class TestHuffman(unittest.TestCase):

    def setUp(self):
        generate_test_files()

        # Figure out where the project root is
        tests_dir = os.path.dirname(os.path.abspath(__file__))
        self.project_dir = os.path.dirname(tests_dir)
        self.test_folder = os.path.join(tests_dir, "test_files")

        # Make a temporary output folder for each test
        self.temp_dir = os.path.join(tests_dir, "temp_out")
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
        os.makedirs(self.temp_dir)

        self.compressed = os.path.join(self.temp_dir, "compressed.huf")
        self.restored = os.path.join(self.temp_dir, "restored.txt")

    def tearDown(self):
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def run_command(self, action, input_file, output_file):
        main_py = os.path.join(self.project_dir, "main.py")
        return subprocess.run(
            [sys.executable, main_py, action, input_file, output_file],
            capture_output=True,
            text=True
        )

    def read_bytes(self, path):
        f = open(path, "rb")
        data = f.read()
        f.close()
        return data

    def write_bytes(self, path, data):
        f = open(path, "wb")
        f.write(data)
        f.close()

    def check_compression(self, filename):
        original = os.path.join(self.test_folder, filename)

        # Compress the original file
        result = self.run_command("compress", original, self.compressed)
        self.assertEqual(result.returncode, 0)
        self.assertTrue(os.path.exists(self.compressed))

        # Decompress the compressed file
        result = self.run_command("decompress", self.compressed, self.restored)
        self.assertEqual(result.returncode, 0)
        self.assertTrue(os.path.exists(self.restored))

        # Compare original and restored content
        self.assertEqual(self.read_bytes(original), self.read_bytes(self.restored))

    def test_empty_file(self):
        self.check_compression("empty.txt")
        self.assertEqual(os.path.getsize(self.compressed), 7)

    def test_single_character(self):
        self.check_compression("single.txt")

    def test_banana(self):
        self.check_compression("banana.txt")
        self.assertEqual(os.path.getsize(self.compressed), 24)

        data = self.read_bytes(self.compressed)
        self.assertEqual(data[-2:], bytes([0x9B, 0x00]))

    def test_abcd(self):
        self.check_compression("abcd.txt")

        data = self.read_bytes(self.compressed)
        self.assertEqual(data[-1:], bytes([0x1B]))

    def test_all_bytes(self):
        self.check_compression("all_bytes.bin")

    def test_large_file(self):
        self.check_compression("large.txt")
        self.assertLess(os.path.getsize(self.compressed), 6000)

    def test_normal_text(self):
        self.check_compression("normal.txt")

    def test_invalid_signature(self):
        self.write_bytes(self.compressed, b"BAD1\n0\n")
        result = self.run_command("decompress", self.compressed, self.restored)
        self.assertNotEqual(result.returncode, 0)

    def test_missing_entry(self):
        self.write_bytes(self.compressed, b"HUF1\n2\n65 3\n")
        result = self.run_command("decompress", self.compressed, self.restored)
        self.assertNotEqual(result.returncode, 0)

    def test_truncated_payload(self):
        original = os.path.join(self.test_folder, "banana.txt")

        result = self.run_command("compress", original, self.compressed)
        self.assertEqual(result.returncode, 0)

        # Remove the last byte
        data = self.read_bytes(self.compressed)
        self.write_bytes(self.compressed, data[:-1])

        result = self.run_command("decompress", self.compressed, self.restored)
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()