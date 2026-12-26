# Chapter 11 - Generation: the full RAG pipeline

**Run:** `python ch11_generation/11_rag_answer.py`

Everything comes together. Walk through the code in the same order as the letters:

| Step | In the code | Chapter |
|---|---|---|
| **R** etrieval | embed the question, `collection.query(...)` | 3, 5, 6, 10 |
| **A** ugmentation | build the `prompt` with the chunks inserted | 2 |
| **G** eneration | `ask_llm(prompt)` | 1 |

## The prompt is the secret ingredient
```
Answer using ONLY the context below.
If the answer is not in the context, say you couldn't find it.
CONTEXT: <top chunks>
QUESTION: <user question>
```
That instruction tells the model to **stay grounded** and reduces hallucination.

## Demo script for the class
1. Ask: *"How many days can I work from home?"* -> correct answer, with page number.
2. Ask: *"What is the referral bonus?"* -> correct answer.
3. Ask: *"Who is the CEO of Podtest.in Lab?"* -> not in the handbook, so it should say it couldn't find it.
   (Compare with Chapter 1, where the same model would have guessed.)
4. Set `SHOW_PROMPT = True` and point at the exact text the LLM receives.

## Experiments for students
- Change `TOP_K` to 1 - what questions now fail?
- Change the prompt instruction - what if you remove "ONLY"?
- Swap the chat model in `rag_helpers.py` (e.g. `ollama pull mistral`) - do answers improve?
- Use your own PDF.

## Where to go next
Re-ranking, hybrid (keyword + vector) search, better chunking, multiple documents,
chat history, and evaluating answer quality.

## What exactly is done in this chapter
The script `11_rag_answer.py` runs a question-and-answer loop:
1. Embeds the question and retrieves the top 3 chunks (same code as Chapter 10).
2. Joins the chunks into one `context` text and builds the prompt: instructions + context + question (pattern from Chapter 2).
3. Optionally prints the full prompt so students see exactly what the LLM receives.
4. Sends the prompt to the chat model with `ask_llm(...)` and prints the answer.
5. Prints the page numbers of the chunks used, as sources.

## How it connects
- **Previous chapter (10 - Retrieval):** supplied the relevant chunks automatically. In Chapter 2 we had to paste them by hand.
- **Back to Chapter 1:** ask the same questions you asked there. The model now answers from the handbook, and for things not in the handbook it says it could not find them, instead of guessing.
- **Next chapter (12 - Web UI):** the same pipeline behind a browser chat window, so non-technical users don't need a terminal.
- Ideas for improvements are listed under "Where to go next" above.
