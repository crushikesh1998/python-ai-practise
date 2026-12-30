import os
from pathlib import Path
from typing import TypedDict

import streamlit as st 
from dotenv import dotenv_values
from google import genai
from google.genai.errors import APIError
from streamlit.errors import StreamlitSecretNotFoundError 

MODEL = "gemini-3.5-flash-lite"
ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


class Message(TypedDict, total=False):
    role: str
    content: str
    in_context: bool
    error: bool


def get_api_key() -> str | None:
    try:
        api_key = st.secrets["GOOGLE_API_KEY"]
    except (KeyError, StreamlitSecretNotFoundError):
        api_key = None

    if not api_key:
        api_key = os.getenv("GOOGLE_API_KEY") or dotenv_values(ENV_FILE).get(
            "GOOGLE_API_KEY"
        )

    return api_key.strip() if api_key else None


def generate_reply(user_message: str, history: list[Message], api_key: str) -> str:
    contents = [
        {
            "role": "user" if message["role"] == "user" else "model",
            "parts": [{"text": message["content"]}],
        }
        for message in history
        if message.get("in_context", True)
    ]
    contents.append({"role": "user", "parts": [{"text": user_message}]})

    with genai.Client(api_key=api_key) as client:
        response = client.models.generate_content(
            model=MODEL,
            contents=contents,
        )
    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text


st.set_page_config(page_title="Gemini chatbot", page_icon=":material/chat:")
st.title("Gemini chatbot")
st.caption("Ask a question and continue the conversation with Gemini.")

messages: list[Message] = st.session_state.setdefault("messages", [])

with st.sidebar:
    st.subheader("Conversation")
    st.caption(f"Model: {MODEL}")
    if st.button(
        "Clear conversation",
        icon=":material/delete_sweep:",
        width="stretch",
    ):
        messages.clear()
    

for message in messages:
    with st.chat_message(message["role"]):
        if message.get("error"):
            st.error(message["content"])
        else:
            st.markdown(message["content"])

if prompt := st.chat_input("Message Gemini", key="chat_input", submit_mode="disable"):
    with st.chat_message("user"):
        st.markdown(prompt)

    api_key = get_api_key()
    if not api_key:
        error_message = (
            "Google API key not found. Set GOOGLE_API_KEY in the workspace .env "
            "file, your environment, or Streamlit secrets."
        )
        with st.chat_message("assistant"):
            st.error(error_message)
        messages.extend(
            [
                {"role": "user", "content": prompt, "in_context": False},
                {
                    "role": "assistant",
                    "content": error_message,
                    "in_context": False,
                    "error": True,
                },
            ]
        )
    else:
        with st.chat_message("assistant"):
            try:
                with st.spinner("Thinking..."):
                    reply = generate_reply(prompt, messages, api_key)
            except (APIError, ValueError) as error:
                error_message = f"Could not generate a response: {error}"
                st.error(error_message)
                messages.extend(
                    [
                        {"role": "user", "content": prompt, "in_context": False},
                        {
                            "role": "assistant",
                            "content": error_message,
                            "in_context": False,
                            "error": True,
                        },
                    ]
                )
            else:
                st.markdown(reply)
                messages.extend(
                    [
                        {"role": "user", "content": prompt},
                        {"role": "assistant", "content": reply},
                    ]
                )
