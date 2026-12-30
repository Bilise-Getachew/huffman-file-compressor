
import os


def generate_test_files():
    # Get the location of this Python file
    tests_dir = os.path.dirname(os.path.abspath(__file__))

    # Create test_files inside the tests folder
    folder = os.path.join(tests_dir, "test_files")

    if not os.path.exists(folder):
        os.makedirs(folder)

    # Empty file
    f = open(folder + "/empty.txt", "wb")
    f.write(b"")
    f.close()

    # Single repeated character
    f = open(folder + "/single.txt", "wb")
    f.write(b"A" * 1000)
    f.close()

    # Simple text
    f = open(folder + "/banana.txt", "wb")
    f.write(b"BANANA")
    f.close()

    # Equal frequency characters
    f = open(folder + "/abcd.txt", "wb")
    f.write(b"ABCD")
    f.close()

    # All 256 possible byte values
    f = open(folder + "/all_bytes.bin", "wb")
    f.write(bytes(range(256)))
    f.close()

    # Large repeated text
    f = open(folder + "/large.txt", "wb")
    f.write(b"BANANA" * 1000)
    f.close()

    # Normal text
    f = open(folder + "/normal.txt", "wb")
    f.write(b"Hello, this is a Huffman compression test.")
    f.close()

    # One byte
    f = open(folder + "/one_byte.txt", "wb")
    f.write(b"A")
    f.close()

    # Two different bytes
    f = open(folder + "/two_bytes.txt", "wb")
    f.write(b"AB")
    f.close()

    # Alternating characters
    f = open(folder + "/alternating.txt", "wb")
    f.write(b"AB" * 100)
    f.close()

    # Different character frequencies
    f = open(folder + "/different_frequency.txt", "wb")
    f.write(b"A" * 100 + b"B" * 10 + b"C")
    f.close()

    # Null bytes
    f = open(folder + "/null_bytes.bin", "wb")
    f.write(b"\x00" * 100)
    f.close()

    # Maximum byte value
    f = open(folder + "/max_bytes.bin", "wb")
    f.write(b"\xff" * 100)
    f.close()

    # Unicode text
    f = open(folder + "/unicode.txt", "wb")
    f.write("ሰላም ኢትዮጵያ 😊 café".encode("utf-8"))
    f.close()

    # Spaces, tabs and newlines
    f = open(folder + "/whitespace.txt", "wb")
    f.write(b"   \n\t\n   \t")
    f.close()

    # Exactly 8 encoded bits
    f = open(folder + "/exact_boundary.txt", "wb")
    f.write(b"ABABABAB")
    f.close()

    # 9 encoded bits requiring padding
    f = open(folder + "/padding.txt", "wb")
    f.write(b"ABABABABA")
    f.close()

    # Random binary data
    f = open(folder + "/random.bin", "wb")
    f.write(os.urandom(10000))
    f.close()

    print("All test files generated successfully.")


if __name__ == "__main__":
    generate_test_files()
