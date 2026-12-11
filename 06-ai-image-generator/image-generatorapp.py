import base64
import os
from io import BytesIO

import requests
import streamlit as st
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")
API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")
MODEL_ID = "@cf/black-forest-labs/flux-1-schnell"

st.title("AI Image Generator App")
st.write("Enter a prompt and click Generate to create an image with FLUX.1-schnell.")

prompt = st.text_input("Enter your image prompt:")
steps = st.slider("Quality Steps (higher = better detail, slightly slower)", 1, 8, 4)

if st.button("Generate"):
    if not prompt.strip():
        st.error("Please enter a prompt to generate an image.")
    elif not ACCOUNT_ID or not API_TOKEN:
        st.error("Missing CLOUDFLARE_ACCOUNT_ID or CLOUDFLARE_API_TOKEN in your .env file.")
    else:
        url = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/{MODEL_ID}"
        headers = {"Authorization": f"Bearer {API_TOKEN}"}
        payload = {"prompt": prompt, "steps": steps}

        with st.spinner("Generating image..."):
            try:
                response = requests.post(url, headers=headers, json=payload, timeout=60)
                response.raise_for_status()
                data = response.json()

                if not data.get("success") or "image" not in data.get("result", {}):
                    st.error(f"API error: {data.get('errors', 'Unknown error')}")
                else:
                    # Decode Base64 image bytes into a PIL Image
                    image_bytes = base64.b64decode(data["result"]["image"])
                    image = Image.open(BytesIO(image_bytes))

                    st.image(image, caption=prompt, use_container_width=True)
                    st.download_button(
                        label="Download Image",
                        data=image_bytes,
                        file_name="generated_image.jpg",
                        mime="image/jpeg",
                    )
            except Exception as e:
                st.error(f"An error occurred: {e}")