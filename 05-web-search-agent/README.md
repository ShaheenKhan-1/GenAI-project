# 05 - Web Search AI Agent

An AI-powered web research agent built with **Streamlit**, **LangChain**, and the **Google Gemini API**. Ask any question—including current events—and the agent autonomously searches DuckDuckGo, scrapes relevant webpages with BeautifulSoup, and synthesizes a clear answer.

## Features
- **Autonomous Tool Use:** Combines `DuckDuckGoSearchRun` with a custom `@tool`-decorated `scrape_website` function using BeautifulSoup
- **Model & Agent Controls:** Switch between `gemini-4-hydrogen` and `gemini-3.8-flash`, adjust temperature, and cap maximum search iterations from the sidebar
- **Interactive Chat UI:** Full conversation history with `st.session_state` and live `st.status` progress indicators

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Chat UI & Sidebar Controls)
- **LangChain & LangChain Community** (`create_agent`, `@tool`, `DuckDuckGoSearchRun`)
- **LangChain Google GenAI** (`ChatGoogleGenerativeAI`)
- **ddgs, BeautifulSoup4 & Requests** (Live web search & HTML scraping)
- **python-dotenv** (API key management)

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt