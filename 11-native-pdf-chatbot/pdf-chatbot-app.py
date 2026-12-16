import os
import tempfile

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

load_dotenv()

st.set_page_config(page_title="Native Multimodal PDF Chatbot", layout="wide")
st.title("Native Multimodal PDF Chatbot")
st.caption(
    "Upload any PDF—including charts, tables, diagrams, or scanned pages—and chat directly using Gemini's native document vision."
)

client = genai.Client()

with st.sidebar:
    st.subheader("Settings")
    model_choice = st.selectbox(
        "Gemini Model",
        ["gemini-3.5-flash-lite", "gemini-4-hydrogen"],
        index=0,
    )
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
        
    st.divider()
    st.markdown(
        "**Architecture:** `PDF Upload` -> `Gemini Files API` -> `Native Multimodal Context`"
        "(No chunking, no embeddings, no vector DB)"
    )
    
if "messages" not in st.session_state:
    st.session_state.messages = []
if "gemini_file" not in st.session_state:
    st.session_state.gemini_file = None
if "file_signature" not in st.session_state:
    st.session_state.file_signature = None 
    
def upload_pdf_to_gemini(uploaded_pdf):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_pdf.getvalue())
        tmp_path = tmp_file.name 
        
    try:
        return client.files.upload(file=tmp_path)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

uploaded_file = st.file_uploader("Upload a PDF Document", type=["pdf"])

if uploaded_file is not None:
    current_sig = f"{uploaded_file.name}_{uploaded_file.size}"
    
    if st.session_state.file_signature != current_sig:
        with st.spinner("Uploading PDF to Gemini Files API..."):
            try:
                if st.session_state.gemini_file is not None:
                    try:
                        client.files.delete(name=st.session_state.gemini_file.name)
                    except Exception:
                        pass
                    
                st.session_state.gemini_file = upload_pdf_to_gemini(uploaded_file)
                st.session_state.file_signature = current_sig
                st.session_state.messages = []
                st.success(f"Uploaded **{uploaded_file.name}** to Gemini.")
            except Exception as e:
                st.error(f"Failed to upload PDF: {e}")
                
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("tokens"):
            st.caption(msg["tokens"])
            
if st.session_state.gemini_file is not None:
    question = st.chat_input("Ask about text, tables, charts or diagrams in this pdf...")
    
    if question:
        st.session_state.messages.append({"role": "user", "content":question})
        with st.chat_message("user"):
            st.markdown(question)
            
        recent_history = "\n".join(
            f"{m['role'].capitalize()}: {m['content']}"
            for m in st.session_state.messages[-7:-1]
        ) or "None"
        
        prompt = (
            f"Recent conversation:\n{recent_history}\n\n"
            f"Current question: {question}"
        )

        with st.chat_message("assistant"):
            with st.spinner("Analyzing document..."):
                try:
                    response = client.models.generate_content(
                        model=model_choice,
                        contents=[st.session_state.gemini_file, prompt],
                        config=types.GenerateContentConfig(
                            system_instruction=(
                                "You are a multimodal document assistant. Answer questions "
                                "using ONLY the attached PDF—including its text, tables, charts, "
                                "and visual layouts. Cite page numbers whenever possible. "
                                "If the answer is not in the document, state that clearly."
                            )
                        ),
                    )
                    answer = response.text

                    token_note = ""
                    if response.usage_metadata:
                        in_tok = response.usage_metadata.prompt_token_count or 0
                        out_tok = response.usage_metadata.candidates_token_count or 0
                        token_note = f"Tokens used — Input: {in_tok:,} | Output: {out_tok:,}"

                    st.markdown(answer)
                    if token_note:
                        st.caption(token_note)

                    st.session_state.messages.append(
                        {"role": "assistant", "content": answer, "tokens": token_note}
                    )
                except Exception as e:
                    st.error(f"An error occurred: {e}")
else:
    st.info("Upload a PDF above to start chatting.")
                                         
                                  