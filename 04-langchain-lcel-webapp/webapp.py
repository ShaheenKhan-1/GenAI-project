import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.title("AI Web App with Langchain & Gemini")
st.divider()
st.write("Enter your prompt and get a helpful response.")

role = st.selectbox(
    "Choose Assistant Role: ",
    ["Helpful Assistant", "Teacher", "Travel Guide", "Chef", "Tech Support"],
)
user_prompt = st.text_input("Your prompt: ")

if user_prompt:
    st.balloons()
    
    llm = ChatGoogleGenerativeAI(model = "gemini-4-hydrogen")
    
    template = (
        "You are a {role}. Give a clear, helpful response to the user's prompt.\n\n"
        "User Prompt: {user_prompt}\n"
        "Answer: "
    )
    
    prompt = PromptTemplate(
        input_variables=["role", "user_prompt"],
        template = template,
    )
    
    chain = prompt | llm | StrOutputParser()
    
    with st.spinner("Generating response..."):
        response = chain.invoke({"role": role, "user_prompt":user_prompt})
        
    st.subheader("Assistant")
    st.markdown(response)