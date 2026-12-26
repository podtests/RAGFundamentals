# Chapter 9 - Embedding and storing

**Run:** `python ch09_embed_and_store/09_ingest.py`

(Run this **once** before chapters 10 and 11.)

## What the script does
```
PDF --> pages --> chunks --> embedding model --> vectors --> ChromaDB (on disk)
```

Each chunk is stored with:
- **id** - unique name such as `page2_chunk3`
- **document** - the chunk text
- **embedding** - its vector
- **metadata** - extra info (the page number) so we can cite sources

## Points to mention
- A `chroma_db/` folder appears in the project. That **is** the vector database.
  Delete the folder to reset everything.
- This step is done **once per document**. Questions later are fast because
  the heavy work is already done.
- If you change the PDF or the chunk size, run this script again.

## Ask the students
- How many chunks did we get? How many numbers per vector?
- Where would you add a second PDF? (Same script, loop over several files and give unique ids.)

## Concept
This is the **indexing** (or **ingestion**) phase of RAG. We prepare the knowledge base once, so that later every question can be answered quickly. It combines four earlier chapters into one flow: load (7), chunk (8), embed (3), store (5).

## What exactly is done in this chapter
The script `09_ingest.py`:
1. Calls `load_pdf_pages()` to read the PDF.
2. Calls `split_text()` on each page and creates an id (`page2_chunk3`), the text and a metadata entry (page number) for every chunk.
3. Calls `embed_texts()` once to get one vector per chunk.
4. Opens a **persistent** ChromaDB in the `chroma_db/` folder, deletes any old collection, creates a fresh cosine collection and runs `collection.add(...)`.
5. Prints how many chunks were stored.

## How it connects
- **Previous chapter (8 - Chunking):** supplied the chunks. This chapter turns them into vectors and saves them.
- **Next chapter (10 - Retrieval):** reads from the database built here. You must run this script first, otherwise there is nothing to search.
