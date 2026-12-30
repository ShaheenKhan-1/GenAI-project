<div align="center">

# Generative AI & LLM Engineering Portfolio

**22 hands-on Generative AI applications spanning prompt engineering, multimodal tools, autonomous agents, RAG pipelines, CLI utilities, and a FastAPI REST backend built with Python, Google Gemini, LangChain, Streamlit, and Cloudflare Workers AI.**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-API-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![LangChain](https://img.shields.io/badge/LangChain-LCEL_%26_Agents-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://www.langchain.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-REST_Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Web_UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-0467DF?style=for-the-badge&logo=meta&logoColor=white)](https://github.com/facebookresearch/faiss)
[![Cloudflare](https://img.shields.io/badge/Cloudflare-Workers_AI-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://developers.cloudflare.com/workers-ai/)

</div>

---

## Overview & Engineering Progression

Every numbered directory is a self-contained application with its own `requirements.txt` and `README.md`. The repository follows a structured progression from foundational LLM scripts to a production-style REST API backend:

```text
Level 1: Prompting & LCEL       ──► Prompt templates, session memory, streaming, structured writers
Level 2: Multimodal AI          ──► Text-to-image (FLUX.1), PDF text + figure analysis, browser speech-to-text
Level 3: Autonomous Agents      ──► DuckDuckGo + BeautifulSoup tools, RSS function calling, Pandas agents
Level 4: RAG & Vector Search    ──► Text chunking, Gemini embeddings, FAISS semantic search & citations
Level 5: Production Backends    ──► FastAPI REST microservice, Pydantic validation, Swagger UI docs
```

> **Looking for the Full-Stack Spin-Off?** The decoupled full-stack evolution of this series—featuring a **FastAPI backend, SQLite multi-session persistence, Streamlit client, and Docker containerization**—lives in its own standalone repository: **[Full-Stack AI Studio](https://github.com/ShaheenKhan-1/fullstack-ai-studio)**.

---

## Highlighted Projects

| Project | What Makes It Stand Out |
| :--- | :--- |
| **[22 - Research Paper Summarizer](./22-research-paper-summarizer)** | Multimodal CLI pipeline that extracts PDF text and figures in memory, chunks long papers, analyzes charts with Gemini Vision, and exports structured Markdown reports with automatic model fallback. |
| **[21 - FastAPI Gemini REST API](./21-fastapi-gemini-rest-api)** | Standalone REST microservice wrapping Google Gemini with Pydantic request validation, structured HTTP error handling, and interactive Swagger UI (`/docs`). |
| **[12 - RAG PDF Chatbot](./12-rag-pdf-chatbot)** | End-to-end Retrieval-Augmented Generation over arbitrary PDFs using Gemini embeddings, FAISS similarity search, and page-level source citations. |
| **[15 - Pandas DataFrame Agent](./15-pandas-dataframe-agent)** | Autonomous LangChain + Gemini data analyst that answers natural-language questions and renders Matplotlib visualizations inside Streamlit. |
| **[19 - Semantic Product Search](./19-semantic-product-search)** | Intent-based product discovery over a built-in catalog or custom CSV using Gemini Embeddings and cached FAISS vector indexing. |
| **[06 - AI Image Generator](./06-ai-image-generator)** | Text-to-image Streamlit web app powered by Cloudflare Workers AI (`FLUX.1-schnell`). |

---

## Complete Project Directory

### 1. Backend APIs
| # | Project | Description | Core Stack |
| :-: | :--- | :--- | :--- |
| 21 | [FastAPI Gemini REST API](./21-fastapi-gemini-rest-api) | REST backend exposing validated `GET` and `POST` Gemini endpoints with auto-generated Swagger UI (`/docs`) | FastAPI, Uvicorn, Pydantic |

### 2. RAG, Vector Search & Data Agents
| # | Project | Description | Core Stack |
| :-: | :--- | :--- | :--- |
| 19 | [Semantic Product Search](./19-semantic-product-search) | Semantic search engine over a product catalog or custom CSV using Gemini Embeddings and FAISS | FAISS, Gemini Embeddings, Pandas |
| 18 | [Text Chunking Visualizer](./18-text-chunking-visualizer) | Interactive playground to split `.txt` / `.md` files or raw text with live chunk size, overlap, and keyword filtering | Streamlit, LangChain Text Splitters |
| 15 | [Pandas DataFrame Agent](./15-pandas-dataframe-agent) | LangChain + Gemini DataFrame agent that answers analytical questions and renders Matplotlib charts in Streamlit | LangChain, Pandas, Matplotlib |
| 13 | [Tool-Calling AI News Agent](./13-tool-calling-news-agent) | Gemini automatic function-calling agent that answers general queries directly or fetches live headlines via RSS | Gemini Tool Calling, RSS |
| 12 | [RAG PDF Chatbot](./12-rag-pdf-chatbot) | Chat with any PDF using Gemini embeddings, FAISS vector search, and page-level source citations | LangChain, FAISS, Gemini Embeddings |

### 3. Autonomous Agents
| # | Project | Description | Core Stack |
| :-: | :--- | :--- | :--- |
| 07 | [AI Data Analysis Assistant](./07-ai-data-analysis-assistant) | Upload CSV or Excel files and query them in plain English via an autonomous Pandas agent | LangChain, Pandas, Streamlit |
| 05 | [Web Search AI Agent](./05-web-search-agent) | Autonomous web research agent combining DuckDuckGo search and a custom BeautifulSoup scraper tool | LangChain, DuckDuckGo, BeautifulSoup |
| 02 | [LangChain CSV Agent](./02-langchain-csv-agent) | Upload any CSV file and analyze it in plain English using a custom Pandas tool | LangChain Agents, Pandas |

### 4. Multimodal & Image Applications
| # | Project | Description | Core Stack |
| :-: | :--- | :--- | :--- |
| 22 | [Research Paper Summarizer](./22-research-paper-summarizer) | CLI tool that extracts PDF text and figures, summarizes overlapping chunks, analyzes diagrams, and exports a structured `.md` report with retry/fallback handling | Google GenAI, PyMuPDF, Pillow |
| 14 | [AI Speech-to-Text App](./14-speech-to-text-app) | Record voice directly in the browser and transcribe it to downloadable text using Gemini native audio | Gemini Audio, Streamlit |
| 11 | [Native Multimodal PDF Chatbot](./11-native-pdf-chatbot) | Chat with PDFs (text, charts, tables, scans) using Gemini's native Files API without a RAG pipeline | Gemini Files API, Streamlit |
| 06 | [AI Image Generator](./06-ai-image-generator) | Text-to-image Streamlit web app powered by Cloudflare Workers AI (`FLUX.1-schnell`) | Cloudflare Workers AI, Streamlit |

### 5. Chatbots, LCEL & Prompt Workflows
| # | Project | Description | Core Stack |
| :-: | :--- | :--- | :--- |
| 20 | [AI Translator App](./20-ai-translator-app) | Multi-language translator with auto-detect, tone control, and downloadable output | LangChain LCEL, Streamlit |
| 17 | [AI Storyteller App](./17-ai-storyteller-app) | Customizable short-story generator by topic, genre, and length with `.txt` export | LangChain LCEL, Streamlit |
| 16 | [AI Resume Writer](./16-ai-resume-writer) | Converts plain-text career details into a structured, downloadable ATS-friendly resume | LangChain LCEL, Streamlit |
| 10 | [AI Text Summarizer](./10-ai-text-summarizer) | Summarizes pasted text or `.txt` / `.md` files with style/length controls and compression metrics | LangChain, Streamlit |
| 09 | [AI Recipe Generator](./09-ai-recipe-generator) | Generates step-by-step recipes from available ingredients using LangChain LCEL & Gemini | LangChain LCEL, Gemini |
| 08 | [Minimal AI Chatbot](./08-streamlit-ai-chatbot) | Lightweight ChatGPT-style interface with multi-turn session memory | Streamlit, Gemini |
| 04 | [LangChain LCEL Web App](./04-langchain-lcel-webapp) | Role-based prompt assistant built with LangChain LCEL (`PromptTemplate` + `StrOutputParser`) | LangChain LCEL, Streamlit |
| 03 | [LangChain Chatbot](./03-langchain-chatbot) | Conversational chatbot with session memory, custom personas, and reset controls | LangChain, Session Memory |
| 01 | [Professor Gemini](./01-professor-gemini) | Interactive concept explainer powered by the Gemini API & Streamlit | Gemini API, Streamlit |

---

## Quick Start

### 1. Clone the repository
```bash
git clone [https://github.com/ShaheenKhan-1/GenAI-project.git](https://github.com/ShaheenKhan-1/GenAI-project.git)
cd GenAI-project
```

### 2. Configure environment variables
Create a `.env` file in the repository root with the keys required by the project you want to run:
```env
GEMINI_API_KEY=your_gemini_api_key_here
CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id_here
CLOUDFLARE_API_TOKEN=your_cloudflare_api_token_here
```

### 3. Run a project
Open any project folder, install its dependencies, and start the app (check each folder's `README.md` for the exact entry file):

<details>
<summary><b>Streamlit Apps (Projects 01–20)</b></summary>

```bash
cd 06-ai-image-generator
pip install -r requirements.txt
streamlit run app.py
```
</details>

<details>
<summary><b>FastAPI Backend (Project 21)</b></summary>

```bash
cd 21-fastapi-gemini-rest-api
pip install -r requirements.txt
uvicorn fastapi_gemini_api:app --reload
```
Open `http://127.0.0.1:8000/docs` to test endpoints in Swagger UI.
</details>

<details>
<summary><b>CLI Tools (Project 22)</b></summary>

```bash
cd 22-research-paper-summarizer
pip install -r requirements.txt
python summarizer.py "path/to/paper.pdf"
```
</details>