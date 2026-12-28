class Node:
    def __init__(self, byte=None, frequency=0, left=None, right=None):
        self.byte = byte
        self.frequency = frequency
        self.left = left
        self.right = right

        # Smallest byte in this subtree
        if byte is not None:
            self.min_byte = byte
        else:
            self.min_byte = min(left.min_byte, right.min_byte)

    def is_leaf(self):
        return self.left is None and self.right is None