import streamlit as st
from langchain_text_splitters import RecursiveCharacterTextSplitter

st.set_page_config(page_title="Text Chunking Visualizer", layout="centered")
st.title("Text Chunking Visualizer")
st.caption("Upload a file or paste text, adjust the sliders, and filter the resulting chunks.")

with st.sidebar:
    st.subheader("Splitter Settings")
    chunk_size = st.slider("Chunk Size (characters)", 50, 1000, 300, step=25)
    chunk_overlap = st.slider(
        "Chunk Overlap (characters)",
        0,
        chunk_size - 1,
        min(50, chunk_size - 1),
        step=10,
    )

uploaded_file = st.file_uploader("Upload a .txt or .md file (optional)", type=["txt", "md"])
default_text = (
    uploaded_file.getvalue().decode("utf-8", errors="ignore")
    if uploaded_file
    else "Paste any long article, notes, or document here to see how LangChain splits it into smaller chunks."
)

text = st.text_area("Text to split:", value=default_text, height=180)
search_word = st.text_input("Filter chunks by keyword (optional):", placeholder="e.g., LangChain")

if text.strip():
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    chunks = splitter.split_text(text)

    if search_word.strip():
        chunks = [c for c in chunks if search_word.lower() in c.lower()]

    st.subheader(f"Showing {len(chunks)} Chunk(s)")

    if not chunks:
        st.warning("No chunks match that keyword.")
    else:
        for i, chunk in enumerate(chunks, start=1):
            with st.expander(f"Chunk {i} ({len(chunk)} characters)", expanded=True):
                st.write(chunk)
else:
    st.info("Enter some text or upload a file above to see the chunks.")