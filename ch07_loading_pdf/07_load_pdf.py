"""
CHAPTER 7 - Step 1 of the pipeline: get text out of the PDF.

We use the `pypdf` library. A PDF is a page-layout format, so we ask the
library to extract the text of every page.
"""
import os
from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
PDF_PATH = os.path.join(HERE, "..", "data", "podtest_handbook.pdf")

reader = PdfReader(PDF_PATH)
print("Number of pages:", len(reader.pages))

pages = []
for number, page in enumerate(reader.pages, start=1):
    text = page.extract_text()
    pages.append({"page": number, "text": text})
    print("-" * 70)
    print(f"PAGE {number}  ({len(text)} characters)")
    print(text[:400], "...")

print("-" * 70)
total = sum(len(p["text"]) for p in pages)
print("Total characters in the document:", total)
print("\nThis is the raw material. In Chapter 8 we cut it into chunks.")
