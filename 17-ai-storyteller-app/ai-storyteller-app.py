import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="AI StoryTeller", layout="centered")
st.title("AI StoryTeller")
st.caption("Enter a topic and let Gemini craft a custom short story.")

if "story" not in st.session_state:
    st.session_state.story = ""
    
topic = st.text_input(
    "Enter a topic for your story:",
    placeholder="e.g., A brave toy, A smart lion, A hero in New York City",
)

col1, col2 = st.columns(2)
with col1:
    genre = st.selectbox(
        "Genre",
        ["Fantasy", "Sci-Fi", "Mystery", "Adventure", "Bedtime Story"],
    )
with col2:
    length = st.selectbox(
        "Length",
        ["Short (~150 words)", "Medium (~300 words)", "Long (~500 words)"],
    )
    
if st.button("Generate Button"):
    if not topic.strip():
        st.warning("Please enter a story topic first.")
    else:
        with st.spinner("Writing Your Story...."):
            try:
                prompt = ChatPromptTemplate.from_template(
                    "Write an engaging {genre} story about {topic}.\n"
                    "Target length: {length}.\n"
                    "Start with a catchy title in Markdown heading format, followed by the story."
                )
                llm = ChatGoogleGenerativeAI(
                    model="gemini-3.5-flash-lite", 
                    temperature=0.8)
                
                story_chain = prompt | llm | StrOutputParser()
                
                st.session_state.story = story_chain.invoke(
                    {
                        "genre": genre,
                        "topic": topic,
                        "length": length,
                    }
                )
            except Exception as e:
                st.error(f"An error occurred: {e}")
                
if st.session_state.story:
    st.divider()
    st.markdown(st.session_state.story)
    st.download_button(
        label="Download Story (.txt)",
        data= st.session_state.story,
        file_name="story.txt",
        mime="text/plain",
    )                               

    