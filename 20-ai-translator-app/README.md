# 20 - AI Translator App

A lightweight language translation web app built with **Streamlit**, **LangChain LCEL**, and the **Google Gemini API**. Translate text between multiple languages with automatic source-language detection, tone control, and one-click `.txt` export.

## Features
- **Modern LangChain LCEL Pipeline:** Uses `ChatPromptTemplate | ChatGoogleGenerativeAI | StrOutputParser()`
- **Auto-Detect & Multi-Language Support:** Translates between 10 major languages with automatic source detection
- **Tone Control:** Switch between Natural, Formal, and Casual translation styles
- **One-Click Export:** Persists output in session state and exports directly to `translation.txt`

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Web UI & File Export)
- **LangChain (`langchain-core`, `langchain-google-genai`)** (LCEL Chain)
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

3. **Run the app**
   ```bash
   streamlit run app.py
   ```