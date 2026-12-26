# Chapter 5 - The vector database

**Run:** `python ch05_vector_database/05_chroma_basics.py`

## What is it?
A normal database finds rows where `city = 'Pune'` (exact match).
A **vector database** finds items whose vectors are **closest to a given vector**
(similarity match).

It stores three things for every item:

| Field | Example |
|---|---|
| `id` | `"doc3"` |
| `document` (original text) | `"Remote work is allowed up to three days..."` |
| `embedding` (vector) | `[0.12, -0.55, 0.08, ...]` |

## Why not just keep a Python list?
For 5 items a list is fine. For 5 million chunks, comparing the question
against every vector is too slow. Vector databases use smart indexes
(e.g. HNSW) to find neighbours quickly, and they also save data to disk.

## Why ChromaDB?
- Free, open source, runs locally, no server needed
- Installs with one `pip` command
- Very popular for learning and prototypes

(Production alternatives you can mention: FAISS, Qdrant, Weaviate, Pinecone, pgvector.)

## The three operations to remember
```python
collection.add(ids=..., documents=..., embeddings=...)     # store
collection.query(query_embeddings=..., n_results=3)        # search
collection.count()                                         # how many items
```

## About "distance"
Chroma returns a **distance** (smaller = closer = more similar).
With cosine: `distance = 1 - cosine_similarity`. Next chapter explains why.

## What exactly is done in this chapter
The script `05_chroma_basics.py`:
1. Creates an **in-memory** ChromaDB client and a collection set to use cosine comparison.
2. Takes 5 short sentences, embeds them (Chapter 3), and stores text + vector + id with `collection.add(...)`.
3. Embeds three user-style questions and calls `collection.query(...)` to get the 2 closest sentences for each.
4. Prints the matches with their distances. Students see that "vacation days" finds "annual leave", although the words differ.

Because the database is in memory, it vanishes when the script ends. Saving to disk comes in Chapter 9.

## How it connects
- **Previous chapter (4 - Vectors):** vectors are points, and similar meaning means nearby points. The database is the tool that finds nearby points quickly.
- **Next chapter (6 - Semantic meaning and cosine similarity):** here the database quietly used "cosine" to decide what is close. The next chapter opens that black box and shows exactly how the score is calculated.
