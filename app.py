import streamlit as st
import ollama

MODEL = "llama3:8b"

st.set_page_config(page_title="Local AI Chatbot", page_icon="🤖")

st.title("🤖 Local llama Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# show previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# user input
prompt = st.chat_input("Ask something...")

if prompt:

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    response = ollama.chat(
        model=MODEL,
        messages=st.session_state.messages
    )

    reply = response["message"]["content"]

    with st.chat_message("assistant"):
        st.markdown(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )