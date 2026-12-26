# Chapter 2 - The solution: RAG

**Run:** `python ch02_the_solution/02_manual_rag.py`

**RAG = Retrieval-Augmented Generation**

| Letter | Meaning | What happens |
|---|---|---|
| **R** | Retrieval | Find the most relevant pieces of your documents |
| **A** | Augmented | Add those pieces to the prompt as context |
| **G** | Generation | The LLM writes the answer using that context |

## The big picture

```
 OFFLINE (done once)                      ONLINE (every question)
 -------------------                      -----------------------
 PDF                                      User question
  |                                         |
  v                                         v
 Split into chunks                        Embed the question
  |                                         |
  v                                         v
 Embed every chunk  ------------------->  Search vector DB
  |                    (stored in)          |   (find similar chunks)
  v                                         v
 Vector database                          Question + top chunks -> LLM
                                            |
                                            v
                                          Final answer
```

## Teaching point
In this chapter *we* played the role of the retriever by copy-pasting the
paragraph. Compare the answer with Chapter 1: now it is correct and grounded.

The remaining question is: **how can a computer find the right paragraph
automatically, by meaning and not just by keywords?** Chapters 3 to 6 answer that.

## What exactly is done in this chapter
The script `02_manual_rag.py`:
1. Takes the **same question** that failed in Chapter 1 (work-from-home days).
2. Stores the relevant handbook paragraph in a variable called `context`. **We pick it by hand.**
3. Builds a prompt: instruction ("use ONLY the context") + context + question.
4. Sends the prompt to the chat model and prints the answer.

This is RAG with the *Retrieval* step done by a human. The prompt-building pattern is exactly the one we will use in the final chapter.

## How it connects
- **Previous chapter (1 - The problem):** showed that the model guesses when it lacks information. Here we fix that by supplying the information.
- **Next chapter (3 - Embedding models):** starts answering "how can the computer pick that paragraph for us?". The first tool we need is a way to turn text into numbers.
