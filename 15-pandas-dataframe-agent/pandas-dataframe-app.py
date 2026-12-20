import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from langchain_experimental.agents.agent_toolkits import create_pandas_dataframe_agent
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
st.set_page_config(page_title="Pandas DataFrame Agent", layout="wide")
st.title("Pandas DataFrame Agent")
st.caption(
    "Ask questions, calculate metrics, and generate Matplotlib charts directly from a Pandas DataFrame."
)

sample_df = pd.DataFrame(
    {
        "Product": ["Laptop", "Monitor", "Mouse", "Keyboard", "Headset"],
        "Price":[1200,300,25,45,150],
        "Units_Sold": [100,150,200,160,130],
        "Salesperson": ["Alice", "Bob", "Charlie", "David", "Jack"],
    }
)

uploaded_csv = st.file_uploader(
    "Upload a CSV (optional — uses the sample sales DataFrame by default)",
    type=["csv"],
)
df = pd.read_csv(uploaded_csv) if uploaded_csv else sample_df

st.dataframe(df, use_container_width=True)

question = st.text_input(
    "Ask your DataFrame anything: ",
    placeholder="e.g., Create a pie chart of revenue (Price * Units_Sold) by Salesperson",
)

if st.button("Run Agent"):
    if not question.strip():
        st.warning("Please enter a question first.")
        
    else:
        with st.spinner("Analyzing DataFrame..."):
            try:
                plt.close("all")
                llm = ChatGoogleGenerativeAI(
                    model = "gemini-3.5-flash-lite",
                    temperature = 0,
                )
                agent = create_pandas_dataframe_agent(
                    llm,
                    df,
                    agent_type = "tool-calling",
                    allow_dangerous_code = True,
                    verbose = True,
                )
                result = agent.invoke(
                    f"{question}. If you create a matplotlib chart, do not call plt.show()."                    
                )
                st.markdown(result["output"])
                
                if plt.get_fignums():
                    st.pyplot(plt.gcf())
                    plt.close("all")
            except Exception as e:
                st.error(f"An error occurred: {e}")
                        