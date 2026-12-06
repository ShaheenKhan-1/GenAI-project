import pandas as pd
import streamlit as st
from dotenv import load_dotenv 
from langchain.agents import create_agent
from langchain.tools import tool 
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.title("CSV Agent with Langchain & Gemini")
uploaded_file = st.file_uploader("Upload a CSV file", type = "csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.dataframe(df)
    
    @tool
    def query_csv(pandas_code: str) -> str:
        """Run a single-line pandas expression on `df` (example: len(df) or df['Age'].mean())."""
        try:
            return str(eval(pandas_code, {"df": df, "pd": pd}))
        except Exception as e:
            return f"Error: {e}"
        
    model = ChatGoogleGenerativeAI(model = "gemini-4-hydrogen")
    agent = create_agent(
        model = model,
        tools = [query_csv],
        system_prompt=(
            f"You are a CSV data analyst. Use the 'query_csv' tool on 'df' to calculate answers."
            f"Available columns: {list(df.columns)}"
        ), 
    )
    
    question = st.text_input("Ask a question about your CSV: ")
    
    if st.button("Ask Agent") and question:
        with st.spinner("Agent is analyzing..."):
            result = agent.invoke({"messages": [{"role": "user", "content": question}]})
            
        st.subheader("Answer")
        st.write(result["messages"][-1].text)    

