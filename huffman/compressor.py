import os

from huffman.tree import build_tree, generate_codes

def count_frequencies(data):
    frequencies = {}

    for byte in data:
        if byte in frequencies:
            frequencies[byte] += 1
        else:
            frequencies[byte] = 1

    return frequencies

def pack_bits(data, codes):
    packed = bytearray()

    current_byte = 0
    bit_count = 0

    for byte in data:
        code = codes[byte]

        for bit in code:
            current_byte = (current_byte << 1) | int(bit)
            bit_count += 1

            if bit_count == 8:
                packed.append(current_byte)

                current_byte = 0
                bit_count = 0

    if bit_count > 0:
        current_byte <<= 8 - bit_count
        packed.append(current_byte)

    return packed

def compress(input_path, output_path):
    if os.path.exists(output_path):
        if os.path.samefile(input_path, output_path):
            raise ValueError(
                "Input and output must be different files."
            )

    with open(input_path, "rb") as file:
        data = file.read()

    frequencies = count_frequencies(data)

    root = build_tree(frequencies)

    codes = generate_codes(root)

    with open(output_path, "wb") as file:
        file.write(b"HUF1\n")

        file.write(f"{len(frequencies)}\n".encode("ascii"))

        for byte in sorted(frequencies):
            frequency = frequencies[byte]

            file.write(
                f"{byte} {frequency}\n".encode("ascii")
            )

        if len(frequencies) > 1:
            payload = pack_bits(data, codes)
            file.write(payload)

    original_size = len(data)
    archive_size = os.path.getsize(output_path)

    print("Compression successful.")
    print(f"Original size: {original_size} bytes")
    print(f"Archive size: {archive_size} bytes")

    if original_size == 0:
        print("Space saved: N/A")
    else:
        saved = 100 * (1 - archive_size / original_size)
        print(f"Space saved: {saved:.2f}%")