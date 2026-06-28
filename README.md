======================================================================
                  TEXT COMPRESSION STUDIO - README
======================================================================

1. PROJECT OVERVIEW
-------------------
Text Compression Studio is a Python desktop application designed to 
demonstrate and evaluate data compression using two foundational 
lossless algorithms:
- Huffman Coding: A variable-length statistical compression scheme.
- Lempel-Ziv-Welch (LZW): An adaptive dictionary-based sequence scheme.

The application allows users to input text, run the encoding engine, 
view detailed compression statistics (including original/compressed sizes 
and compression ratios), and perform flawless decoding back to the 
original text.

2. CORE FEATURES
----------------
- Standalone execution modules for both Huffman and LZW algorithms.
- Custom GUI built with Tkinter for responsive input and output logging.
- Real-time evaluation metrics displaying:
  * Original text size in characters.
  * Original and compressed size in bits/codes.
  * Precise compression ratio percentage.
- Bit-perfect reconstruction of the source strings upon decoding.

3. PROJECT STRUCTURE
--------------------
- QA.py         : Core Huffman Coding implementation (heap queue & tree navigation).
- ui.py         : Core LZW compression and expansion implementation.
- LZW.py / App  : Main Tkinter graphical user interface and flow controller.

4. SYSTEM REQUIREMENTS
----------------------
- Python 3.13 or higher.
- Built-in Python standard libraries (Tkinter, heapq, collections). No external package dependencies required.

5. HOW TO RUN THE APPLICATION
-----------------------------
1. Download or clone all project files into a single directory.
2. Open a terminal or command prompt in that directory.
3. Execute the main GUI module by running:
   
   python LZW.py

4. Type or paste your text into the input field, select your preferred 
   compression strategy, and click "Encode".
