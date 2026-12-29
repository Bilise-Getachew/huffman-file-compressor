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
