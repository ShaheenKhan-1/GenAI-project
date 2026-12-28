# 22 - Full-Stack AI Studio (FastAPI + Streamlit + SQLite)

A decoupled full-stack AI chat studio pairing a **FastAPI** backend (`backend_api.py`), **SQLite** conversation persistence (`chat_history.db`), and a **Streamlit** frontend (`frontend_app.py`). The frontend has zero LLM dependencies or API keys and communicates exclusively with the backend over HTTP JSON requests.

## Architecture
```text
Streamlit Chat UI (Port 8501) ◄── HTTP JSON ──► FastAPI Backend (Port 8000) ◄──► SQLite (chat_history.db)
                                                           │
                                                           ▼
                                                     Google Gemini
```

## Features
- **Decoupled Client-Server Design:** API keys, database logic, and Gemini calls stay isolated on the backend server
- **Persistent SQLite Memory:** Automatically stores and reloads multi-turn conversation history across browser refreshes and server restarts using parameterized SQL queries
- **Multi-Session Isolation:** Create, switch between, and independently clear separate chat sessions (`default`, `dsa-prep`, etc.)
- **Persona Switching & Pydantic Validation:** Dynamically swaps `system_prompt` personas and enforces `temperature` between `0.0` and `1.0` via `Field(ge=0.0, le=1.0)`
- **Live HTTP & JSON Inspector:** Expandable panel showing the exact `POST /chat` request payload and backend JSON response

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Check backend, model, and SQLite database status |
| `GET` | `/sessions` | List all saved session IDs |
| `GET` | `/history/{session_id}` | Retrieve ordered message history for a session |
| `POST` | `/chat` | Save user prompt, send full session history to Gemini, and store the reply |
| `DELETE` | `/history/{session_id}` | Delete all saved messages for a specific session |

## Tech Stack
- **Backend:** Python, FastAPI, Uvicorn, Pydantic, SQLite (`sqlite3`), LangChain (`langchain-google-genai`), `python-dotenv`
- **Frontend:** Streamlit, Requests

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Add your Gemini API key**
   Ensure your root `.env` file contains:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

3. **Start the FastAPI backend (Terminal 1)**
   ```bash
   uvicorn backend_api:app --reload
   ```
   *(Swagger UI docs are available at `http://127.0.0.1:8000/docs`.)*

4. **Start the Streamlit frontend (Terminal 2)**
   ```bash
   streamlit run frontend_app.py
   ```

> **Note:** `chat_history.db` is created automatically on first run and is ignored by `.gitignore` so local conversations stay private.