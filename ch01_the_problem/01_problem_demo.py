"""
CHAPTER 1 - The problem RAG solves.

We ask a normal LLM questions about things it can NOT possibly know.
Watch what it does.
"""
import ollama

CHAT_MODEL = "qwen3.5:9b-mlx"

questions = [
    # Internal company policies: the model has never seen these documents
    "How many days per week can employees of Podtest.in Lab work from home?",
    "What is the referral bonus at Podtest.in Lab?",
    # Something that happened after the model was trained
    "What was the closing price of the Nifty 50 index yesterday?",
]

for question in questions:
    print("=" * 70)
    print("QUESTION:", question)
    response = ollama.chat(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": question}],
    )
    print("ANSWER  :", response["message"]["content"])

print("=" * 70)
print("Notice: the model answers confidently, but it cannot know these facts.")
