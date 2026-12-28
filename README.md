<div align="center">

# Generative AI & LLM Engineering Portfolio

**A collection of 22 hands-on Generative AI apps, multimodal tools, RAG pipelines, autonomous agents, and FastAPI backends built with Python, Google Gemini, LangChain, Streamlit, and Cloudflare Workers AI.**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-API-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![LangChain](https://img.shields.io/badge/LangChain-LCEL_%26_Agents-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://www.langchain.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-REST_Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Web_UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-0467DF?style=for-the-badge&logo=meta&logoColor=white)](https://github.com/facebookresearch/faiss)
[![Cloudflare](https://img.shields.io/badge/Cloudflare-Workers_AI-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://developers.cloudflare.com/workers-ai/)

</div>

---

## Architecture Progression

Each subfolder is a self-contained project with its own `requirements.txt` and `README.md`, progressing from foundational prompting to a production-style REST API backend:

```text
Level 1: Prompting & LCEL       ──► Prompt templates, session memory, streaming, structured writers
Level 2: Multimodal AI          ──► Text-to-image (FLUX.1), native PDF vision, browser speech-to-text
Level 3: Autonomous Agents      ──► DuckDuckGo + scraper tools, RSS function calling, CSV/Pandas agents
Level 4: RAG & Vector Search    ──► Text chunking, Gemini embeddings, FAISS retrieval & citations
Level 5: Production Backends    ──► FastAPI REST microservice, Pydantic validation, Swagger UI docs
```

---

## Featured Projects
* **[22 - Full-Stack AI Studio](./22-fullstack-ai-studio)** — Decoupled `Streamlit` client + `FastAPI` backend with zero API keys on the frontend, Pydantic bounds validation, and a live HTTP/JSON inspector.
* **[21 - FastAPI Gemini REST API](./21-fastapi-gemini-rest-api)** — Production-style REST backend wrapping Google Gemini with Pydantic schema validation, HTTP error handling, and interactive Swagger UI (`/docs`).
* **[12 - RAG PDF Chatbot](./12-rag-pdf-chatbot)** — End-to-end Retrieval-Augmented Generation over any PDF using Gemini embeddings, FAISS vector search, and page-level source citations.
* **[15 - Pandas DataFrame Agent](./15-pandas-dataframe-agent)** — LangChain + Gemini data agent that answers natural-language questions and renders Matplotlib charts inside Streamlit.
* **[19 - Semantic Product Search](./19-semantic-product-search)** — Intent-based product search over a built-in catalog or custom CSV using Gemini Embeddings and cached FAISS indexing.
* **[06 - AI Image Generator](./06-ai-image-generator)** — Text-to-image Streamlit web app powered by Cloudflare Workers AI (`FLUX.1-schnell`).

---

## Project Directory

### 1. Backend APIs & Full-Stack Architecture
| # | Project | Description | Key Stack |
| :-: | :--- | :--- | :--- |
| 21 | [FastAPI Gemini REST API](./21-fastapi-gemini-rest-api) | REST backend exposing validated `GET` and `POST` Gemini endpoints with auto-generated Swagger UI (`/docs`) | FastAPI, Uvicorn, Pydantic |
| 22 | [Full-Stack AI Studio](./22-fullstack-ai-studio) | Decoupled FastAPI backend + Streamlit client with SQLite multi-session persistence, personas, temperature validation, and JSON inspector | FastAPI, SQLite, Streamlit |

### 2. RAG, Vector Search & Multi-Agent Systems
| # | Project | Description | Key Stack |
| :-: | :--- | :--- | :--- |
| 12 | [RAG PDF Chatbot](./12-rag-pdf-chatbot) | Chat with any PDF using Gemini embeddings, FAISS vector search, and page-level source citations | LangChain, FAISS, Gemini Embeddings |
| 13 | [Tool-Calling AI News Agent](./13-tool-calling-news-agent) | Gemini automatic function-calling agent that answers general questions directly or fetches live news via RSS | Gemini Tool Calling, RSS |
| 15 | [Pandas DataFrame Agent](./15-pandas-dataframe-agent) | LangChain + Gemini DataFrame agent that answers data questions and renders Matplotlib charts in Streamlit | LangChain, Pandas, Matplotlib |
| 18 | [Text Chunking Visualizer](./18-text-chunking-visualizer) | Interactive Streamlit app to split `.txt` / `.md` files or text with live chunk size, overlap, and keyword filtering | Streamlit, LangChain Text Splitters |
| 19 | [Semantic Product Search](./19-semantic-product-search) | Semantic search engine over a product catalog or custom CSV using Gemini Embeddings and FAISS | FAISS, Gemini Embeddings, Pandas |

### 3. Autonomous AI Agents
| # | Project | Description | Key Stack |
| :-: | :--- | :--- | :--- |
| 02 | [LangChain CSV Agent](./02-langchain-csv-agent) | Upload any CSV file and analyze it in plain English using a custom Pandas tool | LangChain Agents, Pandas |
| 05 | [Web Search AI Agent](./05-web-search-agent) | Autonomous web research agent combining DuckDuckGo search and a custom BeautifulSoup scraper tool | LangChain, DuckDuckGo, BeautifulSoup |
| 07 | [AI Data Analysis Assistant](./07-ai-data-analysis-assistant) | Upload CSV or Excel files and query them in plain English via an autonomous Pandas agent | LangChain, Pandas, Streamlit |

### 4. Image & Multimodal Apps
| # | Project | Description | Key Stack |
| :-: | :--- | :--- | :--- |
| 06 | [AI Image Generator](./06-ai-image-generator) | Text-to-image Streamlit web app powered by Cloudflare Workers AI (`FLUX.1-schnell`) | Cloudflare Workers AI, Streamlit |
| 11 | [Native Multimodal PDF Chatbot](./11-native-pdf-chatbot) | Chat with PDFs (text, charts, tables, scans) using Gemini's native Files API without RAG | Gemini Files API, Streamlit |
| 14 | [AI Speech-to-Text App](./14-speech-to-text-app) | Record voice in the browser and transcribe it to downloadable text using Gemini native audio | Gemini Audio, Streamlit |

### 5. Chatbots, LCEL & Prompt Workflows
| # | Project | Description | Key Stack |
| :-: | :--- | :--- | :--- |
| 01 | [Professor Gemini](./01-professor-gemini) | Interactive concept explainer powered by the Gemini API & Streamlit | Gemini API, Streamlit |
| 03 | [LangChain Chatbot](./03-langchain-chatbot) | Conversational chatbot with session memory, custom personas, and reset controls | LangChain, Session Memory |
| 04 | [LangChain LCEL Web App](./04-langchain-lcel-webapp) | Role-based prompt assistant built with LangChain LCEL (`PromptTemplate` + `StrOutputParser`) | LangChain LCEL, Streamlit |
| 08 | [Minimal AI Chatbot](./08-streamlit-ai-chatbot) | Lightweight ChatGPT-style chatbot with multi-turn memory | Streamlit, Gemini |
| 09 | [AI Recipe Generator](./09-ai-recipe-generator) | Generate custom step-by-step recipes from available ingredients using LangChain LCEL & Gemini | LangChain LCEL, Gemini |
| 10 | [AI Text Summarizer](./10-ai-text-summarizer) | Summarize pasted text or `.txt` / `.md` files with style/length controls and compression metrics | LangChain, Streamlit |
| 16 | [AI Resume Writer](./16-ai-resume-writer) | Turns plain-text background details into a downloadable ATS-friendly resume | LangChain LCEL, Streamlit |
| 17 | [AI Storyteller App](./17-ai-storyteller-app) | Generates customizable short stories by topic, genre, and length with downloadable output | LangChain LCEL, Streamlit |
| 20 | [AI Translator App](./20-ai-translator-app) | Multi-language translator with auto-detect, tone control, and downloadable output | LangChain LCEL, Streamlit |

---

## General Setup

### 1. Clone the repository
```bash
git clone [https://github.com/ShaheenKhan-1/GenAI-project.git](https://github.com/ShaheenKhan-1/GenAI-project.git)
cd GenAI-project
```

### 2. Configure environment variables
Create a `.env` file in the repository root and add the keys required by the project you want to run:
```env
GEMINI_API_KEY=your_gemini_api_key_here
CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id_here
CLOUDFLARE_API_TOKEN=your_cloudflare_api_token_here
```

### 3. Install dependencies & run any project
Navigate into a project folder, install its requirements, and launch it (check each folder's `README.md` for the exact filename):

<details>
<summary><b>Streamlit Apps (Projects 01–20)</b></summary>

```bash
cd 06-ai-image-generator
pip install -r requirements.txt
streamlit run app.py
```
</details>

<details>
<summary><b>FastAPI & Full-Stack Apps (Projects 21–22)</b></summary>

**Project 21 (Backend only):**
```bash
cd 21-fastapi-gemini-rest-api
pip install -r requirements.txt
uvicorn fastapi_gemini_api:app --reload
```
Open `http://127.0.0.1:8000/docs` to test endpoints in Swagger UI.

**Project 22 (Backend + Frontend in 2 terminals):**
```bash
# Terminal 1 — FastAPI Backend
cd 22-fullstack-ai-studio
pip install -r requirements.txt
uvicorn backend_api:app --reload

# Terminal 2 — Streamlit Frontend
cd 22-fullstack-ai-studio
streamlit run frontend_app.py
```
</details>

---

## Future Roadmap
- [x] Build a decoupled full-stack AI app (FastAPI backend + Streamlit frontend)
- [x] Add conversation history persistence with SQLite
- [ ] Containerize backend services with Docker