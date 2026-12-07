import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-4-hydrogen")
DEFAULT_PROMPT = "You are a helpful AI assistant who gives clear, step-by-step answers."

st.title("AI Chatbot with Memory")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = DEFAULT_PROMPT

def clear_chat():
    st.session_state.messages = []

def reset_role():
    st.session_state.system_prompt = DEFAULT_PROMPT

with st.sidebar:
    st.header("Chatbot Settings")
    st.text_area(
        "System Prompt (Chatbot Role):",
        key="system_prompt",
        help="Press Ctrl+Enter after editing to apply.",
    )
    col1, col2 = st.columns(2)
    col1.button("Clear Chat", on_click=clear_chat)
    col2.button("Reset Role", on_click=reset_role)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Ask me anything...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    conversation = [SystemMessage(content=st.session_state.system_prompt)]
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            conversation.append(HumanMessage(content=msg["content"]))
        else:
            conversation.append(AIMessage(content=msg["content"]))

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = llm.invoke(conversation)
            reply = response.text
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})