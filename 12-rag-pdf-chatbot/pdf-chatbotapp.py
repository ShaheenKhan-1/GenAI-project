import os 
import tempfile

import streamlit as st
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import(
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

st.set_page_config(page_title="RAG PDF Chatbot", layout="wide")
st.title("RAG PDF Chatbot")
st.caption("Upload a Pdf and ask questions grounded in its content with page citations.")

with st.sidebar:
    st.subheader("Settings")
    model_choice = st.selectbox(
        "Gemini Model",
        ["gemini-3.5-flash-lite", "gemini-4-hydrogen"],
    )
    top_k = st.slider("Chunks to Retrieve (k)", min_value=2, max_value=8, value=4)
    
    if st.button("Clear Chat History"):
        st.session_state.messages =[]
        st.rerun()
        
    st.divider()
    st.markdown(
        "**Pipeline:** `PyPDFLoader` -> `RecursiveCharacterTextSplitter` ->"
        "`gemini-embedding-001` -> `FAISS` -> `Gemini LCEL`"
    )
    
if "messages" not in st.session_state:
    st.session_state.messages = []
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "file_signature" not in st.session_state:
    st.session_state.file_signature = None 
    
def build_vector_store(uploaded_pdf):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_pdf.getvalue())
        tmp_path = tmp_file.name
        
    try:
        loader = PyPDFLoader(tmp_path)
        pages = loader.load()
        
        splitter = RecursiveCharacterTextSplitter(
            chunk_size = 1000,
            chunk_overlap = 200,
        )
        chunks = splitter.split_documents(pages)
        if not chunks:
            return None, len(pages),0
        
        embeddings = GoogleGenerativeAIEmbeddings(model = "gemini-embedding-001")
        vector_store = FAISS.from_documents(chunks, embeddings)
        return vector_store, len(pages), len(chunks)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
            
uploaded_file = st.file_uploader("Upload a PDF Document", type=["pdf"])

if uploaded_file is not None:
    current_sig = f"{uploaded_file.name}_{uploaded_file.size}"
    
    if st.session_state.file_signature != current_sig:
        with st.spinner("Reading and indexing PDF..."):
            try:
                vs, num_pages, num_chunks = build_vector_store(uploaded_file)
                if vs is None:
                    st.warning("No extractable text found in this PDF.")
                else:
                    st.session_state.vector_store = vs
                    st.session_state.file_signature = current_sig
                    st.session_state.messages = []
                    st.success(
                        f"Indexed **{uploaded_file.name}** ({num_pages} pages -> {num_chunks} chunks)."
                    )
            except Exception as e:
                st.error(f"Failed to process PDF: {e}")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Sources"):
                for src in msg["sources"]:
                    st.markdown(src) 
                    
if st.session_state.vector_store is not None:
    question = st.chat_input("Ask a question about your PDF...")
    
    if question:
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
            
            retriever = st.session_state.vector_store.as_retriever(
                search_kwargs={"k": top_k}
            )
            prompt = ChatPromptTemplate.from_template(
            "You are a helpful document assistant. Answer the user's question using ONLY "
            "the provided PDF context. If the answer is not in the context, say you couldn't "
            "find it in the document.\n\n"
            "Recent conversation:\n{chat_history}\n\n"
            "PDF Context:\n{context}\n\n"
            "Question: {question}"
        )
            
        with st.chat_message("assistant"):
            with st.spinner("Searching document..."):
                try:
                    docs = retriever.invoke(question)
                    context = "\n\n".join(
                        f"[Page {doc.metadata.get('page', 0)+1}] {doc.page_content}"
                        for doc in docs
                    )
                    recent_history = (
                        "\n".join(
                            f"{m['role'].capitalize()}: {m['content']}"
                            for m in st.session_state.messages[-7:-1]
                        )
                        or "None"
                    )
                    llm = ChatGoogleGenerativeAI(model = model_choice, max_retries =1)
                    rag_chain = prompt| llm | StrOutputParser()
                    answer = rag_chain.invoke(
                        {
                            "chat_history": recent_history,
                            "context": context,
                            "question": question,
                        }
                    )
                    
                    sources = [
                        f"**Page {doc.metadata.get('page', 0) + 1}: ** {doc.page_content[:250].strip()}..."
                        for doc in docs
                    ]
                    
                    st.markdown(answer)
                    with st.expander("Sources"):
                        for src in sources:
                            st.markdown(src)
                            
                    st.session_state.messages.append(
                        {"role": "assistant", "content":answer, "sources": sources}
                    )
                except Exception as e:
                    st.error(f"An error occurred: {e}")
else:
    st.info("Upload a PDF above to start chatting.")                                    
                                                                       
                           
             