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
