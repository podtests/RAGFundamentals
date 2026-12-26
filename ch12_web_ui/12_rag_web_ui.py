"""
CHAPTER 12 - A web chat interface for our RAG assistant (Streamlit).

Same pipeline as Chapter 11, but with a chat window in the browser.
Run with:   streamlit run ch12_web_ui/12_rag_web_ui.py
(Streamlit opens the page for you, normally at http://localhost:8501)
"""
import os
import sys

import streamlit as st

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rag_helpers import (COLLECTION_NAME, get_client, retrieve_chunks,
                         build_prompt, ask_llm_stream)

# ---------------- Page setup ----------------
st.set_page_config(page_title="Podtest.in Lab Handbook Assistant", page_icon="📘")
st.title("📘 Podtest.in Lab Handbook Assistant")
st.caption("A RAG chatbot: it searches the handbook PDF first, then the LLM answers from what it found.")

# st.session_state remembers things between interactions (Streamlit re-runs this
# whole script every time the user does something).
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- Sidebar controls ----------------
st.sidebar.header("Settings")
top_k = st.sidebar.slider("Chunks to retrieve (TOP_K)", 1, 6, 3)
show_chunks = st.sidebar.checkbox("Show retrieved chunks", value=True)
show_prompt = st.sidebar.checkbox("Show prompt sent to the LLM", value=False)
if st.sidebar.button("Clear chat"):
    st.session_state.messages = []

# ---------------- Is the vector database ready? ----------------
try:
    get_client().get_collection(COLLECTION_NAME)
except Exception:
    st.error("The vector database is empty. Run Chapter 9 first: "
             "`python ch09_embed_and_store/09_ingest.py`")
    st.stop()


def show_details(sources, prompt):
    """Show the 'behind the scenes' of one answer (what RAG found and sent)."""
    if show_chunks:
        with st.expander("Retrieved chunks  (R = Retrieval)"):
            for number, source in enumerate(sources, start=1):
                st.markdown(f"**#{number} - page {source['page']} - "
                            f"similarity {source['similarity']:.2f}**")
                st.write(source["text"])
    if show_prompt:
        with st.expander("Prompt sent to the LLM  (A = Augmentation)"):
            st.code(prompt, language="text")


# ---------------- Show the earlier conversation ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant":
            show_details(message["sources"], message["prompt"])

# ---------------- Handle a new question ----------------
question = st.chat_input("Ask something about the handbook...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            # R - Retrieval  (Chapter 10)
            with st.spinner("Searching the handbook..."):
                sources = retrieve_chunks(question, top_k)

            # A - Augmentation  (Chapter 11)
            prompt = build_prompt(question, [s["text"] for s in sources])

            # G - Generation  (Chapter 11), shown word by word
            answer = st.write_stream(ask_llm_stream(prompt))

            show_details(sources, prompt)
            st.session_state.messages.append({
                "role": "assistant", "content": answer,
                "sources": sources, "prompt": prompt,
            })
        except Exception as error:
            st.error("Something went wrong. Is Ollama running and are both models pulled?")
            st.caption(f"Details: {error}")
