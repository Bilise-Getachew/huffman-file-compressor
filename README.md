# Huffman File Compressor
Python implementation of a Huffman file compressor and decompressor using binary trees and priority queues. DSA group assignment.

## Project Description

This project is a file compression and decompression program implemented using Huffman Coding in Python.

The main purpose of this project is to understand how Huffman Coding works and how data structures such as binary trees and priority queues can be used to compress files.

The program reads a file, calculates the frequency of each byte, builds a Huffman tree and generates binary codes. It can also decompress the compressed file and restore the original content.

## Features

- File compression using Huffman Coding
- File decompression
- Frequency calculation
- Huffman tree construction
- Binary code generation
- Support for text and binary files
- Command-line interface
- Automated testing
- Error handling for invalid compressed files

## Technologies Used

- Python 3
- Binary Tree
- Priority Queue (Heap)
- Dictionary
- File Handling
- Unittest

## Project Structure

```
huffman-file-compressor/
│
├── huffman/
│   ├── __init__.py
│   ├── node.py
│   ├── tree.py
│   ├── compressor.py
│   ├── decompressor.py
│   └── bit_utils.py
│
├── tests/
│   ├── __init__.py
│   ├── generate_test_files.py
│   └── test_huffman.py
│
├── report/
├── main.py
├── README.md
└── .gitignore
```

## How Huffman Coding Works

The program follows these steps:

1. Read the input file.
2. Count the frequency of each byte.
3. Create a leaf node for each unique byte.
4. Insert the nodes into a priority queue.
5. Combine the two nodes with the lowest frequencies.
6. Repeat until only one root node remains.
7. Generate binary codes from the Huffman tree.
8. Encode the original data using the generated codes.
9. Save the encoded data and frequency table in the compressed file.

For decompression, the program reads the frequency table, rebuilds the Huffman tree and uses it to restore the original data.

## How to Run the Project

### Requirements

## Build Instructions

This project is written in Python, so no separate build step is required.

Make sure Python 3 is installed before running the program.

### Compression

Open the terminal inside the project folder and run:

```bash
python main.py compress input.txt output.huf
```

Example:

```bash
python main.py compress banana.txt banana.huf
```

### Decompression

```bash
python main.py decompress output.huf restored.txt
```

Example:

```bash
python main.py decompress banana.huf restored.txt
```

## Testing

We used Python's unittest module to test the program.

To run all the tests:

```bash
python -m unittest discover -s tests -v
```

The tests include:

- Empty files
- Files with repeated characters
- Normal text files
- Binary files
- Large files
- Invalid compressed files
- Compression and decompression verification

## Compression Result

The compression result depends on the size and content of the original file.

Small files may become larger after compression because the compressed file also contains a header and frequency table.

For larger files with repeated characters, Huffman Coding can reduce the file size.

## Conclusion

Through this project, we learned how Huffman Coding works and how binary trees and priority queues can be applied in a real programming problem.

We also learned about binary file handling, testing, debugging and working together using GitHub.
