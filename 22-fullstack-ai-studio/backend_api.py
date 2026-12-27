from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

load_dotenv()

app = FastAPI(
    title="Full-Stack AI Studio API",
    description="FastAPI backend powering the Streamlit Multi-Persona AI Studio.",
)


class ChatRequest(BaseModel):
    prompt: str
    system_prompt: str = "You are a helpful AI assistant."
    temperature: float = Field(default=0.5, ge=0.0, le=1.0)


@app.get("/health")
async def health_check():
    return {"status": "online", "model": "gemini-3.5-flash-lite"}


@app.post("/chat")
async def chat(request: ChatRequest):
    if not request.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty.")

    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-3.5-flash-lite",
            temperature=request.temperature,
        )
        messages = [
            ("system", request.system_prompt),
            ("human", request.prompt),
        ]
        response = llm.invoke(messages)
        content = response.content

        if isinstance(content, list):
            reply_text = "".join(
                block.get("text", "") if isinstance(block, dict) else str(block)
                for block in content
            ).strip()
        else:
            reply_text = str(content).strip()

        return {
            "response": reply_text,
            "temperature_used": request.temperature,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))