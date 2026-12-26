# Chapter 0 - A plain chatbot (no RAG)

**Run:** `streamlit run ch00_plain_chatbot/00_plain_chatbot.py`

## Concept
This is the "before" picture. A chatbot in its simplest form is:

```
 user types a message  ->  send to the LLM  ->  LLM replies  ->  show the reply
```

No documents, no embeddings, no vector database. The model answers only from what
it learned during training. Students should first see how good (and how limited)
this is, because the rest of the course shows how RAG improves it.

### Two things worth explaining
1. **Messages have roles:** `system` (how to behave), `user` (the person) and
   `assistant` (the model). Each is a small dictionary: `{"role": "user", "content": "..."}`.
2. **The model has no memory.** It only *looks* like it remembers because on every
   request we send the **whole conversation so far**. That is what
   `st.session_state.messages` stores. Try the **Clear chat** button and see the "memory" vanish.

## What exactly is done in this chapter
The script `00_plain_chatbot.py`:
1. Draws a chat page with Streamlit (`st.chat_input` for the question box, `st.chat_message` for the bubbles).
2. Keeps the conversation in `st.session_state.messages`.
3. On every question, sends `system prompt + conversation` to the model with `ollama.chat(..., stream=True)`.
4. Shows the answer word by word with `st.write_stream` and saves it into the history.
5. The sidebar lets you edit the system prompt and clear the chat.

## Compare with Chapter 12
| | Chapter 0 (plain) | Chapter 12 (RAG) |
|---|---|---|
| Looks like | A chat window | The same chat window |
| Knows about our handbook | No | Yes |
| Uses embeddings / vector database | No | Yes |
| Shows sources | No | Yes (chunks and pages) |
| Can invent answers about our company | Yes | Much less likely |

The UI is deliberately almost identical. **The only difference is what happens
between the question and the answer.**

## Demo for the class
1. Ask a general question: *"Explain what a vector is in one sentence."* The model does well.
2. Ask a follow-up: *"Now explain it to a 10-year-old."* It remembers, because we resend the history.
3. Ask about our company: *"How many days a week can Podtest.in Lab employees work from home?"*
   The model has never seen our handbook, so it guesses or invents an answer.
4. Ask: *"What is the referral bonus at Podtest.in Lab?"* The same thing happens.

Those failures are the reason for Chapter 1.

## How it connects
- **Previous chapter:** none. This is the starting point.
- **Next chapter (1 - The problem):** studies the failures from steps 3 and 4 above in a short script and names them (knowledge cut-off, no private data, hallucination).
- **Chapter 12:** the same chat window, now backed by RAG. Run both side by side at the end of the course to show the difference.

## Note
This chapter needs only `ollama` and `streamlit`. It does not use the PDF or the database, so
it works before you run Chapter 9.
