import os
import shutil
import subprocess
import sys
import unittest

from tests.generate_test_files import generate_test_files
from huffman.compressor import count_frequencies
from huffman.tree import build_tree, generate_codes

class TestHuffman(unittest.TestCase):

    def setUp(self):
        # Generate test files
        generate_test_files()

        # Get the project folder
        tests_dir = os.path.dirname(os.path.abspath(__file__))
        self.project_dir = os.path.dirname(tests_dir)
        self.test_folder = os.path.join(tests_dir, "test_files")

        # Create a temporary folder
        self.temp_dir = os.path.join(tests_dir, "temp_out")

        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

        os.makedirs(self.temp_dir)

        self.compressed = os.path.join(self.temp_dir, "compressed.huf")
        self.restored = os.path.join(self.temp_dir, "restored.txt")

    def tearDown(self):
        # Delete the temporary folder after testing
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def run_command(self, action, input_file, output_file):
        main = os.path.join(self.project_dir, "main.py")

        return subprocess.run(
            [sys.executable, main, action, input_file, output_file],
            capture_output=True,
            text=True
        )

    def read_bytes(self, filename):
        with open(filename, "rb") as file:
            return file.read()

    def write_bytes(self, filename, data):
        with open(filename, "wb") as file:
            file.write(data)

    def check_compression(self, filename):
        original = os.path.join(self.test_folder, filename)

        # Compress the file
        result = self.run_command("compress", original, self.compressed)

        self.assertEqual(result.returncode, 0)
        self.assertTrue(os.path.exists(self.compressed))

        # Decompress the file
        result = self.run_command("decompress", self.compressed, self.restored)

        self.assertEqual(result.returncode, 0)
        self.assertTrue(os.path.exists(self.restored))

        # Check if both files have the same content
        original_data = self.read_bytes(original)
        restored_data = self.read_bytes(self.restored)

        self.assertEqual(original_data, restored_data)

    def test_empty_file(self):
        self.check_compression("empty.txt")

        # Empty file should have only a header
        self.assertEqual(os.path.getsize(self.compressed), 7)

    def test_single_character(self):
        self.check_compression("single.txt")

        # Check the header for 1000 A characters
        data = self.read_bytes(self.compressed)

        self.assertEqual(data, b"HUF1\n1\n65 1000\n")

    def test_banana(self):
        self.check_compression("banana.txt")

        # Check the compressed file size
        self.assertEqual(os.path.getsize(self.compressed), 24)

        data = self.read_bytes(self.compressed)

        # Check the header
        self.assertEqual(data[:-2], b"HUF1\n3\n65 3\n66 1\n78 2\n")

        # Check the encoded data
        self.assertEqual(data[-2:], bytes([0x9B, 0x00]))

    def test_abcd(self):
        self.check_compression("abcd.txt")

        data = self.read_bytes(self.compressed)

        # Check the last byte
        self.assertEqual(data[-1:], bytes([0x1B]))

    def test_all_bytes(self):
        self.check_compression("all_bytes.bin")

    def test_large_file(self):
        self.check_compression("large.txt")

        # Check if the file size is reduced
        self.assertLess(os.path.getsize(self.compressed), 6000)

    def test_normal_text(self):
        self.check_compression("normal.txt")

    def test_one_byte(self):
        self.check_compression("one_byte.txt")

    def test_two_bytes(self):
        self.check_compression("two_bytes.txt")

    def test_alternating_characters(self):
        self.check_compression("alternating.txt")

    def test_different_frequencies(self):
        self.check_compression("different_frequency.txt")

    def test_null_bytes(self):
        self.check_compression("null_bytes.bin")

    def test_max_bytes(self):
        self.check_compression("max_bytes.bin")

    def test_unicode(self):
        self.check_compression("unicode.txt")

    def test_whitespace(self):
        self.check_compression("whitespace.txt")

    def test_random_binary(self):
        self.check_compression("random.bin")

    def test_exact_boundary(self):
        self.check_compression("exact_boundary.txt")

        # 8 bits should require exactly one payload byte
        data = self.read_bytes(self.compressed)

        self.assertEqual(data[-1:], bytes([0x55]))

    def test_padding(self):
        self.check_compression("padding.txt")

        # 9 bits should require two payload bytes
        data = self.read_bytes(self.compressed)

        self.assertEqual(
            data[-2:],
            bytes([0xAA, 0x80])
        )

    def test_frequency_count(self):
        data = b"BANANA"
        frequencies = count_frequencies(data)
        expected = {
            65: 3,
            66: 1,
            78: 2
        }
        self.assertEqual(frequencies, expected)

    def test_root_frequency(self):
        data = b"BANANA"
        frequencies = count_frequencies(data)
        root = build_tree(frequencies)

        self.assertEqual(root.frequency, len(data))

    def test_prefix_free_codes(self):
        data = b"BANANA"
        frequencies = count_frequencies(data)
        root = build_tree(frequencies)
        codes = generate_codes(root)
        values = list(codes.values())

        for i in range(len(values)):
            for j in range(len(values)):
                if i != j:
                    self.assertFalse(
                        values[j].startswith(values[i])
                    )

    def test_shorter_code_for_frequent_byte(self):
        data = b"A" * 100 + b"B" * 10 + b"C"
        frequencies = count_frequencies(data)
        root = build_tree(frequencies)
        codes = generate_codes(root)

        self.assertLessEqual(
            len(codes[65]),
            len(codes[66])
        )

        self.assertLessEqual(
            len(codes[66]),
            len(codes[67])
        )

    def test_leaf_count(self):
        data = b"BANANA"
        frequencies = count_frequencies(data)
        root = build_tree(frequencies)

        def count_leaves(node):
            if node is None:
                return 0
            if node.is_leaf():
                return 1
            return (
                count_leaves(node.left)
                + count_leaves(node.right)
            )

        self.assertEqual(
            count_leaves(root),
            len(frequencies)
        )

    def test_total_node_count(self):
        data = b"BANANA"
        frequencies = count_frequencies(data)
        root = build_tree(frequencies)

        def count_nodes(node):
            if node is None:
                return 0
            return (
                1
                + count_nodes(node.left)
                + count_nodes(node.right)
            )

        distinct_bytes = len(frequencies)
        self.assertEqual(
            count_nodes(root),
            2 * distinct_bytes - 1
        )

    def test_empty_tree(self):
        root = build_tree({})
        self.assertIsNone(root)

    def test_single_node_tree(self):
        frequencies = {65: 1000}
        root = build_tree(frequencies)

        self.assertTrue(root.is_leaf())
        self.assertEqual(root.byte, 65)
        self.assertEqual(root.frequency, 1000)

    def test_invalid_signature(self):
        # Create a file with an incorrect signature
        self.write_bytes(self.compressed, b"BAD1\n0\n")
        result = self.run_command("decompress", self.compressed, self.restored)

        self.assertNotEqual(result.returncode, 0)

    def test_missing_entry(self):
        # Create a file with an incomplete header
        self.write_bytes(self.compressed, b"HUF1\n2\n65 3\n")
        result = self.run_command("decompress", self.compressed, self.restored)

        self.assertNotEqual(result.returncode, 0)

    def test_truncated_payload(self):
        original = os.path.join(self.test_folder, "banana.txt")

        # Compress the file
        result = self.run_command("compress", original, self.compressed)
        self.assertEqual(result.returncode, 0)

        # Remove the last byte from the compressed file
        data = self.read_bytes(self.compressed)

        self.write_bytes(self.compressed, data[:-1])

        # Decompression should fail
        result = self.run_command("decompress", self.compressed, self.restored)
        self.assertNotEqual(result.returncode, 0)

    def test_empty_archive(self):
        self.write_bytes(self.compressed, b"")

        result = self.run_command(
            "decompress",
            self.compressed,
            self.restored
        )
        self.assertNotEqual(result.returncode, 0)

    def test_incomplete_signature(self):
        self.write_bytes(self.compressed, b"HU")

        result = self.run_command(
            "decompress",
            self.compressed,
            self.restored
        )
        self.assertNotEqual(result.returncode, 0)

    def test_missing_frequency_count(self):
        self.write_bytes(self.compressed, b"HUF1\n")

        result = self.run_command(
            "decompress",
            self.compressed,
            self.restored
        )
        self.assertNotEqual(result.returncode, 0)

    def test_too_many_distinct_bytes(self):
        self.write_bytes(
            self.compressed,
            b"HUF1\n257\n"
        )

        result = self.run_command(
            "decompress",
            self.compressed,
            self.restored
        )
        self.assertNotEqual(result.returncode, 0)

    def test_invalid_byte_value(self):
        self.write_bytes(
            self.compressed,
            b"HUF1\n1\n256 10\n"
        )

        result = self.run_command(
            "decompress",
            self.compressed,
            self.restored
        )
        self.assertNotEqual(result.returncode, 0)

    def test_zero_frequency(self):
        self.write_bytes(
            self.compressed,
            b"HUF1\n1\n65 0\n"
        )

        result = self.run_command(
            "decompress",
            self.compressed,
            self.restored
        )
        self.assertNotEqual(result.returncode, 0)

    def test_duplicate_byte_entry(self):
        self.write_bytes(
            self.compressed,
            b"HUF1\n2\n65 10\n65 5\n"
        )

        result = self.run_command(
            "decompress",
            self.compressed,
            self.restored
        )
        self.assertNotEqual(result.returncode, 0)

    def test_unsorted_frequency_table(self):
        self.write_bytes(
            self.compressed,
            b"HUF1\n2\n66 10\n65 5\n"
        )

        result = self.run_command(
            "decompress",
            self.compressed,
            self.restored
        )
        self.assertNotEqual(result.returncode, 0)

    def test_missing_input_file(self):
        missing = os.path.join(
            self.temp_dir,
            "missing.txt"
        )

        result = self.run_command(
            "compress",
            missing,
            self.compressed
        )
        self.assertNotEqual(result.returncode, 0)

    def show_statistics(self, filename):
        original = os.path.join(
            self.test_folder,
            filename
        )
        original_size = os.path.getsize(original)
        compressed_size = os.path.getsize(
            self.compressed
        )

        print("\nFile:", filename)
        print("Original size:", original_size, "bytes")
        print("Compressed size:", compressed_size, "bytes")

        if original_size == 0:
            print("Space saved: N/A")
        else:
            saved = (
                (original_size - compressed_size)
                / original_size
            ) * 100

            print("Space saved:", round(saved, 2), "%")

    def test_compression_comparison(self):
        files = [
            "banana.txt",
            "single.txt",
            "alternating.txt",
            "normal.txt",
            "large.txt",
            "random.bin",
            "all_bytes.bin"
        ]

        for filename in files:
            with self.subTest(filename=filename):
                self.check_compression(filename)
                self.show_statistics(filename)

    def test_small_file_overhead(self):
        self.check_compression("banana.txt")

        original = os.path.join(
            self.test_folder,
            "banana.txt"
        )
        self.assertGreater(
            os.path.getsize(self.compressed),
            os.path.getsize(original)
        )

    def test_repeated_data_compression(self):
        self.check_compression("large.txt")

        original = os.path.join(
            self.test_folder,
            "large.txt"
        )
        self.assertLess(
            os.path.getsize(self.compressed),
            os.path.getsize(original)
        )

    def test_empty_file_statistics(self):
        self.check_compression("empty.txt")

        original = os.path.join(
            self.test_folder,
            "empty.txt"
        )

        self.assertEqual(os.path.getsize(original), 0)
        self.assertEqual(
            os.path.getsize(self.compressed),
            7
        )

if __name__ == "__main__":
    unittest.main()