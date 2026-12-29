import os

from huffman.tree import build_tree


def read_header(file):
    # Check the archive signature
    if file.readline() != b"HUF1\n":
        raise ValueError("Invalid HUF1 signature.")

    count_line = file.readline()
    if not count_line.endswith(b"\n") or not count_line[:-1].isdigit():
        raise ValueError("Invalid distinct byte count.")

    count = int(count_line)
    if count > 256:
        raise ValueError("Too many distinct bytes.")

    frequencies = {}
    previous_byte = -1

    # Read one frequency table entry at a time
    for _ in range(count):
        line = file.readline()

        if not line.endswith(b"\n"):
            raise ValueError("Missing frequency table entry.")

        parts = line[:-1].split(b" ")
        if len(parts) != 2 or not all(part.isdigit() for part in parts):
            raise ValueError("Invalid frequency table entry.")

        byte = int(parts[0])
        frequency = int(parts[1])

        if byte > 255 or byte <= previous_byte or frequency <= 0:
            raise ValueError("Invalid frequency table entry.")

        frequencies[byte] = frequency
        previous_byte = byte

    return frequencies


def decompress(input_path, output_path):
    # Keep the original archive unchanged
    if os.path.exists(output_path):
        if os.path.samefile(input_path, output_path):
            raise ValueError("Input and output must be different files.")

    with open(input_path, "rb") as file:
        frequencies = read_header(file)
        payload = file.read()

    root = build_tree(frequencies)
    expected_size = sum(frequencies.values())
    restored = bytearray()

    if len(frequencies) == 1:
        # A single distinct byte needs no payload
        byte = root.byte
        restored = bytearray([byte]) * expected_size

    elif len(frequencies) > 1:
        node = root

        # Read each byte from the most significant bit
        for packed_byte in payload:
            for shift in range(7, -1, -1):
                bit = (packed_byte >> shift) & 1

                if bit == 0:
                    node = node.left
                else:
                    node = node.right

                # Write the byte when we reach a leaf
                if node.is_leaf():
                    restored.append(node.byte)
                    node = root

                    if len(restored) == expected_size:
                        break

            if len(restored) == expected_size:
                break

    # Do not write a partial restoration
    if len(restored) != expected_size:
        raise ValueError("Payload ended before all bytes were decoded.")

    with open(output_path, "wb") as file:
        file.write(restored)

    print("Decompression successful.")
    print(f"Restored size: {len(restored)} bytes")