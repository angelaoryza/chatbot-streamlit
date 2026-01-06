
import streamlit as st
from google import genai
from google.genai import types
import os

# Main Function
st.set_page_config(page_title="Chatbot App", page_icon="🤖")
st.title("Chatbot App")

os.environ["GEMINI_API_KEY"] = ""

# 📞 Create the client once
if "genai_client" not in st.session_state:
    st.session_state.genai_client = genai.Client()

# 🧠 Create the Gemini chat session once (Gemini remembers conversation)
if "genai_chat" not in st.session_state:
    st.session_state.genai_chat = st.session_state.genai_client.chats.create(
    model="gemini-2.0-flash"
    )

# 🧾 Create chat history once
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I can remember our chat now 😊"}
        ]

# ✅ Show chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Good morning, Ai!")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        # TODO 1️⃣: Change the content of the send_message function to receive the user's prompt instead!
        resp = st.session_state.genai_chat.send_message(user_input)
        st.markdown(resp.text)
        st.session_state.messages.append({"role": "assistant", "content": resp.text})

if st.button("Reset"):
    st.session_state.messages = [{"role": "assistant", "content": "Hi! I can remember our chat now 😊"}]
    st.rerun()