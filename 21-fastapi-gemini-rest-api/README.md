# 21 - FastAPI Gemini REST API

A lightweight REST API backend for Generative AI built with **FastAPI**, **Uvicorn**, **Pydantic**, and the **Google Gemini API**. Exposes validated JSON endpoints with auto-generated interactive Swagger UI documentation.

## Features
- **RESTful AI Endpoints:** `GET /` health/welcome route and `POST /generate` for LLM text generation
- **Pydantic Request Validation:** Enforces typed JSON input (`prompt` and optional `system_prompt`) with automatic `422` validation errors
- **Interactive Swagger Docs:** Test endpoints directly in the browser at `/docs` with zero frontend code required
- **Error Handling:** Clean HTTP `400` and `500` responses via `HTTPException`

## Tech Stack
- **Python 3.10+**
- **FastAPI & Uvicorn** (ASGI Web Framework & Server)
- **Pydantic** (Request Schema Validation)
- **LangChain (`langchain-google-genai`)** (Google Gemini Integration)
- **python-dotenv** (API key management)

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

3. **Start the API server**
   ```bash
   uvicorn app:app --reload
   ```

4. **Test in your browser**
   - Root endpoint: `http://127.0.0.1:8000/`
   - Interactive Swagger UI: `http://127.0.0.1:8000/docs`