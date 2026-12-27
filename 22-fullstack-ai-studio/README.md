# 22 - Full-Stack AI Studio (FastAPI + Streamlit)

A decoupled full-stack AI application pairing a **FastAPI** backend (`backend_api.py`) with a **Streamlit** client (`frontend_app.py`). The frontend has zero LLM dependencies or API keys and communicates exclusively with the backend over HTTP JSON requests.

## Architecture
`Streamlit Frontend (Port 8501)` ──► `HTTP POST /chat` ──► `FastAPI Backend (Port 8000)` ──► `Google Gemini`

## Features
- **Decoupled Client-Server Design:** API keys and LangChain/Gemini logic stay isolated on the backend server
- **Pydantic Bounds Validation:** Enforces `temperature` between `0.0` and `1.0` via `Field(ge=0.0, le=1.0)`
- **Health Check Endpoint:** `GET /health` verifies server availability from the frontend sidebar
- **Multi-Persona Switching & HTTP Inspector:** Dynamically sends `system_prompt` and inspects raw JSON request/response payloads

## Tech Stack
- **Backend:** Python, FastAPI, Uvicorn, Pydantic, LangChain (`langchain-google-genai`), python-dotenv
- **Frontend:** Streamlit, Requests

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Add your Gemini API key**
   Ensure your `.env` file contains:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

3. **Start the FastAPI backend (Terminal 1)**
   ```bash
   uvicorn backend_api:app --reload
   ```

4. **Start the Streamlit frontend (Terminal 2)**
   ```bash
   streamlit run frontend_app.py
   ```