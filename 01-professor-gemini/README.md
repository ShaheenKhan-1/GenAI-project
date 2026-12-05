# ProfessorGemini

A Streamlit web app powered by the Google Gemini API that explains any topic or concept you type in.

## Features
- Interactive Streamlit interface
- Powered by `google-genai` (`gemini-4-hydrogen`)
- Automatic fallback to `gemini-3.8-flash` and `gemini-3.5-flash-lite` during temporary `503` traffic spikes
- Secure API key management via `.env`

## Setup & Run Locally

1. Navigate to the project folder:
   ```bash
   cd 01-professor-gemini