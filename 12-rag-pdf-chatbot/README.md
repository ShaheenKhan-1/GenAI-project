# 12 - RAG PDF Chatbot

A Retrieval-Augmented Generation (RAG) web app built with **Streamlit**, **LangChain LCEL**, **FAISS**, and the **Google Gemini API**. Upload any PDF document to index it into a local vector store and ask grounded, multi-turn questions with page-level source citations.

## Features
- **End-to-End RAG Pipeline:** Loads PDFs with `PyPDFLoader`, splits text with `RecursiveCharacterTextSplitter`, generates embeddings via `gemini-embedding-001`, and indexes chunks in `FAISS`
- **Session-Cached Indexing:** Embeds each uploaded PDF only once per session to keep queries fast and conserve API quota
- **Grounded Answers & Citations:** Restricts responses to retrieved document chunks and displays expandable page citations under every answer
- **Configurable Retrieval:** Sidebar controls to switch Gemini models, adjust the number of retrieved chunks (`k`), and clear chat history

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Chat UI & Session State)
- **LangChain (`langchain-core`, `langchain-community`, `langchain-text-splitters`, `langchain-google-genai`)**
- **PyPDF & FAISS (`faiss-cpu`)** (PDF parsing & local vector search)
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