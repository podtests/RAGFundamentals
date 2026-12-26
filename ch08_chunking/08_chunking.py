"""
CHAPTER 8 - Chunking (splitting).

We can't embed a whole book as one vector - the meaning would get blurred.
So we cut the text into small overlapping pieces called CHUNKS.
"""
import os
from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
PDF_PATH = os.path.join(HERE, "..", "data", "podtest_handbook.pdf")


def split_text(text, chunk_size=500, overlap=100):
    """Cut text into pieces of `chunk_size` characters.
    Every new chunk starts `overlap` characters BEFORE the previous one ended."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= len(text):
            break                      # we reached the end of the text
        start = end - overlap          # step back a little = overlap
    return chunks


# ---- Part A: a tiny example so students can SEE the overlap ----
# demo_text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# print("PART A - alphabet demo (chunk_size=10, overlap=3)")
# for i, chunk in enumerate(split_text(demo_text, chunk_size=10, overlap=3), start=1):
#     print(f"  chunk {i}: {chunk}")
# print("  See how 'HIJ' appears at the end of chunk 1 AND the start of chunk 2.\n")

# ---- Part B: chunk the real PDF ----
reader = PdfReader(PDF_PATH)
all_chunks = []
for page_number, page in enumerate(reader.pages, start=1):
    for chunk in split_text(page.extract_text(), chunk_size=500, overlap=100):
        all_chunks.append({"page": page_number, "text": chunk})

print(f"PART B - the PDF became {len(all_chunks)} chunks")
for i, c in enumerate(all_chunks[:3], start=1):
    print("-" * 70)
    print(f"CHUNK {i}  (page {c['page']}, {len(c['text'])} characters)")
    print(c["text"])

# print("-" * 70)
# print("\nTRY IT: change chunk_size to 150, then to 2000, and see how the chunks change.")
