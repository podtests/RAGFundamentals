# Chapter 3 - Embedding models

**Run:** `python ch03_embedding_models/03_embedding_demo.py`

## Two different kinds of models in our project

| | Chat model (`llama3.2`) | Embedding model (`nomic-embed-text`) |
|---|---|---|
| Input | A prompt | A piece of text |
| Output | Text (an answer) | A list of numbers (a vector) |
| Used for | Writing the final answer | Searching by meaning |
| Size | Large | Small and fast |

## What does an embedding model do?
It converts text into numbers **in such a way that texts with similar meaning
get similar numbers**. It was trained on huge amounts of text to learn this.

## Rules to tell students
1. Text of any length -> a vector of **fixed length** (768 numbers for this model).
2. Use the **same embedding model** for the documents and for the questions.
   Mixing models is like comparing a temperature in Celsius with one in Fahrenheit.
3. The individual numbers have no human-readable meaning. Only the
   *relationship between vectors* is useful. That is the next two chapters.

## What exactly is done in this chapter
The script `03_embedding_demo.py`:
1. Sends one sentence to the embedding model with `ollama.embed(...)`.
2. Prints the **length** of the returned vector (768) and its first few numbers.
3. Sends three sentences in one call and shows that every one gets a vector of the same length.

We only *look at* the vectors here. We do not compare or store them yet.

## How it connects
- **Previous chapter (2 - The solution):** we said "a smart system should find the right paragraph". An embedding model is the first piece of that system.
- **Next chapter (4 - Vectors):** now that we have these lists of numbers, we explain what they are and why numbers that are close together mean text that is close in meaning.
