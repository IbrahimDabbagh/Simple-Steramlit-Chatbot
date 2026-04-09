import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1")


if "messages" not in st.session_state:
    st.session_state.messages = []

# عنوان التطبيق
st.title("💬 دردشة سريعة")
st.caption("نموذج تجريبي يحفظ سياق المحادثة باستخدام Session State")

# 2️⃣ عرض الرسائل المحفوظة
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

def generate_response(user_input: str) -> str:
    completion = client.chat.completions.create(
        model="minimax/minimax-m2.5:free",
        
        messages=st.session_state.messages  # نرسل السياق كاملاً
    )
    return completion.choices[0].message.content

# 3️⃣ استقبال إدخال المستخدم
if prompt := st.chat_input("اكتب رسالتك هنا..."):
    # إضافة رسالة المستخدم للسجل وعرضها
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    # توليد الرد وعرضه
    with st.chat_message("assistant"):
        with st.spinner("🤔 جاري التفكير..."):
            response = generate_response(prompt)
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.write(response)
