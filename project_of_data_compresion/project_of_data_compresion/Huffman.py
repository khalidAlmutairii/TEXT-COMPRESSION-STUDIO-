import heapq
from collections import Counter


class HuffmanNode:
    def __init__(self, char=None, freq=0, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(text):
    frequency = Counter(text)
    heap = []

    for char, freq in frequency.items():
        heapq.heappush(heap, HuffmanNode(char=char, freq=freq))

    if len(heap) == 1:
        only_node = heapq.heappop(heap)
        return HuffmanNode(freq=only_node.freq, left=only_node)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = HuffmanNode(
            freq=left.freq + right.freq,
            left=left,
            right=right
        )

        heapq.heappush(heap, merged)

    return heap[0]


def build_huffman_codes(node, current_code="", codes=None):
    if codes is None:
        codes = {}

    if node is None:
        return codes

    if node.char is not None:
        if current_code == "":
            codes[node.char] = "0"
        else:
            codes[node.char] = current_code
        return codes

    build_huffman_codes(node.left, current_code + "0", codes)
    build_huffman_codes(node.right, current_code + "1", codes)

    return codes


def huffman_encode(text):
    tree = build_huffman_tree(text)
    codes = build_huffman_codes(tree)

    encoded_text = ""

    for char in text:
        encoded_text += codes[char]

    return encoded_text, tree, codes


def huffman_decode(encoded_text, tree):
    decoded_text = ""
    current_node = tree

    if tree.left is not None and tree.right is None and tree.left.char is not None:
        return tree.left.char * len(encoded_text)

    for bit in encoded_text:
        if bit == "0":
            current_node = current_node.left
        else:
            current_node = current_node.right

        if current_node.char is not None:
            decoded_text += current_node.char
            current_node = tree

    return decoded_text