# RAG from Scratch - A Chapter-wise Teaching Project

Learn **Retrieval-Augmented Generation (RAG)** step by step using only
**Python + Ollama + ChromaDB**. Everything runs locally and free.

## Tech stack
| Purpose | Tool |
|---|---|
| Chat model (writes answers) | Ollama - `llama3.2` |
| Embedding model (text -> vectors) | Ollama - `nomic-embed-text` |
| Vector database | ChromaDB |
| PDF reading | pypdf |
| Web chat UI | Streamlit |

## Setup (one time)
```bash
# 1. Install Ollama from https://ollama.com and start it, then download the models
ollama pull llama3.2
ollama pull nomic-embed-text

# 2. Create a virtual environment and install packages
python -m venv venv
source .venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Check that everything works
python setup_check.py
```

## Folder structure
```
rag_teaching_project/
|-- README.md                      <- you are here
|-- requirements.txt
|-- setup_check.py                 <- run first
|-- rag_helpers.py                 <- shared functions (used from chapter 9)
|-- data/
|   |-- podtest_handbook.pdf       <- sample PDF (made-up policies)
|   `-- create_sample_pdf.py
|-- ch00_plain_chatbot/            <- a normal chatbot with NO RAG (the "before" picture)
|-- ch01_the_problem/              <- why LLMs alone are not enough
|-- ch02_the_solution/             <- the RAG idea
|-- ch03_embedding_models/         <- text -> numbers
|-- ch04_vectors/                  <- what is a vector
|-- ch05_vector_database/          <- storing and searching vectors
|-- ch06_semantic_similarity_cosine/ <- meaning + cosine similarity
|-- ch07_loading_pdf/              <- pipeline step 1
|-- ch08_chunking/                 <- pipeline step 2
|-- ch09_embed_and_store/          <- pipeline step 3
|-- ch10_retrieval/                <- pipeline step 4
|-- ch11_generation/               <- pipeline step 5: the full RAG app (command line)
`-- ch12_web_ui/                   <- the same RAG app as a browser chat (Streamlit)
```
Each chapter folder has a **README.md** (what to explain) and a **numbered Python script** (what to run).

## Chapter plan
| # | Chapter | Run | Key idea |
|---|---|---|---|
| 0 | Plain chatbot (no RAG) | `streamlit run ch00_plain_chatbot/00_plain_chatbot.py` | A chat window that talks directly to the LLM |
| 1 | The problem | `python ch01_the_problem/01_problem_demo.py` | Cut-off, private data, hallucination |
| 2 | The solution | `python ch02_the_solution/02_manual_rag.py` | Retrieve, Augment, Generate |
| 3 | Embedding models | `python ch03_embedding_models/03_embedding_demo.py` | Text becomes a fixed-length list of numbers |
| 4 | Vectors | `python ch04_vectors/04_vectors_explained.py` | A vector is a point; meaning becomes position |
| 5 | Vector database | `python ch05_vector_database/05_chroma_basics.py` | Store vectors, search by closeness |
| 6 | Semantic meaning + cosine | `python ch06_semantic_similarity_cosine/06_cosine_similarity.py` | Compare the angle between vectors |
| 7 | Load PDF | `python ch07_loading_pdf/07_load_pdf.py` | Extract text per page |
| 8 | Chunking | `python ch08_chunking/08_chunking.py` | Small overlapping pieces |
| 9 | Embed + store | `python ch09_embed_and_store/09_ingest.py` | Build the knowledge base (run once) |
| 10 | Retrieval | `python ch10_retrieval/10_retrieval.py` | Question -> top matching chunks |
| 11 | Generation (CLI) | `python ch11_generation/11_rag_answer.py` | The complete RAG assistant in the terminal |
| 12 | Web UI | `streamlit run ch12_web_ui/12_rag_web_ui.py` | The same assistant as a browser chat |

Run the commands from the project root folder. **Run chapter 9 before chapters 10, 11 and 12.**

## Two ways to chat with your documents
| Way | Chapter | Command |
|---|---|---|
| Command line | 11 | `python ch11_generation/11_rag_answer.py` |
| Web UI (browser) | 12 | `streamlit run ch12_web_ui/12_rag_web_ui.py` |

Both use the same vector database, so you can switch between them freely.

**Why not Ollama's own chat window?** It only talks to Ollama models and has no documented way to call
an external vector database. Other chat UIs (Open WebUI, AnythingLLM, Onyx) have their own built-in RAG
but use their own pipeline and store instead of ours. Chapter 12's README explains this in more detail.

## Suggested teaching flow
- **Chapters 0-6 (concepts):** about 90-100 minutes. Use the whiteboard for the cosine worked example in Chapter 6.
- **Chapters 7-11 (build the pipeline):** about 90 minutes. Students run each script and watch the output.
- Finish with the experiments at the end of Chapter 11, then show the browser version (Chapter 12) next to the plain chatbot from Chapter 0.

## Using your own PDF
Put it in `data/`, change `PDF_PATH` in `rag_helpers.py` (and in the chapter 7 and 8 scripts), then re-run chapter 9.

## Troubleshooting
| Problem | Fix |
|---|---|
| `Connection refused` | Ollama is not running. Start it (`ollama serve`) |
| `model not found` | Run `ollama pull llama3.2` and `ollama pull nomic-embed-text` |
| `Collection handbook does not exist` | Run chapter 9 first |
| `streamlit: command not found` | Activate the virtual environment and run `pip install -r requirements.txt` |
| Answers are slow | Use a smaller chat model, e.g. `ollama pull llama3.2:1b`, and set `CHAT_MODEL` in `rag_helpers.py` |
