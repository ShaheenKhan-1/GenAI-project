import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(page_title="Speech-to-Text App", layout="centered")
st.title("🎙️ AI Speech-to-Text App")
st.caption("Record your voice in the browser and transcribe it using Gemini.")

client = genai.Client()

if "transcript" not in st.session_state:
    st.session_state.transcript = ""

audio_file = st.audio_input("Click to record your voice")

if audio_file is not None:
    st.audio(audio_file, format="audio/wav")

    if st.button("Transcribe"):
        with st.spinner("Transcribing audio..."):
            try:
                audio_bytes = audio_file.getvalue()
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[
                        "Generate a clean, accurate verbatim transcript of this audio. "
                        "Return only the transcribed text with proper punctuation.",
                        types.Part.from_bytes(
                            data=audio_bytes,
                            mime_type="audio/wav",
                        ),
                    ],
                )
                st.session_state.transcript = response.text.strip()
            except Exception as e:
                st.error(f"Transcription failed: {e}")

if st.session_state.transcript:
    st.success("Transcription complete!")
    st.subheader("Transcript")
    st.write(st.session_state.transcript)

    word_count = len(st.session_state.transcript.split())
    st.caption(f"Word count: {word_count}")

    st.download_button(
        label="Download Transcript (.txt)",
        data=st.session_state.transcript,
        file_name="transcript.txt",
        mime="text/plain",
    )