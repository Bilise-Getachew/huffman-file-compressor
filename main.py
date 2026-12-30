import sys

from huffman.compressor import compress
from huffman.decompressor import decompress


def usage():
    print("Usage:")
    print("  python main.py compress <input_file> <output_file>")
    print("  python main.py decompress <input_file> <output_file>")


def main():
    if len(sys.argv) != 4:
        usage()
        return

    command, src, dst = sys.argv[1:]

    try:
        if command == "compress":
            compress(src, dst)
        elif command == "decompress":
            decompress(src, dst)
        else:
            print(f"Unknown command '{command}'. Expected 'compress' or 'decompress'.")
            sys.exit(1)
    except (OSError, ValueError) as err:
        print(f"Error: {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()