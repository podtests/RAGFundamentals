"""
CHAPTER 0 - A plain chatbot (NO RAG).

A browser chat window that talks straight to the LLM. There is no PDF, no
embeddings and no vector database here: only what the user types and what
the model replies.

Run with:   streamlit run ch00_plain_chatbot/00_plain_chatbot.py
"""
import ollama
import streamlit as st

CHAT_MODEL = "qwen3.5:9b-mlx"

# ---------------- Page setup ----------------
st.set_page_config(page_title="PodTest Plain Chatbot (no RAG)", page_icon="💬")
st.title("💬 Plain Chatbot (no RAG)")
st.caption("This chatbot only uses what the model learned during training. It has no access to our documents.")

# st.session_state remembers the conversation between interactions
# (Streamlit re-runs this whole script every time the user does something).
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- Sidebar ----------------
st.sidebar.header("Settings")
st.sidebar.write(f"Model: `{CHAT_MODEL}`")
system_prompt = st.sidebar.text_area(
    "System prompt (how the model should behave)",
    value="You are a helpful assistant.",
)
if st.sidebar.button("Clear chat"):
    st.session_state.messages = []


def stream_answer(messages):
    """Send the whole conversation to the model and yield the reply piece by piece."""
    stream = ollama.chat(model=CHAT_MODEL, messages=messages, stream=True)
    for part in stream:
        yield part["message"]["content"]


# ---------------- Show the earlier conversation ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- Handle a new question ----------------
question = st.chat_input("Ask anything...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            # The model has no memory of its own. We send the system prompt
            # PLUS the whole conversation so far on every request.
            messages = [{"role": "system", "content": system_prompt}] + st.session_state.messages
            answer = st.write_stream(stream_answer(messages))
            st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception as error:
            st.session_state.messages.pop()     # remove the question that got no answer
            st.error("Something went wrong. Is Ollama running and is the model pulled?")
            st.caption(f"Details: {error}")
