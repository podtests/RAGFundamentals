"""
Shared helper functions used by chapters 9, 10 and 11.

Chapters 7 and 8 show you how load_pdf_pages() and split_text() are built.
From chapter 9 onwards we simply import them from here so that the
chapter scripts stay short and focused on ONE new idea.
"""

import os
import ollama
import chromadb
from pypdf import PdfReader

# ---------- Settings (change models here if you like) ----------
CHAT_MODEL = "qwen3.5:9b-mlx"            # the model that writes answers
EMBED_MODEL = "nomic-embed-text"   # the model that turns text into vectors

ROOT = os.path.dirname(os.path.abspath(__file__))
PDF_PATH = os.path.join(ROOT, "data", "podtest_handbook.pdf")
DB_PATH = os.path.join(ROOT, "chroma_db")   # vector database lives in this folder
COLLECTION_NAME = "handbook"


# ---------- Step 1: read the PDF ----------
def load_pdf_pages(pdf_path):
    """Return a list like [{'page': 1, 'text': '...'}, {'page': 2, 'text': '...'}]"""
    reader = PdfReader(pdf_path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        pages.append({"page": number, "text": text})
    return pages


# ---------- Step 2: cut text into chunks ----------
def split_text(text, chunk_size=500, overlap=100):
    """Cut text into pieces of `chunk_size` characters.
    Each piece repeats the last `overlap` characters of the previous one,
    so a sentence cut at the border is still fully present in one chunk."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= len(text):
            break
        start = end - overlap
    return chunks


# ---------- Step 3: text -> vectors ----------
def embed_texts(list_of_texts):
    """Send a list of texts to the embedding model, get back a list of vectors."""
    response = ollama.embed(model=EMBED_MODEL, input=list_of_texts)
    return response["embeddings"]


# ---------- Vector database ----------
def get_client():
    return chromadb.PersistentClient(path=DB_PATH)


# ---------- Step 4: ask the chat model ----------
def ask_llm(prompt):
    response = ollama.chat(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"]


# ======================================================================
# Added for Chapter 12 (web UI). The CLI chapters do not need these,
# but the logic is exactly the same as in Chapters 10 and 11.
# ======================================================================
def retrieve_chunks(question, top_k=3):
    """Chapter 10 as a function: question -> list of the best matching chunks."""
    collection = get_client().get_collection(COLLECTION_NAME)
    question_vector = embed_texts([question])
    result = collection.query(query_embeddings=question_vector, n_results=top_k)

    sources = []
    for i in range(len(result["documents"][0])):
        sources.append({
            "text": result["documents"][0][i],
            "page": result["metadatas"][0][i]["page"],
            "similarity": 1 - result["distances"][0][i],   # distance -> similarity
        })
    return sources


def build_prompt(question, chunks):
    """Chapter 11's prompt as a function: instructions + context + question."""
    context = "\n\n".join(chunks)
    return f"""You are a helpful assistant for company employees.
Answer the question using ONLY the context below.
If the answer is not in the context, reply: "I couldn't find that in the handbook."
Keep the answer short and clear.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:"""


def ask_llm_stream(prompt):
    """Like ask_llm(), but yields the answer piece by piece (typing effect in the UI)."""
    stream = ollama.chat(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": prompt}],
        stream=True,
    )
    for part in stream:
        yield part["message"]["content"]
