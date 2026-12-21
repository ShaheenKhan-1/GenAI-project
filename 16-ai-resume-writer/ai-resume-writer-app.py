import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="AI Resume Writer", layout="centered")
st.title("AI Resume Writer")
st.caption("Describe your background and experience to generate a clean, ATS-friendly resume.")

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

target_role = st.text_input(
    "Target Job Role (optional)",
    placeholder="e.g., Data Engineer, AI/ML Intern, Backend Developer",
)

user_description = st.text_area(
    "Describe your background, education, experience, and skills:",
    height=180,
    placeholder=(
        "Example: I am John, a Data Engineer with 2 years at ABC Company building data pipelines "
        "and 1 year at DEF Company handling data quality. Skills: Python, SQL, Cloud Services. "
        "B.S. in Computer Science from University X."
    ),
)

if st.button("Generate Resume"):
    if not user_description.strip():
        st.warning("Please enter your details first.")
    else:
        with st.spinner("Writing your resume..."):
            try:
                prompt = ChatPromptTemplate.from_template(
                    "Create a clean, professional, ATS-friendly resume in Markdown based on the "
                    "following information.\n\n"
                    "Target Role: {role}\n"
                    "User Background:\n{description}\n\n"
                    "Include these sections:\n"
                    "1. Personal Information (use placeholders like [Email] only if missing)\n"
                    "2. Professional Summary\n"
                    "3. Education\n"
                    "4. Work Experience (use strong action verbs and bullet points)\n"
                    "5. Skills\n\n"
                    "Do not invent fake degrees, employers, or metrics not implied by the input."
                )

                llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.3)
                resume_chain = prompt | llm | StrOutputParser()

                st.session_state.resume_text = resume_chain.invoke(
                    {
                        "role": target_role.strip() or "Not specified",
                        "description": user_description,
                    }
                )
            except Exception as e:
                st.error(f"An error occurred: {e}")

if st.session_state.resume_text:
    st.divider()
    st.markdown(st.session_state.resume_text)
    st.download_button(
        label="Download Resume (.md)",
        data=st.session_state.resume_text,
        file_name="resume.md",
        mime="text/markdown",
    )