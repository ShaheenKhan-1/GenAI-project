# 06 - AI Image Generator App

A text-to-image web app built with **Streamlit** and **Cloudflare Workers AI** (`FLUX.1-schnell`). Enter any prompt, tune the generation quality steps, preview the result directly in the browser, and download the generated image in one click.

## Features
- **Free Text-to-Image Generation:** Powered by `@cf/black-forest-labs/flux-1-schnell` via the Cloudflare Workers AI REST API
- **Quality Control:** Interactive slider (`1–8` steps) to balance speed and visual detail
- **Instant Preview & Download:** Decodes Base64 image responses with `Pillow` and provides a one-click JPEG download button

## Tech Stack
- **Python 3.10+**
- **Streamlit** (Web UI & Download Button)
- **Cloudflare Workers AI** (`@cf/black-forest-labs/flux-1-schnell`)
- **Requests** (REST API calls)
- **Pillow (`PIL`)** (Image decoding & rendering)
- **python-dotenv** (Credential management)

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt