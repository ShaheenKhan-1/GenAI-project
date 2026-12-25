# GenAI Projects

A growing collection of Generative AI apps, chatbots, and agents built with **Python**, **Streamlit**, **LangChain**, the **Google Gemini API**, and **Cloudflare Workers AI**.

## Projects

### Chatbots & Prompts
| # | Project | Description |
| :-: | :--- | :--- |
| 01 | [Professor Gemini](./01-professor-gemini) | Interactive concept explainer powered by the Gemini API & Streamlit |
| 03 | [LangChain Chatbot](./03-langchain-chatbot) | Conversational chatbot with session memory, custom personas, and reset controls |
| 04 | [LangChain LCEL Web App](./04-langchain-lcel-webapp) | Role-based prompt assistant built with LangChain LCEL (`PromptTemplate` + `StrOutputParser`) |
| 08 | [Minimal AI Chatbot](./08-streamlit-ai-chatbot) | Lightweight ChatGPT-style chatbot with multi-turn memory |
| 09 | [AI Recipe Generator](./09-ai-recipe-generator) | Generate custom step-by-step recipes from available ingredients using LangChain LCEL & Gemini |
| 10 | [AI Text Summarizer](./10-ai-text-summarizer) | Summarize pasted text or `.txt`/`.md` files with style/length controls and compression metrics |
| 16 | [AI Resume Writer](./16-ai-resume-writer) | LangChain LCEL + Gemini app that turns plain-text background details into a downloadable ATS-friendly resume |
| 17 | [AI Storyteller App](./17-ai-storyteller-app) | LangChain LCEL + Gemini app that generates customizable short stories by topic, genre, and length |
| 20 | [AI Translator App](./20-ai-translator-app) | LangChain LCEL + Gemini translator with auto-detect, tone control, and downloadable output |

### AI Agents
| # | Project | Description |
| :-: | :--- | :--- |
| 02 | [LangChain CSV Agent](./02-langchain-csv-agent) | Upload any CSV file and analyze it in plain English using a custom Pandas tool |
| 05 | [Web Search AI Agent](./05-web-search-agent) | Autonomous web research agent combining DuckDuckGo search and a custom BeautifulSoup scraper tool |
| 07 | [AI Data Analysis Assistant](./07-ai-data-analysis-assistant) | Upload CSV or Excel files and query them in plain English via an autonomous Pandas agent |

### Image & Multimodal
| # | Project | Description |
| :-: | :--- | :--- |
| 06 | [AI Image Generator](./06-ai-image-generator) | Text-to-image Streamlit web app powered by Cloudflare Workers AI (`FLUX.1-schnell`) |
| 11 | [Native Multimodal PDF Chatbot](./11-native-pdf-chatbot) | Chat with PDFs (text, charts, tables, scans) using Gemini's native Files API without RAG |
| 14 | [AI Speech-to-Text App](./14-speech-to-text-app) | Record voice in the browser and transcribe it to downloadable text using Gemini native audio |

### RAG & Multi-Agent Systems
| # | Project | Description |
| :---: | :--- | :--- |
| 12 | [RAG PDF Chatbot](./12-rag-pdf-chatbot) | Chat with any PDF using Gemini embeddings, FAISS vector search, and page-level source citations |
| 13 | [Tool-Calling AI News Agent](./13-tool-calling-news-agent) | Gemini automatic function-calling agent that answers general questions directly or fetches live news via RSS |
| 15 | [Pandas DataFrame Agent](./15-pandas-dataframe-agent) | LangChain + Gemini DataFrame agent that answers data questions and renders Matplotlib charts in Streamlit |
| 18 | [Text Chunking Visualizer](./18-text-chunking-visualizer) | Interactive Streamlit app to split `.txt`/`.md` files or text with live chunk size, overlap, and keyword filtering |
| 19 | [Semantic Product Search](./19-semantic-product-search) | Semantic search engine over a product catalog or custom CSV using Gemini Embeddings and FAISS |

---

## General Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/ShaheenKhan-1/GenAI-project.git](https://github.com/ShaheenKhan-1/GenAI-project.git)
   cd GenAI-project
   ```

2. **Configure environment variables**
   Create a `.env` file in the repository root and add the keys required by the project you want to run:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id_here
   CLOUDFLARE_API_TOKEN=your_cloudflare_api_token_here
   ```

3. **Install dependencies & run any project**
   Navigate into a project folder, install its requirements, and launch the Streamlit app (check each folder's `README.md` for the exact filename):
   ```bash
   cd 06-ai-image-generator
   pip install -r requirements.txt
   streamlit run app.py
   ```
