import heapq

from huffman.node import Node


def build_tree(frequencies):
    heap = []

    # Create a leaf for every distinct byte
    for byte, frequency in frequencies.items():
        node = Node(byte, frequency)

        heapq.heappush(
            heap,
            (node.frequency, node.min_byte, node)
        )

    # Empty input
    if not heap:
        return None

    # Merge the two lowest-frequency nodes
    while len(heap) > 1:
        _, _, left = heapq.heappop(heap)
        _, _, right = heapq.heappop(heap)

        parent = Node(
            frequency=left.frequency + right.frequency,
            left=left,
            right=right
        )

        heapq.heappush(
            heap,
            (parent.frequency, parent.min_byte, parent)
        )

    return heap[0][2]


def generate_codes(root):
    codes = {}

    def traverse(node, code):
        if node is None:
            return

        if node.is_leaf():
            codes[node.byte] = code
            return

        traverse(node.left, code + "0")
        traverse(node.right, code + "1")

    traverse(root, "")

    return codes