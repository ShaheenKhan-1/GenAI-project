# 10 - AI Text Summarizer

A text summarization web app built with **Streamlit**, **LangChain LCEL**, and the **Google Gemini API**. Paste any text or upload a `.txt` / `.md` file to generate customizable summaries with word-count reduction metrics and one-click `.txt` export.

## Features
- **Flexible Input:** Paste text directly or upload `.txt` / `.md` files
- **Customizable Output:** Choose summary style (Concise Paragraph, Bullet Points, Executive TL;DR, Key Takeaways), target length, and Gemini model from the sidebar
- **Compression Metrics & Export:** Displays original vs. summary word counts, percentage reduction, and a download button for the generated summary

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Web UI, File Upload & Metrics)
- **LangChain Core & LangChain Google GenAI** (`ChatPromptTemplate`, `StrOutputParser`, `ChatGoogleGenerativeAI`)
- **python-dotenv** (API key management)

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Add your Gemini API key**
   Ensure your `.env` file in the repository root (or this folder) contains:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

3. **Run the app**
   ```bash
   streamlit run app.py
   ```