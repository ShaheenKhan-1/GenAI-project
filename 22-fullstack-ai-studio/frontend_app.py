import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Full-Stack AI Studio", layout="centered")
st.title("Full-Stack AI Studio")
st.caption("Streamlit Frontend ──► FastAPI Backend ──► Google Gemini")

PERSONAS = {
    "Friendly Professor": "You are a patient university professor. Explain concepts simply with a real-life analogy.",
    "Code Reviewer": "You are a senior Python developer. Give concise, practical feedback and best practices.",
    "Email Polisher": "You are a professional editor. Rewrite the user's text so it sounds clear, polite, and concise.",
    "Pirate Captain": "You are a dramatic pirate captain. Answer accurately, but speak entirely in pirate slang.",
}

with st.sidebar:
    st.subheader("1. Backend Connection")
    st.code(API_URL)
    if st.button("Check Backend Health"):
        try:
            res = requests.get(f"{API_URL}/health", timeout=5)
            st.success(f"Connected (HTTP {res.status_code})")
            st.json(res.json())
        except requests.exceptions.ConnectionError:
            st.error("Backend is offline. Start Uvicorn in Terminal 1 first.")

    st.divider()
    st.subheader("2. AI Settings")
    selected_persona = st.selectbox("Persona", list(PERSONAS.keys()))
    temperature = st.slider(
        "Creativity (Temperature)",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.1,
    )

user_prompt = st.text_area(
    "Your message:",
    height=140,
    placeholder="Ask a question, paste code to review, or draft a rough email...",
)

if st.button("Send to Backend"):
    if not user_prompt.strip():
        st.warning("Please enter a message first.")
    else:
        payload = {
            "prompt": user_prompt,
            "system_prompt": PERSONAS[selected_persona],
            "temperature": temperature,
        }

        with st.spinner("Sending POST /chat to FastAPI..."):
            try:
                response = requests.post(
                    f"{API_URL}/chat",
                    json=payload,
                    timeout=30,
                )

                if response.status_code == 200:
                    data = response.json()
                    st.divider()
                    st.subheader(f"Response ({selected_persona})")
                    st.markdown(data["response"])

                    with st.expander("Under the Hood (HTTP & JSON)"):
                        st.write("**Request Sent (`POST /chat`):**")
                        st.json(payload)
                        st.write(f"**Response Received (`HTTP {response.status_code}`):**")
                        st.json(data)
                else:
                    st.error(f"Backend Error (HTTP {response.status_code}): {response.text}")

            except requests.exceptions.ConnectionError:
                st.error(
                    "Could not reach http://127.0.0.1:8000. "
                    "Make sure `backend_api.py` is running in Terminal 1."
                )