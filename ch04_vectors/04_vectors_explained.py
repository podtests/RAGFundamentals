"""
CHAPTER 4 - What is a vector?

Part A: a tiny hand-made vector with only 2 numbers (easy to imagine)
Part B: a real vector from the embedding model (768 numbers)
"""
import math
import ollama

EMBED_MODEL = "nomic-embed-text"

# ------------------------------------------------------------------
# PART A - Vectors as coordinates
# ------------------------------------------------------------------
# Imagine we describe every word using just TWO scores:
#     [ how_much_animal , how_much_food ]
words = {
    "cat":    [0.9, 0.1],
    "dog":    [0.8, 0.2],
    "pizza":  [0.1, 0.9],
    "burger": [0.2, 0.8],
}

print("PART A - a toy vector has 2 numbers = a point on a 2D map")
for name, vec in words.items():
    print(f"  {name:7s} -> {vec}")


def distance(a, b):
    """Straight-line distance between two points (Pythagoras)."""
    total = 0
    for x, y in zip(a, b):
        total += (x - y) ** 2
    return math.sqrt(total)


print("\nDistance between points (smaller = more similar):")
print(f"  cat    <-> dog    : {distance(words['cat'], words['dog']):.2f}")
print(f"  pizza  <-> burger : {distance(words['pizza'], words['burger']):.2f}")
print(f"  cat    <-> pizza  : {distance(words['cat'], words['pizza']):.2f}")

print("""
A tiny map (animal score goes right, food score goes up):

  food ^
   0.9 |  pizza
   0.8 |   burger
       |
   0.2 |            dog
   0.1 |             cat
       +--------------------> animal
Cat and dog sit close together. Pizza and burger sit close together.
Meaning became POSITION.
""")

# ------------------------------------------------------------------
# PART B - A real embedding vector
# ------------------------------------------------------------------
print("PART B - a real vector from the embedding model")
response = ollama.embed(model=EMBED_MODEL, input=["cat", "pizza"])
cat_vec, pizza_vec = response["embeddings"]

print(f"  'cat'   has {len(cat_vec)} numbers, starting with {[round(x, 3) for x in cat_vec[:5]]}")
print(f"  'pizza' has {len(pizza_vec)} numbers, starting with {[round(x, 3) for x in pizza_vec[:5]]}")
print(f"  distance cat <-> pizza = {distance(cat_vec, pizza_vec):.2f}")
print("\nSame idea as Part A, just with 768 scores instead of 2.")
