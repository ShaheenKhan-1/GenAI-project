# 08 - Streamlit AI Chatbot

A lightweight, ChatGPT-style conversational web app built with **Streamlit**, **LangChain**, and the **Google Gemini API**.

## Features
- **ChatGPT-Style UI:** Native chat bubbles (`st.chat_message`) and bottom chat bar (`st.chat_input`)
- **Multi-Turn Memory:** Retains conversation context across turns using `st.session_state` and LangChain message objects (`HumanMessage` / `AIMessage`)
- **Sidebar Controls:** One-click **Clear Chat History** button and an **About** section

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Chat UI & Session State)
- **LangChain Core & LangChain Google GenAI** (`ChatGoogleGenerativeAI`, `HumanMessage`, `AIMessage`)
- **python-dotenv** (API key management)

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Add your Gemini API key**
   Ensure your `.env` file in the repository root (or this folder) contains:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

3. **Run the app**
   ```bash
   streamlit run app.py
   ```