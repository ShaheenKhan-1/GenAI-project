import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Full-Stack AI Studio", layout="centered")
st.title("Full-Stack AI Studio")
st.caption("Streamlit Frontend ◄──► FastAPI Backend ◄──► SQLite + Google Gemini")

PERSONAS = {
    "Friendly Professor": "You are a patient university professor. Explain concepts simply with a real-life analogy.",
    "Code Reviewer": "You are a senior Python developer. Give concise, practical feedback and best practices.",
    "Email Polisher": "You are a professional editor. Rewrite the user's text so it sounds clear, polite, and concise.",
    "Pirate Captain": "You are a dramatic pirate captain. Answer accurately, but speak entirely in pirate slang.",
}

if "last_exchange" not in st.session_state:
    st.session_state.last_exchange = None

try:
    sessions_res = requests.get(f"{API_URL}/sessions", timeout=5)
    saved_sessions = sessions_res.json().get("sessions", []) if sessions_res.status_code == 200 else []
    backend_online = True
except requests.exceptions.ConnectionError:
    saved_sessions = []
    backend_online = False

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

    if not backend_online:
        st.error("Start `backend_api.py` in Terminal 1 to load sessions.")
        st.stop()

    st.divider()
    st.subheader("2. Persistent Session")
    new_session = st.text_input("New session name:", placeholder="e.g., dsa-prep")
    session_options = sorted(
        set(["default"] + saved_sessions + ([new_session.strip()] if new_session.strip() else []))
    )
    active_session = st.selectbox("Active Session", session_options)

    if st.button("🗑️ Clear This Session", use_container_width=True):
        requests.delete(f"{API_URL}/history/{active_session}", timeout=5)
        st.session_state.last_exchange = None
        st.rerun()

    st.divider()
    st.subheader("3. AI Settings")
    selected_persona = st.selectbox("Persona", list(PERSONAS.keys()))
    temperature = st.slider("Creativity (Temperature)", 0.0, 1.0, 0.5, 0.1)

history_res = requests.get(f"{API_URL}/history/{active_session}", timeout=5)
messages = history_res.json().get("messages", []) if history_res.status_code == 200 else []

st.info(f"**Session:** `{active_session}`  |  **Persona:** `{selected_persona}`  |  **Saved Messages:** `{len(messages)}`")

for msg in messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if st.session_state.last_exchange:
    with st.expander("Under the Hood (Last HTTP & JSON Exchange)"):
        st.write("**Request Sent (`POST /chat`):**")
        st.json(st.session_state.last_exchange["request"])
        st.write(f"**Response Received (`HTTP {st.session_state.last_exchange['status']}`):**")
        st.json(st.session_state.last_exchange["response"])

if user_prompt := st.chat_input(f"Message '{active_session}' as {selected_persona}..."):
    payload = {
        "session_id": active_session,
        "prompt": user_prompt,
        "system_prompt": PERSONAS[selected_persona],
        "temperature": temperature,
    }

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Sending POST /chat & saving to SQLite..."):
            try:
                response = requests.post(f"{API_URL}/chat", json=payload, timeout=30)
                if response.status_code == 200:
                    data = response.json()
                    st.session_state.last_exchange = {
                        "status": response.status_code,
                        "request": payload,
                        "response": data,
                    }
                    st.markdown(data["response"])
                    st.rerun()
                else:
                    st.error(f"Backend Error (HTTP {response.status_code}): {response.text}")
            except requests.exceptions.ConnectionError:
                st.error("Could not reach http://127.0.0.1:8000. Check Terminal 1.")