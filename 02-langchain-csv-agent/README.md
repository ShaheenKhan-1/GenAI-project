# 02 - LangChain CSV Agent

An AI-powered CSV data analyst built with **Streamlit**, **LangChain** (`create_agent`), and the **Google Gemini API**. Upload any CSV file and ask questions in plain English—the agent uses a custom Pandas tool (`query_csv`) to calculate accurate answers directly from your dataset.

## Features
- Upload and preview any `.csv` file in the browser
- Ask natural-language questions about your data (counts, averages, filtering, comparisons)
- Uses a custom LangChain `@tool` (`query_csv`) to run Pandas expressions on the DataFrame
- Powered by `gemini-4-hydrogen` via `langchain-google-genai`

## Tech Stack
- **Python 3.10+**
- **Streamlit** (UI)
- **LangChain** (`create_agent`, `@tool`)
- **LangChain Google GenAI** (`ChatGoogleGenerativeAI`)
- **Pandas** (DataFrame processing)
- **python-dotenv** (API key management)

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt