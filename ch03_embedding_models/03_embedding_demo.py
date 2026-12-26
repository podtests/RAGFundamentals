"""
CHAPTER 3 - Embedding models.

An embedding model reads text and returns a long list of numbers.
That list is called an embedding (or a vector).
"""
import ollama

EMBED_MODEL = "nomic-embed-text"

sentence = "Employees may work from home three days per week."

response = ollama.embed(model=EMBED_MODEL, input=sentence)
vector = response["embeddings"][0]




# print("Text            :", sentence)
# print("Model           :", EMBED_MODEL)
# print("Vector length   :", len(vector), "numbers")
# print("First 8 numbers :", [round(x, 4) for x in vector[:8]])
# print("vectors numbers :", vector)
# print()

# The model can also embed many sentences in one call
sentences = [
    "Employees may work from home three days per week.",
    "Remote work is allowed up to 3 days weekly.",
    "The cafeteria serves free fruit every day.",
]
response = ollama.embed(model=EMBED_MODEL, input=sentences)
print("We embedded", len(response["embeddings"]), "sentences in one call.")

print(response["embeddings"])

# for text, vec in zip(sentences, response["embeddings"]):
#     print(f"  {len(vec)} numbers  <-  {text}")

# print("\nNo matter how short or long the text is, the vector length is always the same.")
