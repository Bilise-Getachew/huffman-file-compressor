import sys

from huffman.compressor import compress
from huffman.decompressor import decompress


def main():
    if len(sys.argv) != 4:
        print("Usage: python main.py compress input_file output_file")
        print("Usage: python main.py decompress input_file output_file")
        return

    operation = sys.argv[1]
    input_file = sys.argv[2]
    output_file = sys.argv[3]

    try:
        if operation == "compress":
            compress(input_file, output_file)

        elif operation == "decompress":
            decompress(input_file, output_file)

        else:
            print("Error: Use compress or decompress.")
            sys.exit(1)

    except (OSError, ValueError) as error:
        print("Error:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()