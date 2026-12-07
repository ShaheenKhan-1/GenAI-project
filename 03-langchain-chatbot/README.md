# 03 - LangChain Chatbot with Memory

A conversational AI chatbot built with **Streamlit**, **LangChain**, and the **Google Gemini API**. It maintains full conversation history across turns, lets you customize the assistant's persona via a live System Prompt, and includes controls to clear chat memory or reset the role.

## Features
- **Conversation Memory:** Remembers earlier messages in the session to handle natural follow-up questions
- **Custom System Persona:** Edit the System Prompt in the sidebar to change the chatbot's tone, role, or expertise
- **One-Click Controls:** Separate **Clear Chat** and **Reset Role** buttons for quick restarts
- **Structured Message Handling:** Uses LangChain's `SystemMessage`, `HumanMessage`, and `AIMessage` objects for reliable persona adherence

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Chat UI & session state)
- **LangChain Core** (`SystemMessage`, `HumanMessage`, `AIMessage`)
- **LangChain Google GenAI** (`ChatGoogleGenerativeAI` with `gemini-4-hydrogen`)
- **python-dotenv** (API key management)

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt