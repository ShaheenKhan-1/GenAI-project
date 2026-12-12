# 07 - AI Data Analysis Assistant

An interactive data analysis web app built with **Streamlit**, **Pandas**, **LangChain**, and the **Google Gemini API**. Upload any `.csv` or `.xlsx` dataset, preview its rows, and ask natural-language questions that an autonomous agent answers by generating and running Pandas code.

## Features
- **CSV & Excel Support:** Upload `.csv` or `.xlsx` files with instant row/column metrics and a 5-row preview
- **Autonomous Pandas Execution:** Combines `create_agent` with custom `@tool` functions (`get_dataset_info` and `run_pandas_code`) to compute aggregations, groupings, and filters
- **Model Switcher:** Toggle between `gemini-3.5-flash-lite` and `gemini-4-hydrogen` from the sidebar

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Web UI & DataFrame Preview)
- **Pandas & OpenPyXL** (CSV/Excel loading & data manipulation)
- **LangChain & LangChain Google GenAI** (`create_agent`, `@tool`, `ChatGoogleGenerativeAI`)
- **python-dotenv** (API key management)

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Add your Gemini API key**
   Create a `.env` file in the repository root (or this folder):
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

3. **Run the app**
   ```bash
   streamlit run data-analysis-app.py
   ```