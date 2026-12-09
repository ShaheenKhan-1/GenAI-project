import requests
import streamlit as st
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


# 1. Custom Web Scraper Tool (modernized from the video's class)
@tool
def scrape_website(url: str) -> str:
    """Scrape and clean readable text content from a specific website URL."""
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            )
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove non-content elements
        for tag in soup(["script", "style", "footer", "nav", "aside"]):
            tag.extract()

        text = soup.get_text(separator="\n", strip=True)
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        clean_text = "\n".join(chunk for chunk in chunks if chunk)

        max_length = 4000
        if len(clean_text) > max_length:
            clean_text = clean_text[:max_length] + "...\n[Content truncated due to length]"

        return f"Content from {url}:\n\n{clean_text}"
    except Exception as e:
        return f"Error scraping {url}: {e}"


# 2. Page Configuration
st.set_page_config(
    page_title="Web Search AI Agent",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 3. Sidebar Settings
with st.sidebar:
    st.title("Web Search AI Agent")
    st.write("Ask questions and get up-to-date answers directly from the web.")

    st.subheader("How it works")
    st.write(
        "1. Enter your question in the chat box.\n"
        "2. The AI agent searches DuckDuckGo for relevant information.\n"
        "3. If needed, it scrapes webpages and synthesizes a clear answer."
    )

    st.subheader("Settings")
    model_choice = st.selectbox(
        "Choose Gemini Model",
        ["gemini-4-hydrogen", "gemini-3.8-flash"],
        index=0,
    )
    temperature = st.slider(
        "Temperature (Creativity)",
        min_value=0.0,
        max_value=1.0,
        value=0.3,
        step=0.1,
    )
    max_iterations = st.slider(
        "Maximum Search Iterations",
        min_value=1,
        max_value=10,
        value=5,
    )


# 4. Initialize Agent (cached per model & temperature)
@st.cache_resource
def initialize_web_agent(model_name: str, temp: float):
    llm = ChatGoogleGenerativeAI(model=model_name, temperature=temp)
    search_tool = DuckDuckGoSearchRun()

    return create_agent(
        model=llm,
        tools=[search_tool, scrape_website],
        system_prompt=(
            "You are a helpful web research assistant. Use the DuckDuckGo search tool "
            "to find current information, and use scrape_website when you need full "
            "details from a specific URL. Give clear, concise answers."
        ),
    )


# 5. Main Chat Interface
st.title("🔍 Web Search AI Agent")
st.write("Ask me anything and I will search the web for you.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_question = st.chat_input("What would you like to know?")

try:
    agent = initialize_web_agent(model_choice, temperature)
except Exception as e:
    st.error(f"Error initializing agent: {e}")
    agent = None

if user_question and agent:
    st.session_state.messages.append({"role": "user", "content": user_question})
    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        with st.status("Working on it...", expanded=True) as status:
            st.write("Searching the web...")
            try:
                result = agent.invoke(
                    {"messages": [{"role": "user", "content": user_question}]},
                    config={"recursion_limit": max_iterations * 2 + 1},
                )
                response = result["messages"][-1].text
                status.update(label="Search complete!", state="complete")
                message_placeholder.markdown(response)
                st.session_state.messages.append(
                    {"role": "assistant", "content": response}
                )
            except Exception as e:
                status.update(label="Error", state="error")
                error_message = f"An error occurred: {e}"
                message_placeholder.error(error_message)
                st.session_state.messages.append(
                    {"role": "assistant", "content": error_message}
                )