import streamlit as st

from google import genai
from google.genai import types
import os

# Main Function
st.set_page_config(page_title="Chatbot App", page_icon="🤖")
st.title("Chatbot App")

os.environ["GEMINI_API_KEY"] = ""

# ---------- State ----------
if "genai_client" not in st.session_state:
    st.session_state.genai_client = genai.Client()

if "tone" not in st.session_state:
    st.session_state.tone = None  # becomes a string once selected

if "genai_chat" not in st.session_state:
    st.session_state.genai_chat = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------- Tone Picker (only until chosen) ----------
tones = (
    "Act like a pirate",
    "Act like a secret assassin",
    "Act like Gollum/Smeagol",
    "Act like a parent",
)

if st.session_state.tone is None:
    option = st.selectbox(
        "How would you like the AI to behave?",
        tones,
        index=None,
        placeholder="Select LLM's tone..."
    )

    # Once user selects, lock it + create chat + rerun to hide selectbox
    if option:
        st.session_state.tone = option
        st.session_state.genai_chat = st.session_state.genai_client.chats.create(
            model="gemini-2.0-flash",
            config=types.GenerateContentConfig(system_instruction=option)
        )
        st.rerun()

else:
    # Optional: show what tone was chosen + a reset button
    st.caption(f"Tone locked: **{st.session_state.tone}**")
    if st.button("Change tone"):
        st.session_state.tone = None
        st.session_state.genai_chat = None
        st.session_state.messages = []
        st.rerun()


# ---------- Chat UI (only after tone chosen) ----------
if st.session_state.tone is not None:
    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    user_input = st.chat_input("Say something...")

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.write(user_input)

        resp = st.session_state.genai_chat.send_message(user_input)
        st.session_state.messages.append({"role": "assistant", "content": resp.text})
        with st.chat_message("assistant"):
            st.markdown(resp.text)