# Chapter 8 - Chunking

**Run:** `python ch08_chunking/08_chunking.py`

## Why chunk?
1. **Precision.** One vector for a 50-page PDF is a blurry average of everything.
   One vector per small chunk captures one specific idea.
2. **Fits the context window.** We send only the best few chunks to the LLM.
3. **Embedding models have an input limit.**

## Why overlap?
Without overlap, a sentence can be cut in half at a boundary and neither chunk
makes sense. Overlap repeats a little text at the border so ideas stay whole.

```
Chunk 1: [-------------------------|overlap]
Chunk 2:                  [overlap|-------------------------]
```

## Choosing the size (great discussion topic)
| Chunk too small (e.g. 100 chars) | Chunk too big (e.g. 5000 chars) |
|---|---|
| Loses context ("it", "this policy" - which one?) | Many topics mixed, blurry meaning |
| Many chunks to store | Wastes the LLM's context window |

A common starting point is **300-1000 characters with 10-20% overlap**.

## Production note
We wrote the splitter ourselves so it is easy to understand. In real projects
people often use LangChain's `RecursiveCharacterTextSplitter`, which prefers to
split at paragraph and sentence boundaries. The idea is identical.

## What exactly is done in this chapter
The script `08_chunking.py`:
1. Defines `split_text(text, chunk_size, overlap)`, which slices text into windows and steps back by `overlap` characters each time.
2. **Part A:** runs it on the alphabet (size 10, overlap 3) so students can see the repeated letters.
3. **Part B:** loads the PDF (Chapter 7 code), splits every page into 500-character chunks with 100 overlap, and prints how many chunks were created and the first three.

Chunks are only printed. They are not embedded or stored yet.

## How it connects
- **Previous chapter (7 - Loading the PDF):** gave us the page text that we split here.
- **Next chapter (9 - Embed and store):** each chunk will be converted to a vector (Chapter 3) and saved in ChromaDB (Chapter 5). From that chapter on, the functions from Chapters 7 and 8 live in `rag_helpers.py`.
