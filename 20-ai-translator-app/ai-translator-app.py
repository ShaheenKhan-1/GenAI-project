import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="AI Translator", layout="centered")
st.title("AI Translator")
st.caption("Translate text across languages with tone control using LangChain LCEL and Gemini.")

if "translation" not in st.session_state:
    st.session_state.translation = ""

LANGUAGES = [
    "English",
    "Hindi",
    "Spanish",
    "French",
    "German",
    "Japanese",
    "Korean",
    "Mandarin Chinese",
    "Arabic",
    "Turkish",
]

col1, col2, col3 = st.columns(3)
with col1:
    source_lang = st.selectbox("From", ["Auto-detect"] + LANGUAGES)
with col2:
    target_lang = st.selectbox("To", LANGUAGES, index=2)
with col3:
    tone = st.selectbox("Tone", ["Natural", "Formal", "Casual"])

text_to_translate = st.text_area(
    "Enter text to translate:",
    height=160,
    placeholder="Type or paste any sentence or paragraph here...",
)

if st.button("Translate"):
    if not text_to_translate.strip():
        st.warning("Please enter some text to translate first.")
    elif source_lang != "Auto-detect" and source_lang == target_lang:
        st.warning("Source and target languages are the same. Pick a different target language.")
    else:
        with st.spinner(f"Translating to {target_lang}..."):
            try:
                prompt = ChatPromptTemplate.from_template(
                    "Translate the following text from {source_lang} into {target_lang} "
                    "using a {tone} tone.\n"
                    "Return only the translated text with no extra explanations.\n\n"
                    "Text:\n{text}"
                )
                llm = ChatGoogleGenerativeAI(
                    model="gemini-3.5-flash-lite",
                    temperature=0.2,
                )
                translator_chain = prompt | llm | StrOutputParser()

                st.session_state.translation = translator_chain.invoke(
                    {
                        "source_lang": source_lang,
                        "target_lang": target_lang,
                        "tone": tone,
                        "text": text_to_translate,
                    }
                )
            except Exception as e:
                st.error(f"An error occurred: {e}")

if st.session_state.translation:
    st.divider()
    st.subheader("Translation")
    st.write(st.session_state.translation)
    st.download_button(
        label="Download Translation (.txt)",
        data=st.session_state.translation,
        file_name="translation.txt",
        mime="text/plain",
    )