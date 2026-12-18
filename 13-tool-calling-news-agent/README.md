# 13 - Tool-Calling AI News Agent

A lightweight tool-calling AI agent built with **Streamlit** and the **Google GenAI SDK (`google-genai`)**. Gemini automatically decides whether to answer a question directly or call a live Python news tool backed by **Google News RSS**.

## Features
- **Automatic Function Calling:** Passes a Python function (`get_latest_news`) directly to `gemini-3.5-flash-lite`, letting the SDK handle tool selection, execution, and final answer synthesis
- **Zero Extra API Keys:** Fetches live headlines via Google News RSS—only `GEMINI_API_KEY` is required
- **Clean Streamlit UI:** Minimal single-input interface for testing both direct answers and live news queries

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Web UI)
- **Google GenAI SDK (`google-genai`)** (Automatic Function Calling)
- **Requests & ElementTree** (Google News RSS fetching & XML parsing)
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