# 14 - AI Speech-to-Text App

A lightweight speech-to-text web app built with **Streamlit** and the **Google GenAI SDK (`google-genai`)**. Record audio directly from your microphone in the browser, transcribe it with Gemini's native audio understanding, view the word count, and download the transcript as a `.txt` file.

## Features
- **Browser Microphone Recording:** Captures audio natively with `st.audio_input` and provides instant playback
- **In-Memory Gemini Transcription:** Sends raw `audio/wav` bytes directly via `types.Part.from_bytes` without creating temporary files
- **Word Count & Download:** Displays word count and lets you export the result as `transcript.txt`

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Audio Capture & Web UI)
- **Google GenAI SDK (`google-genai`)** (Multimodal Audio Transcription)
- **python-dotenv** (API key management)

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Add your Gemini API key**
   Ensure your `.env` file contains:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

3. **Run the app**
   ```bash
   streamlit run app.py
   ```