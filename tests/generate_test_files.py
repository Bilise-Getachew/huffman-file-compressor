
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

    print("All test files generated successfully.")


if __name__ == "__main__":
    generate_test_files()
