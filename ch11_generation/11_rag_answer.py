"""
CHAPTER 11 - The complete RAG pipeline.

question -> embed -> search vector DB -> top chunks
         -> build prompt (question + chunks) -> LLM -> final answer
"""
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rag_helpers import COLLECTION_NAME, embed_texts, get_client, ask_llm

TOP_K = 3
SHOW_PROMPT = True      # set to False to hide the prompt we send to the LLM

collection = get_client().get_collection(COLLECTION_NAME)
print("RAG assistant ready. Ask about the Podtest.in Lab handbook. Type 'quit' to stop.\n")

while True:
    question = input("You: ").strip()
    if question.lower() in ("quit", "exit", ""):
        break

    # ---- R: Retrieval -------------------------------------------------
    question_vector = embed_texts([question])
    result = collection.query(query_embeddings=question_vector, n_results=TOP_K)
    chunks = result["documents"][0]
    pages = [m["page"] for m in result["metadatas"][0]]

    # ---- A: Augmentation (build the prompt) ---------------------------
    context = "\n\n".join(chunks)
    prompt = f"""You are a helpful assistant for company employees.
Answer the question using ONLY the context below.
If the answer is not in the context, reply: "I couldn't find that in the handbook."
Keep the answer short and clear.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:"""

    if SHOW_PROMPT:
        print("\n" + "=" * 20 + " PROMPT SENT TO THE LLM " + "=" * 20)
        print(prompt)
        print("=" * 64)

    # ---- G: Generation ------------------------------------------------
    answer = ask_llm(prompt)
    print("\nAssistant:", answer)
    print("(Sources: handbook pages", sorted(set(pages)), ")\n")
