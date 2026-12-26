"""
CHAPTER 5 - What is a vector database? (using ChromaDB)

A vector database stores   text + its vector   and can quickly answer:
    "which stored vectors are closest to this new vector?"

We use an IN-MEMORY database here (disappears when the script ends).
In Chapter 9 we will save to disk.
"""
import chromadb
import ollama

EMBED_MODEL = "nomic-embed-text"

# 1. Create the database and a collection (think: a table)
client = chromadb.Client()
collection = client.create_collection(
    name="demo",
    metadata={"hnsw:space": "cosine"},   # compare vectors with cosine (Chapter 6)
)

# 2. Our tiny "knowledge base"
documents = [
    "Employees receive 24 days of paid annual leave every year.",
    "The office cafeteria serves free fruit and snacks every day.",
    "Laptops are replaced every three years.",
    "Remote work is allowed up to three days per week.",
    "Health insurance covers the employee and immediate family.",
]

# 3. Convert every document to a vector and store everything
vectors = ollama.embed(model=EMBED_MODEL, input=documents)["embeddings"]

collection.add(
    ids=["doc0", "doc1", "doc2", "doc3", "doc4"],   # every item needs a unique id
    documents=documents,                             # the original text
    embeddings=vectors,                              # its vector
)
print("Stored", collection.count(), "documents in the vector database.\n")

# 4. Search!
queries = [
    "How many vacation days do I get?",
    "Can I work from my home?",
    "Is there anything free to eat at work?",
]

for query in queries:
    query_vector = ollama.embed(model=EMBED_MODEL, input=query)["embeddings"]
    result = collection.query(query_embeddings=query_vector, n_results=2)

    print("QUERY:", query)
    for text, dist in zip(result["documents"][0], result["distances"][0]):
        print(f"   distance {dist:.3f}  ->  {text}")
    print()

print("Notice: the matching documents do NOT share the same words as the query")
print("(e.g. 'vacation' vs 'annual leave'). The database searched by MEANING.")
