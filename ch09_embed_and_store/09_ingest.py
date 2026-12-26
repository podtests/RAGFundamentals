"""
CHAPTER 9 - Embed every chunk and store it in the vector database.

This is the OFFLINE part of RAG: run it once per document.
Pipeline:  PDF -> pages -> chunks -> vectors -> ChromaDB (saved on disk)
"""
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rag_helpers import (PDF_PATH, DB_PATH, COLLECTION_NAME,
                         load_pdf_pages, split_text, embed_texts, get_client)

# 1. Read the PDF (Chapter 7)
pages = load_pdf_pages(PDF_PATH)
print("Loaded", len(pages), "pages")

# 2. Split into chunks (Chapter 8)
ids, texts, metadatas = [], [], []
for page in pages:
    for number, chunk in enumerate(split_text(page["text"]), start=1):
        ids.append(f"page{page['page']}_chunk{number}")
        texts.append(chunk)
        metadatas.append({"page": page["page"]})
print("Created", len(texts), "chunks")

# 3. Turn every chunk into a vector (Chapter 3)
print("Embedding chunks... (this can take a few seconds)")
vectors = embed_texts(texts)
print("Each vector has", len(vectors[0]), "numbers")

# 4. Store in the vector database (Chapter 5)
client = get_client()
try:
    client.delete_collection(COLLECTION_NAME)   # start fresh if we ran before
except Exception:
    pass
collection = client.create_collection(COLLECTION_NAME, metadata={"hnsw:space": "cosine"})
collection.add(ids=ids, documents=texts, embeddings=vectors, metadatas=metadatas)

print(f"\nDone! Stored {collection.count()} chunks in the database folder:")
print(" ", DB_PATH)
print("You can now run Chapter 10.")
