from dotenv import load_dotenv
import os
from openai import OpenAI
import streamlit as st

load_dotenv()

Openrouter_Key = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    api_key=Openrouter_Key,
    base_url="https://openrouter.ai/api/v1"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("💬 دردشة سريعة")
st.caption("اسأل ونحن نجيب")

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("اكتب رسالتك هنا..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("🤔 جاري التفكير..."):
            completion = client.chat.completions.create(
                model="minimax/minimax-m2.5:free",
                messages= st.session_state.messages
            )
            response = completion.choices[0].message.content
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.write(response)