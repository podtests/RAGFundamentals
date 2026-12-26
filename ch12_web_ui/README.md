# Chapter 12 - A web chat interface (UI)

**Run:** `streamlit run ch12_web_ui/12_rag_web_ui.py`
(Run Chapter 9 first. Chapter 11 still works as the command-line version.)

## Concept
Until now users had to type in a terminal. Real users expect a chat window.
A UI is only a **new front door**: the RAG pipeline behind it is identical.
We use **Streamlit**, a Python library that turns a script into a web page, with
no HTML, CSS or JavaScript needed.

## Can't we just use the Ollama chat app / UI?
A natural question from students.

- **Ollama's own chat window** talks to Ollama *models*. We found no documented
  way to make it search an external vector database such as our ChromaDB, so it
  cannot run our retrieval step.
- **Other chat UIs** (Open WebUI, AnythingLLM, Onyx and similar) do offer RAG, and
  they connect to Ollama. But they run **their own** chunking, embedding and vector
  store. They would not use our `chroma_db`, and they hide the very steps we are teaching.

So for a course about *how RAG works*, building a small UI on top of our own pipeline
is the right choice. In a real company you might well pick one of those tools instead.

## What exactly is done in this chapter
Two additions:
1. **`rag_helpers.py`** gets three small functions that wrap code you already know:
   - `retrieve_chunks(question, top_k)` is Chapter 10 as a function
   - `build_prompt(question, chunks)` is the Chapter 11 prompt as a function
   - `ask_llm_stream(prompt)` is like `ask_llm`, but yields the answer piece by piece
2. **`12_rag_web_ui.py`** builds the page:
   - `st.chat_input` is the question box, `st.chat_message` draws the chat bubbles
   - `st.session_state.messages` remembers the conversation (Streamlit re-runs the script on every click)
   - `st.write_stream` shows the answer being typed
   - The sidebar lets you change `TOP_K` and show the retrieved chunks and the prompt
     (great for teaching: students see *why* the model answered that way)
   - If the database does not exist yet, the page tells the user to run Chapter 9

## How it connects
- **Previous chapter (11 - Generation):** the same Retrieve, Augment, Generate flow, in the terminal. Chapter 12 wraps it in a browser chat. Both can be used side by side on the same database.
- **Chapter 0 (Plain chatbot):** the same chat window without RAG. Open both side by side and ask the same Podtest.in Lab question to show what RAG adds.
- **Earlier chapters:** it reuses the database from Chapter 9, the search from Chapter 10 and the prompt from Chapter 11.
- **Next:** this is the last chapter. See "Where to go next" in Chapter 11.

## Demo ideas
1. Ask *"How many days can I work from home?"* with **Show retrieved chunks** ticked.
2. Move `TOP_K` to 1, then 6, and ask the same question. What changes?
3. Tick **Show prompt** and point out the exact text the LLM receives.
4. Ask something that is not in the handbook (for example the CEO's name) to see the "couldn't find that" behaviour.
