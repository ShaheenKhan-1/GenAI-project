# 04 - LangChain LCEL Web App

A role-based AI web app built with **Streamlit**, **LangChain (LCEL)**, and the **Google Gemini API**. Pick an assistant role, enter a prompt, and get a tailored response powered by a modern `PromptTemplate | LLM | StrOutputParser` chain.

## Features
- **Modern LCEL Chaining:** Uses the pipe operator (`prompt | llm | StrOutputParser()`) instead of the deprecated `LLMChain`
- **Dynamic Prompt Templates:** Injects both the selected assistant role and user prompt into a `PromptTemplate`
- **Role Selector UI:** Switch between Helpful Assistant, Teacher, Travel Guide, Chef, and Tech Support in one click

## Tech Stack
- **Python 3.10+**
- **Streamlit** (UI)
- **LangChain Core** (`PromptTemplate`, `StrOutputParser`, LCEL)
- **LangChain Google GenAI** (`ChatGoogleGenerativeAI` with `gemini-4-hydrogen`)
- **python-dotenv** (API key management)

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt