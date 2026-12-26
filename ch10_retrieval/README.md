# Chapter 10 - Retrieval

**Run:** `python ch10_retrieval/10_retrieval.py`

## What happens when the user types a question
```
"How many holidays do I get?"
        |
        v   embedding model (same one as before)
  [0.03, -0.41, ...]   <- the question as a vector
        |
        v   ChromaDB compares it (cosine) with every stored chunk vector
  Top 3 closest chunks  (with similarity scores)
```

## Live demo ideas (very effective in class)
Try these questions and look at which chunk wins:

| Question | Expected chunk |
|---|---|
| How many holidays do I get? | Leave policy (words differ: "holidays" vs "annual leave") |
| Can I work from home? | Working hours and remote work |
| What do I get if I refer a friend? | Referrals and hiring |
| How long is the notice period? | Resignation |
| Who won the cricket world cup? | Nothing relevant - note the **low** similarity scores |

## Teaching points
- **No LLM was used.** This is pure semantic search.
- `TOP_K` controls how many chunks we fetch. Try 1, 3 and 5.
- Low similarity scores warn you that the document probably does not contain the answer.
- Retrieval quality decides answer quality: *"garbage in, garbage out"* for the LLM.

## Concept
**Retrieval** is the "R" in RAG. Given a question, find the stored chunks whose meaning is closest to it. It is the online counterpart of Chapter 9: Chapter 9 prepared the data, and this chapter searches it.

## What exactly is done in this chapter
The script `10_retrieval.py`:
1. Opens the saved database with `get_collection(...)` (no PDF reading and no re-embedding).
2. Asks the user for a question in a loop.
3. Embeds the question with the **same** embedding model.
4. Calls `collection.query(...)` to get the `TOP_K` closest chunks.
5. Converts each distance to a similarity score (`1 - distance`) and prints the chunk, score and page number.

The chat model is **not** used in this chapter.

## How it connects
- **Previous chapter (9 - Embed and store):** built the `chroma_db` that is searched here. Chapters 3, 5 and 6 explain why the search works.
- **Next chapter (11 - Generation):** takes these retrieved chunks, puts them in a prompt and lets the LLM write a proper answer. This is the last piece of RAG.
