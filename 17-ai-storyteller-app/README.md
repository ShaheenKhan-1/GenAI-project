# 17 - AI Storyteller App

A lightweight creative writing web app built with **Streamlit**, **LangChain LCEL**, and the **Google Gemini API**. Enter any topic, pick a genre and length, and generate a formatted short story ready to read or download.

## Features
- **Modern LangChain LCEL Chain:** Uses `ChatPromptTemplate | ChatGoogleGenerativeAI | StrOutputParser()`
- **Customizable Storytelling:** Choose genre and target length with higher model temperature (`0.8`) for creative output
- **One-Click Export:** Saves the generated story in session state with a `.txt` download button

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