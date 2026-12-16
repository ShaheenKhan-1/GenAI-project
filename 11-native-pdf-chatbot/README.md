# 11 - Native Multimodal PDF Chatbot (No RAG)

A multimodal PDF chat app built with **Streamlit** and the **Google GenAI SDK (`google-genai`)**. Instead of text extraction, chunking, or vector databases, it uploads the raw PDF directly to the **Gemini Files API**, allowing the model to natively understand text, tables, charts, diagrams, and scanned pages.

## Features
- **Native Multimodal Understanding:** Reads layouts, charts, tables, and scanned PDFs without `PyPDF` or OCR pipelines
- **Session-Cached File Upload:** Uploads each PDF to the Gemini Files API once per session and cleans up previous files automatically
- **Multi-Turn Memory & Token Tracking:** Retains recent conversation context and displays per-turn input/output token counts to compare directly against RAG
- **Model Switching:** Toggle between `gemini-3.5-flash-lite` and `gemini-4-hydrogen` from the sidebar

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Chat UI & Session State)
- **Google GenAI SDK (`google-genai`)** (Files API & Multimodal Generation)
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