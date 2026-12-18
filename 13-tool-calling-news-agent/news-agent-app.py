import urllib.parse
import xml.etree.ElementTree as ET

import requests
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(page_title="News Agent")
st.title("AI News Agent")
st.caption("Answers general questions directly, or fetches live news automatically when needed.")

client = genai.Client()

def get_latest_news(query:str) -> list[dict]:
    """Fetch the three latest news articles for a given topic or company."""
    url = f"https://news.google.com/rss/search?q={urllib.parse.quote(query)}&hl=en-US&gl=US&ceid=US:en"
    root = ET.fromstring(requests.get(url, timeout=10).content)
    
    return [
        {
            "title": item.findtext("title", ""),
            "link": item.findtext("link", ""),
            "published": item.findtext("pubDate", ""),
        }
        for item in root.findall(".//item")[:3]
    ]
    
question = st.text_input("Ask a question:", placeholder="e.g., What is overfitting? or Latest news about Tesla")

if st.button("Ask"):
    if not question.strip():
        st.warning("Please enter a question first.")
    else:
        with st.spinner("Thinking..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=question,
                    config=types.GenerateContentConfig(
                        system_instruction=(
                            "You are a helpful assistant. Use get_latest_news ONLY when "
                            "asked for recent news or current updates. Include markdown links "
                            "when summarizing news."
                        ),
                        tools = [get_latest_news],
                    ),
                )
                st.markdown(response.text)
            except Exception as e:
                st.error(f"An error occurred: {e}")   
                