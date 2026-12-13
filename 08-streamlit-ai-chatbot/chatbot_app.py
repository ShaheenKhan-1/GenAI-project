import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="AI ChatBot", layout = "centered")
st.title("AI Chatbot")
st.caption("Build with Streamlit, Langchain, and Gemini 3.5 Flash Lite")

if "chat_history" not in st.session_state:
    st.session_state.llm = ChatGoogleGenerativeAI(
        model = "gemini-3.5-flash-lite",
        max_retries = 1,
    )

with st.sidebar:
    st.title("Options")
    if st.button("Clear Chat History"):
        st.session_state.chat_history = []
        st.rerun()
        
    st.subheader("About")
    st.markdown(
        "This chatbot uses **Streamlit** for the chat UI, **LangChain** message "
        "history for multi-turn memory, and **Gemini 3.5 Flash Lite** as the LLM."
    )
    
for message in st.session_state.chat_history:
    role = "user" if isinstance(message, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(message.content)

user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.chat_history.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.markdown(user_input)
        
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = st.session_state.llm.invoke(st.session_state.chat_history)
                reply = response.text
                st.markdown(reply)
                st.session_state.chat_history.append(AIMessage(content = reply))
            except Exception as e:
                st.error("An error occurred: {e}")    
        
                            
    
        