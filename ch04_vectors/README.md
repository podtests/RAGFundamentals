# Chapter 4 - What is a vector?

**Run:** `python ch04_vectors/04_vectors_explained.py`

## Definition (student friendly)
A **vector is just a list of numbers**, like `[0.9, 0.1]`.
Think of it as the **coordinates of a point** on a map.

- 1 number  -> a point on a line
- 2 numbers -> a point on a flat map (x, y)
- 3 numbers -> a point in a room (x, y, z)
- 768 numbers -> a point in a 768-dimensional space (we can't draw it, but the maths is the same)

## Why is this useful?
If the embedding model places *similar meanings close together*, then
"find similar text" becomes "find the nearest points on the map".

```
        "How many leave days do I get?"      *
                                          * "Annual leave is 24 days"
   "Cafeteria serves free fruit"  *

   (Question lands near the leave paragraph, far from the cafeteria one.)
```

## Exercise for students
Add a 5th word to the toy dictionary, e.g. `"tiger": [0.95, 0.05]` or
`"salad": [0.05, 0.95]`. Predict which word it will be closest to, then run it.

## Bridge to the next chapters
Distance is one way to compare vectors. The most popular way for text is
**cosine similarity** (Chapter 6). First we need somewhere to *store* a lot of
vectors: the vector database (Chapter 5).

## What exactly is done in this chapter
The script `04_vectors_explained.py` has two parts:
- **Part A (toy vectors):** four words (cat, dog, pizza, burger) are described by 2 hand-made scores. We write a small `distance()` function and show that cat is near dog, and pizza is near burger.
- **Part B (real vectors):** we embed "cat" and "pizza" with the real model, print the vector sizes, and compute the same distance. The only difference from Part A is 768 numbers instead of 2.

## How it connects
- **Previous chapter (3 - Embedding models):** produced the vectors. This chapter explains what they mean.
- **Next chapter (5 - Vector database):** once we have thousands of vectors, we need somewhere to keep them and a fast way to find the nearest ones. That is a vector database.
