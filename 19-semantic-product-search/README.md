# 19 - Semantic Product Search

A semantic search engine built with **Streamlit**, **LangChain**, **Google Gemini Embeddings**, and **FAISS**. Search a built-in catalog of laptops, phones, and tablets—or upload your own CSV—using natural-language queries that match meaning rather than exact keywords.

## Features
- **Meaning-Based Search:** Uses `models/gemini-embedding-001` to embed product descriptions and queries into vector space
- **Fast FAISS Indexing:** Indexes vectors locally with `FAISS.from_texts` and caches the index via `@st.cache_resource`
- **Built-In Catalog + CSV Upload:** Works out of the box with 12 sample products or any custom CSV containing `title` and `description` columns
- **Ranked Results:** Returns the top-K closest matches along with their L2 distance scores

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Web UI & Caching)
- **LangChain (`langchain-community`, `langchain-google-genai`)** (Embeddings & Vector Store)
- **FAISS (`faiss-cpu`)** (Similarity Search)
- **Pandas & python-dotenv** (Data Handling & API Key Management)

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