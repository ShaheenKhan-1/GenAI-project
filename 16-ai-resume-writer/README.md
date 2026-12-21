# 16 - AI Resume Writer

A lightweight AI resume generator built with **Streamlit**, **LangChain LCEL**, and the **Google Gemini API**. Paste a plain-text description of your experience, education, and skills to generate a structured, ATS-friendly Markdown resume ready for download.

## Features
- **Modern LangChain LCEL Pipeline:** Uses `ChatPromptTemplate | ChatGoogleGenerativeAI | StrOutputParser()`
- **Role-Tailored Output:** Optional target role field adjusts the summary and phrasing to match the job
- **Structured Sections & Export:** Generates Personal Information, Summary, Education, Work Experience, and Skills with a one-click `.md` download button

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