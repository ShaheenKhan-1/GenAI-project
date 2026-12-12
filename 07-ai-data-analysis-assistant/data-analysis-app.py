import contextlib
import io

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="AI Data Analysis Assistant", layout="wide")
st.title("AI Data Analysis Assistant")
st.write("Upload a CSV or Excel file and ask questions about your data.")

with st.sidebar:
    st.subheader("Settings")
    model_choice = st.selectbox(
        "Choose Gemini Model",
        ["gemini-3.5-flash-lite", "gemini-4-hydrogen"],
        index=0,
    )

uploaded_file = st.file_uploader("Choose a file", type=["csv", "xlsx"])


def build_data_agent(df: pd.DataFrame, model_name: str):
    @tool
    def get_dataset_info() -> str:
        """Return column names, data types, shape, and a 5-row sample of the DataFrame `df`."""
        return (
            f"Shape: {df.shape}\n"
            f"Columns & dtypes:\n{df.dtypes.to_string()}\n\n"
            f"Sample rows:\n{df.head().to_string()}"
        )

    @tool
    def run_pandas_code(code: str) -> str:
        """Execute Python/pandas code on the loaded DataFrame `df` to compute answers.
        Pass a pandas expression (e.g., `df['price'].max()`) or multi-line code that
        prints the output or assigns it to `result`."""
        local_vars = {"df": df, "pd": pd}
        stdout_buffer = io.StringIO()
        try:
            with contextlib.redirect_stdout(stdout_buffer):
                try:
                    value = eval(code, {"__builtins__": __builtins__}, local_vars)
                    if value is not None:
                        return str(value)
                except SyntaxError:
                    exec(code, {"__builtins__": __builtins__}, local_vars)

            output = stdout_buffer.getvalue().strip()
            if "result" in local_vars:
                return str(local_vars["result"])
            return output or "Code executed successfully (no output returned)."
        except Exception as e:
            return f"Error executing code: {e}"

    llm = ChatGoogleGenerativeAI(model=model_name, max_retries=1)
    return create_agent(
        model=llm,
        tools=[get_dataset_info, run_pandas_code],
        system_prompt=(
            "You are a precise data analysis assistant working with a pandas DataFrame named `df`. "
            "First inspect the columns with `get_dataset_info` if needed, then use `run_pandas_code` "
            "to compute exact answers. Always report the computed numbers clearly and concisely."
        ),
    )


if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    elif uploaded_file.name.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file)

    st.subheader("First 5 Rows of the Uploaded File")
    st.dataframe(df.head(), width="stretch")
    st.caption(f"Loaded {df.shape[0]} rows × {df.shape[1]} columns")

    question = st.text_input("Ask a question about your data:")
    analyze_btn = st.button("Analyze")

    if analyze_btn and question:
        agent = build_data_agent(df, model_choice)
        with st.spinner("Analyzing..."):
            try:
                result = agent.invoke(
                    {"messages": [{"role": "user", "content": question}]}
                )
                answer = result["messages"][-1].text
                st.subheader("Answer")
                st.markdown(answer)
            except Exception as e:
                st.error(f"An error occurred: {e}")