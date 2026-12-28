import sqlite3
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

load_dotenv()

DB_PATH = Path(__file__).parent / "chat_history.db"

app = FastAPI(
    title="Full-Stack AI Studio API",
    description="FastAPI backend with SQLite conversation persistence, personas, and Gemini.",
)


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def save_message(session_id: str, role: str, content: str):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO messages (session_id, role, content) VALUES (?, ?, ?)",
            (session_id, role, content),
        )


def get_session_messages(session_id: str) -> list[dict]:
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            "SELECT role, content, created_at FROM messages WHERE session_id = ? ORDER BY id ASC",
            (session_id,),
        ).fetchall()
    return [{"role": r[0], "content": r[1], "created_at": r[2]} for r in rows]


def extract_text(content) -> str:
    if isinstance(content, list):
        return "".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        ).strip()
    return str(content).strip()


init_db()


class ChatRequest(BaseModel):
    session_id: str = "default"
    prompt: str
    system_prompt: str = "You are a helpful AI assistant."
    temperature: float = Field(default=0.5, ge=0.0, le=1.0)


@app.get("/health")
async def health_check():
    return {
        "status": "online",
        "database": DB_PATH.name,
        "model": "gemini-3.5-flash-lite",
    }


@app.get("/sessions")
async def list_sessions():
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            "SELECT DISTINCT session_id FROM messages ORDER BY session_id ASC"
        ).fetchall()
    return {"sessions": [r[0] for r in rows]}


@app.get("/history/{session_id}")
async def get_history(session_id: str):
    return {"session_id": session_id, "messages": get_session_messages(session_id)}


@app.delete("/history/{session_id}")
async def clear_history(session_id: str):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("DELETE FROM messages WHERE session_id = ?", (session_id,))
    return {"session_id": session_id, "deleted_messages": cursor.rowcount}


@app.post("/chat")
async def chat(request: ChatRequest):
    if not request.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty.")

    try:
        save_message(request.session_id, "user", request.prompt.strip())

        history = get_session_messages(request.session_id)
        messages = [("system", request.system_prompt)]
        for msg in history:
            role = "human" if msg["role"] == "user" else "ai"
            messages.append((role, msg["content"]))

        llm = ChatGoogleGenerativeAI(
            model="gemini-3.5-flash-lite",
            temperature=request.temperature,
        )
        response = llm.invoke(messages)
        reply_text = extract_text(response.content)

        save_message(request.session_id, "assistant", reply_text)

        return {
            "session_id": request.session_id,
            "response": reply_text,
            "temperature_used": request.temperature,
            "total_messages": len(history) + 1,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))