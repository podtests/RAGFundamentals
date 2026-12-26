# Chapter 6 - Semantic meaning and cosine similarity

**Run:** `python ch06_semantic_similarity_cosine/06_cosine_similarity.py`

## Semantic meaning
*Keyword search* matches **words**. *Semantic search* matches **meaning**.

| Query | Document | Keyword search | Semantic search |
|---|---|---|---|
| "vacation days" | "annual leave is 24 days" | no common word, miss | match |
| "forgot login credentials" | "how to reset your password" | miss | match |

## Cosine similarity - the intuition
Draw each vector as an **arrow from the origin**. Cosine similarity looks at
the **angle between the two arrows**:

```
 small angle  -> arrows point the same way   -> similar meaning   (score near 1)
 90 degrees   -> arrows are unrelated        ->                   (score near 0)
 180 degrees  -> arrows point opposite ways  -> opposite          (score near -1)
```

Why the angle and not the distance? A long document and a short sentence
about the same topic produce arrows of different length but the same direction.
Direction carries the meaning.

## The formula in plain words
```
                    A . B               (multiply matching numbers, add them up)
cosine(A, B) = ---------------
                 |A|  x  |B|           (length of A times length of B)
```

## Worked example by hand (use the whiteboard)
`A = [3, 4]` and `B = [4, 3]`

1. Dot product: `3x4 + 4x3 = 12 + 12 = 24`
2. Length of A: `sqrt(3x3 + 4x4) = sqrt(25) = 5`
3. Length of B: `sqrt(4x4 + 3x3) = 5`
4. Cosine: `24 / (5 x 5) = 0.96`  -> very similar direction

Now try `A = [1, 0]` and `B = [0, 1]`: dot product = 0, so cosine = 0. Unrelated.

## Connect it back to the vector database
Chroma (set to cosine) reports `distance = 1 - cosine similarity`.

| Similarity | Distance | Meaning |
|---|---|---|
| 0.90 | 0.10 | Very relevant |
| 0.50 | 0.50 | Somewhat related |
| 0.00 | 1.00 | Unrelated |

So **smaller distance = better match**.

## Discussion questions
- Why does the model score "forgot login credentials" close to "reset password"?
- What would the score be between a sentence and itself? (1.0)
- Why must the question and the documents use the same embedding model?

## What exactly is done in this chapter
The script `06_cosine_similarity.py` builds cosine similarity from scratch:
1. Writes three tiny functions: `dot_product`, `magnitude` and `cosine_similarity`.
2. **Part A:** prints a step-by-step calculation for `[3, 4]` and `[4, 3]` (result 0.96).
3. **Part B:** shows the special cases: same direction = 1, right angle = 0, opposite = -1, and that vector length does not matter.
4. **Part C:** embeds real sentences and shows that "I forgot my login credentials" is very similar to "How do I reset my password?" and not similar to a sentence about a cat.

## How it connects
- **Previous chapter (5 - Vector database):** the database returned "distance" values without explaining them. Here we learn that `distance = 1 - cosine similarity`.
- **Next chapter (7 - Loading the PDF):** the concepts part of the course is finished (problem, solution, embeddings, vectors, database, similarity). From here we use all of them to build a real pipeline, starting with getting text out of a PDF.
