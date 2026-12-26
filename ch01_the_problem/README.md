# Chapter 1 - What problem are we solving?

**Run:** `python ch01_the_problem/01_problem_demo.py`

## The story to tell
An LLM is like a very well-read student who finished studying on a fixed date
and then was locked in a room with no internet. It has three limits:

| Problem | Meaning | Example |
|---|---|---|
| **Knowledge cut-off** | It knows nothing after its training date | "Yesterday's stock price" |
| **No private data** | It never saw your company documents, emails, PDFs | "Our leave policy" |
| **Hallucination** | When it doesn't know, it often *invents* a believable answer | A fake "3 days work from home" |

## "Why not just paste the whole document into the prompt?"
Good student question! Three reasons:
1. LLMs have a **context window** (a limit on how much text fits).
2. More text = **slower and costlier** answers.
3. Models get **distracted** by irrelevant text.

So we need a way to give the model *only the few relevant paragraphs*. That is RAG.

## Ask the students
- Is the model's answer correct? How can we be sure? (We can't - we need a source.)
- Would you trust this answer in a real HR chatbot?

## What exactly is done in this chapter
The script `01_problem_demo.py`:
1. Defines three questions: two about a company whose internal documents it has never seen (Podtest.in Lab) and one about yesterday's stock market.
2. Sends each question **directly** to the chat model (`llama3.2`) with `ollama.chat(...)`, with no extra information.
3. Prints each answer so students can see the model replying confidently with facts it cannot know.

Nothing is stored and no embeddings are used yet. This chapter only creates the *need* for RAG.

## How it connects
- **Previous chapter (0 - Plain chatbot):** students chatted with the model and saw it fail on questions about our company. Here we study those failures in a short script and name them.
- **Next chapter (2 - The solution):** we repeat one of these questions, but this time we give the model the right paragraph as context. The answer becomes correct, which introduces the RAG idea.
