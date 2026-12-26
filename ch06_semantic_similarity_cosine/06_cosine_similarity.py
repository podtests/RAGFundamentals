"""
CHAPTER 6 - Semantic meaning and cosine similarity.

Part A: cosine similarity built from scratch, step by step, with tiny numbers
Part B: the three special cases (same direction / 90 degrees / opposite)
Part C: real sentences - same meaning, different words
"""
import math
import ollama

EMBED_MODEL = "nomic-embed-text"


# ------------------------------------------------------------------
# The three building blocks
# ------------------------------------------------------------------
def dot_product(a, b):
    """Multiply matching numbers and add them up."""
    total = 0
    for x, y in zip(a, b):
        total += x * y
    return total


def magnitude(a):
    """Length of the vector (Pythagoras)."""
    total = 0
    for x in a:
        total += x * x
    return math.sqrt(total)


def cosine_similarity(a, b):
    return dot_product(a, b) / (magnitude(a) * magnitude(b))


# ------------------------------------------------------------------
# PART A - one worked example, printed step by step
# ------------------------------------------------------------------
print("PART A - worked example")
A = [3, 4]
B = [4, 3]
print("  A =", A, "  B =", B)
print("  dot product  = 3*4 + 4*3          =", dot_product(A, B))
print("  |A|          = sqrt(3*3 + 4*4)    =", magnitude(A))
print("  |B|          = sqrt(4*4 + 3*3)    =", magnitude(B))
print("  cosine       = 24 / (5 * 5)        =", cosine_similarity(A, B))

# ------------------------------------------------------------------
# PART B - the three special cases
# ------------------------------------------------------------------
print("\nPART B - what the score means")
print("  Same direction  [1,2] vs [2,4]   :", round(cosine_similarity([1, 2], [2, 4]), 3), " (1.0 = identical meaning)")
print("  Right angle     [1,0] vs [0,1]   :", round(cosine_similarity([1, 0], [0, 1]), 3), " (0.0 = unrelated)")
print("  Opposite        [1,2] vs [-1,-2] :", round(cosine_similarity([1, 2], [-1, -2]), 3), " (-1.0 = opposite)")
print("  Note: [1,2] and [2,4] have different LENGTHS but the same DIRECTION.")
print("  Cosine ignores length and only looks at direction.")

# ------------------------------------------------------------------
# PART C - real sentences
# ------------------------------------------------------------------
print("\nPART C - real sentences with the embedding model")

sentences = {
    "question": "I forgot my login credentials",
    "similar":  "How do I reset my password?",
    "unrelated": "The cat sat on the warm mat.",
}
response = ollama.embed(model=EMBED_MODEL, input=list(sentences.values()))
vec_question, vec_similar, vec_unrelated = response["embeddings"]

print('  Question :', sentences["question"])
print('  Sentence 1:', sentences["similar"])
print('  Sentence 2:', sentences["unrelated"])
print()
print(f"  similarity(question, sentence 1) = {cosine_similarity(vec_question, vec_similar):.3f}   <- shares NO words, but same meaning")
print(f"  similarity(question, sentence 2) = {cosine_similarity(vec_question, vec_unrelated):.3f}   <- unrelated")

print("""
This is why RAG finds the right paragraph even when the user's words
are different from the words in the document.""")

# ------------------------------------------------------------------
# TRY IT YOURSELF: change the sentences above and run again.
# ------------------------------------------------------------------
