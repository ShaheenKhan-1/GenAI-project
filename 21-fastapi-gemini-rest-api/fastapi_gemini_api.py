from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel

load_dotenv()

app = FastAPI(
    title="FastAPI + Gemini AI REST API",
    description="A lightweight REST API wrapping Google Gemini with FastAPI and Pydantic validation.",
)

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.3)

class PromptRequest(BaseModel):
    prompt:str
    system_prompt: str = "You are a helpful AI assistant."
    
@app.get("/")
async def root():
    return{
        "message": "Welcome to the Gemini API REST API! Visit /docs to test the endpoints."
    }
    
@app.post("/generate")
async def generate_text(request: PromptRequest):
    if not request.prompt.strip():
        raise HTTPException(status_code = 400, detail= "Prompt cannot be empty.")
    
    try:
        messages = [
            ("system", request.system_prompt),
            ("human", request.prompt),
        ]
        response = llm.invoke(messages)
        return {"response": response.content.strip()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
                