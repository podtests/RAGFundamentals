"""
CHAPTER 10 - Retrieval: find the chunks that match a question.

Pipeline:  question -> embedding model -> vector -> compare with stored
vectors (cosine) -> top matching chunks.

No LLM is used yet! Retrieval alone is already "semantic search".
"""
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rag_helpers import COLLECTION_NAME, embed_texts, get_client

TOP_K = 3     # how many chunks to fetch

collection = get_client().get_collection(COLLECTION_NAME)
print(f"Database has {collection.count()} chunks. Type 'quit' to stop.\n")

while True:
    question = input("Your question: ").strip()
    if question.lower() in ("quit", "exit", ""):
        break

    # 1. question -> vector (SAME embedding model as the chunks)
    question_vector = embed_texts([question])

    # 2. ask the vector database for the closest chunks
    result = collection.query(query_embeddings=question_vector, n_results=TOP_K)

    # 3. show what we found
    print()
    for rank in range(TOP_K):
        chunk = result["documents"][0][rank]
        distance = result["distances"][0][rank]
        page = result["metadatas"][0][rank]["page"]
        similarity = 1 - distance          # cosine distance -> cosine similarity
        print(f"#{rank + 1}  similarity {similarity:.2f}  (page {page})")
        print(chunk)
        print("-" * 70)
    print()
