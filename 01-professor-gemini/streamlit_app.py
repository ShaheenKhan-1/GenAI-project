import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()
client = genai.Client()

MODELS = ["gemini-4-hydrogen", "gemini-3.8-flash", "gemini-3.5-flash-lite"]
pre_prompt = "Teach me the following concept: "

st.title("ProfessorGemini App")
st.divider()

prompt = st.text_input("What do you want to learn?")
teach_button = st.button("Teach Me")
st.caption("ProfessorGemini will work when you press the button.")
st.divider()

if teach_button:
    if prompt.strip():
        response_text = None
        with st.spinner("Thinking..."):
            for model_name in MODELS:
                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=pre_prompt + prompt,
                    )
                    response_text = response.text
                    break
                except errors.ServerError:
                    continue

        if response_text:
            st.markdown(response_text)
        else:
            st.error("Gemini servers are temporarily busy. Please wait a few seconds and try again.")
    else:
        st.warning("Please enter a concept to learn first.")