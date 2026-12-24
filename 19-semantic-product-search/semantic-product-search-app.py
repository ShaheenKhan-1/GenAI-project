import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

st.set_page_config(page_title="Semantic Product Search", layout="centered")
st.title("Semantic Product Search")
st.caption("Search products by meaning and intent using Gemini Embeddings & FAISS.")

SAMPLE_PRODUCTS = pd.DataFrame(
    [
        {"title": "MacBook Air M3", "description": "Ultra-thin and lightweight laptop with Retina display, Touch ID, and all-day battery life for everyday productivity."},
        {"title": "Dell XPS 13", "description": "Compact 13.3-inch ultrabook with InfinityEdge screen, fast performance, and sleek aluminum build."},
        {"title": "ASUS ROG Strix G16", "description": "High-performance gaming laptop with dedicated RTX graphics, high-refresh-rate screen, and advanced cooling."},
        {"title": "Lenovo ThinkPad X1 Carbon", "description": "Durable business notebook with legendary keyboard, enterprise security, and long battery runtime."},
        {"title": "iPhone 15 Pro", "description": "Flagship smartphone with titanium design, pro-grade triple camera system for low-light photography, and crisp OLED screen."},
        {"title": "Google Pixel 8a", "description": "Affordable mid-range smartphone with AI photo editing, great camera quality, and clean Android software."},
        {"title": "Samsung Galaxy A15", "description": "Budget-friendly phone with large HD screen, reliable battery, and everyday performance at a low price."},
        {"title": "BlackBerry Key2", "description": "Business smartphone featuring a physical tactile keyboard and strong privacy and security controls."},
        {"title": "iPad Air", "description": "Versatile tablet with bright Liquid Retina display, Apple Pencil support, and fast chip for drawing and note-taking."},
        {"title": "Samsung Galaxy Tab S9", "description": "Premium Android tablet with vibrant AMOLED display, included stylus, and water-resistant metal body."},
        {"title": "Amazon Fire HD 10", "description": "Budget tablet built for streaming movies, reading e-books, and casual browsing with a 10-inch HD screen."},
        {"title": "HP Pavilion 15", "description": "Mid-range everyday laptop with spacious screen, comfortable keyboard, and solid value for students."},
    ]
)

uploaded_csv = st.file_uploader(
    "Upload a CSV with 'title' and 'description' columns (optional)",
    type=["csv"],
)

if uploaded_csv:
    df = pd.read_csv(uploaded_csv)
    if not {"title", "description"}.issubset(df.columns):
        st.error("Your CSV must have 'title' and 'description' columns.")
        st.stop()
else:
    df = SAMPLE_PRODUCTS

with st.expander(f"View Product Catalog ({len(df)} items)"):
    st.dataframe(df, use_container_width=True, hide_index=True)


@st.cache_resource(show_spinner="Building FAISS vector index...")
def build_vector_store(texts: tuple[str, ...], titles: tuple[str, ...]):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    metadatas = [{"title": t} for t in titles]
    return FAISS.from_texts(list(texts), embeddings, metadatas=metadatas)


clean_texts = tuple(df["description"].astype(str).str.lower().str.strip().tolist())
titles = tuple(df["title"].astype(str).tolist())

vector_store = build_vector_store(clean_texts, titles)

col1, col2 = st.columns([3, 1])
with col1:
    query = st.text_input(
        "What are you looking for?",
        placeholder="e.g., ultra thin notebook, good camera, budget phone, drawing tablet",
    )
with col2:
    top_k = st.number_input("Top Results", min_value=1, max_value=len(df), value=3)

if st.button("Search"):
    if not query.strip():
        st.warning("Please enter a search query first.")
    else:
        results = vector_store.similarity_search_with_score(query.lower().strip(), k=int(top_k))
        st.subheader(f"Top {len(results)} Matches")

        for rank, (doc, distance) in enumerate(results, start=1):
            with st.container(border=True):
                st.markdown(f"**#{rank} {doc.metadata['title']}** &nbsp;·&nbsp; `L2 distance: {distance:.3f}`")
                st.write(doc.page_content.capitalize())