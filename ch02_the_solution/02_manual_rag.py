"""
CHAPTER 2 - The idea of RAG (done by hand).

We copy the relevant paragraph from the handbook ourselves and put it
into the prompt. That is the whole idea of RAG. The rest of the course is
about making the computer find that paragraph automatically.
"""
import ollama

CHAT_MODEL = "qwen3.5:9b-mlx"

question = "How many days per week can employees of Podtest.in Lab work from home?"

# Imagine a smart system found this paragraph for us (we pasted it by hand)
context = (
    "Podtest.in Lab follows a hybrid model: employees may work from home up to "
    "three days per week. Tuesday and Thursday are the two anchor days when "
    "everyone is expected to be in the office."
)

prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know".

CONTEXT:
{context}

QUESTION:
{question}
"""

print("----- THE PROMPT WE SEND -----")
print(prompt)

response = ollama.chat(model=CHAT_MODEL, messages=[{"role": "user", "content": prompt}])

print("----- THE ANSWER -----")
print(response["message"]["content"])
