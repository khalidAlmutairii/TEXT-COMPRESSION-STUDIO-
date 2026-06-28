import tkinter as tkier
from tkinter import messagebox

from Huffman import huffman_encode, huffman_decode
from LZW import lzw_encode, lzw_decode


class App:
    def __init__(self, theRoot):
        self.theRoot = theRoot
        self.theRoot.title("Text Compression Studio")

        self.m = tkier.StringVar(value="Huffman")

        self.data = None
        self.code = None
        self.last_method = None

        tkier.Label(theRoot, text="Text to encode").pack()

        self.textInput = tkier.Text(theRoot, height=5, width=70)
        self.textInput.pack()

        tkier.Label(theRoot, text="Choose Compression Method").pack()

        tkier.Radiobutton(
            theRoot,
            text="Huffman",
            variable=self.m,
            value="Huffman"
        ).pack()

        tkier.Radiobutton(
            theRoot,
            text="LZW",
            variable=self.m,
            value="LZW"
        ).pack()

        tkier.Button(theRoot, text="Encode", command=self.encode).pack()
        tkier.Button(theRoot, text="Decode", command=self.decode).pack()
        tkier.Button(theRoot, text="Clear", command=self.clearing).pack()

        tkier.Label(theRoot, text="Output").pack()

        self.textout = tkier.Text(theRoot, height=18, width=90)
        self.textout.pack()

    def encode(self):
        text = self.textInput.get("1.0", "end-1c")

        if text.strip() == "":
            messagebox.showwarning("Empty Input", "Please enter text first.")
            return

        method = self.m.get()
        self.last_method = method

        self.textout.delete("1.0", "end")

        original_size = len(text)

        if method == "Huffman":
            encoded_text, tree, codes = huffman_encode(text)

            self.data = encoded_text
            self.code = tree

            compressed_size = len(encoded_text)
            original_bits = original_size * 8

            compression_ratio = (1 - (compressed_size / original_bits)) * 100

            self.textout.insert("end", "Method: Huffman Coding\n\n")

            self.textout.insert("end", "Encoded Data:\n")
            self.textout.insert("end", encoded_text + "\n\n")

            self.textout.insert("end", "Huffman Codes:\n")

            for char, code in codes.items():
                self.textout.insert("end", f"{repr(char)} : {code}\n")

            self.textout.insert("end", "\nStatistics:\n")
            self.textout.insert("end", f"Original Size: {original_size} characters\n")
            self.textout.insert("end", f"Original Size in Bits: {original_bits} bits\n")
            self.textout.insert("end", f"Compressed Size: {compressed_size} bits\n")
            self.textout.insert("end", f"Compression Ratio: {compression_ratio:.2f}%\n")

        elif method == "LZW":
            compressed_codes = lzw_encode(text)

            self.data = compressed_codes
            self.code = None

            compressed_size = len(compressed_codes)

            compression_ratio = (1 - (compressed_size / original_size)) * 100

            self.textout.insert("end", "Method: LZW Compression\n\n")

            self.textout.insert("end", "Encoded Data:\n")
            self.textout.insert("end", str(compressed_codes) + "\n\n")

            self.textout.insert("end", "Statistics:\n")
            self.textout.insert("end", f"Original Size: {original_size} characters\n")
            self.textout.insert("end", f"Compressed Size: {compressed_size} codes\n")
            self.textout.insert("end", f"Compression Ratio: {compression_ratio:.2f}%\n")

    def decode(self):
        if self.data is None:
            messagebox.showwarning(
                "No Data",
                "Please encode text first before decoding."
            )
            return

        try:
            if self.last_method == "Huffman":
                decoded_text = huffman_decode(self.data, self.code)

            elif self.last_method == "LZW":
                decoded_text = lzw_decode(self.data)

            else:
                messagebox.showerror("Error", "Unknown compression method.")
                return

            self.textout.insert("end", "\nDecoded Text:\n")
            self.textout.insert("end", decoded_text + "\n")

        except Exception as e:
            messagebox.showerror("Decode Error", str(e))

    def clearing(self):
        self.textInput.delete("1.0", "end")
        self.textout.delete("1.0", "end")

        self.data = None
        self.code = None
        self.last_method = None


TheRoot = tkier.Tk()
App(TheRoot)
TheRoot.mainloop()