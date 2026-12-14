# 09 - AI Recipe Generator

An AI-powered recipe generator built with **Streamlit**, **LangChain LCEL**, and the **Google Gemini API**. Enter the ingredients you have available, optionally customize cuisine, dietary preferences, and cooking time, and generate a complete step-by-step recipe.

## Features
- **Ingredient-Based Generation:** Generates structured recipes with measurements, step-by-step instructions, and chef tips from any list of ingredients
- **Customizable Preferences:** Sidebar controls for cuisine style, dietary needs, and maximum cooking time
- **Modern LangChain LCEL:** Built with `ChatPromptTemplate | ChatGoogleGenerativeAI | StrOutputParser`

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Web UI & Sidebar Controls)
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