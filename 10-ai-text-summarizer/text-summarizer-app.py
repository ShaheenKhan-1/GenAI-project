import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="AI Text Summarizer", layout="centered")
st.title("AI Text Summarizer")
st.write("Paste text or upload a `.txt`/`.md` file to generate a tailored summary.")
st.divider()

with st.sidebar:
    st.subheader("Summary Settings")
    summary_style = st.selectbox(
        "Style",
        ["Concise Paragraph", "Bullet Points", "Executive TL;DR", "Key Takeaways"],
    )
    summary_length = st.selectbox(
        "Length",
        ["Short (2–3 sentences)", "Medium (1 paragraph)", "Detailed"],
        index=0,
    )
    model_choice = st.selectbox(
        "Model",
        ["gemini-3.5-flash-lite", "gemini-4-hydrogen"],
        index=0,
    )
    
uploaded_file = st.file_uploader("Upload a text file(optional)", type=["txt", "md"])
default_text = uploaded_file.read().decode("utf-8") if uploaded_file else ""

input_text = st.text_area(
    "Text to Summarize",
    value = default_text,
    height=220,
    placeholder="Paste an article, notes, or document here...",
)

prompt = ChatPromptTemplate.from_template(
    "You are an expert editor who summarizes text accurately without adding outside information.\n"
    "Format style: {style}\n"
    "Target length: {length}\n\n"
    "Summarize the following text:\n{text}"
)

if st.button("Summarize"):
    if not input_text.strip():
        st.error("Please paste some text or upload a file first.")
    else:
        llm = ChatGoogleGenerativeAI(model = model_choice, max_retries=1)
        summarization_chain = prompt| llm | StrOutputParser()
        
        with st.spinner("Summarizing..."):
            try:
                summary = summarization_chain.invoke(
                    {
                    "text": input_text,
                    "style": summary_style,
                    "length": summary_length,
                    }
                )
                
                orig_words = len(input_text.split())
                summ_words = len(summary.split())
                reduction = (
                    max(0.0, (1-summ_words/orig_words)*100)
                    if orig_words>0
                    else 0.0
                )
                
                st.subheader("Summary")
                st.markdown(summary)
                
                col1,col2,col3 = st.columns(3)
                col1.metric("Original Words", orig_words)
                col2.metric("Summary Words", summ_words)
                col3.metric("Reduction", f"{reduction:0f}%")
                
                st.download_button(
                    label="Download Summary (.txt)",
                    data=summary,
                    file_name="summary.txt",
                    mime="text/plain",
                )
            except Exception as e:
                st.error(f"An error occurred: {e}")        
    