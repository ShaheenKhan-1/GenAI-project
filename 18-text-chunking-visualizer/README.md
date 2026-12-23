# 18 - Text Chunking Visualizer

A lightweight, interactive text chunking playground built with **Streamlit** and **LangChain (`langchain-text-splitters`)**. Upload a `.txt`/`.md` file or paste text, tune chunk size and overlap in real time, and filter the resulting chunks by keyword.

## Features
- **File Upload or Text Input:** Upload `.txt` / `.md` files or paste custom text directly in the app
- **Live Splitter Controls:** Adjust `chunk_size` and `chunk_overlap` via sidebar sliders using `RecursiveCharacterTextSplitter`
- **Keyword Filter:** Quickly filter chunks containing a specific word or phrase
- **Zero API Keys Required:** Runs 100% locally with no external LLM calls

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Interactive Web UI)
- **LangChain (`langchain-text-splitters`)** (`RecursiveCharacterTextSplitter`)

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app**
   ```bash
   streamlit run app.py
   ```