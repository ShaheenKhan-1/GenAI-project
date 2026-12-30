import argparse
import io
import time
from pathlib import Path

import fitz 
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from PIL import Image

load_dotenv()

MODEL_NAME = "gemini-4-hydrogen"

def extract_pdf_content(
    pdf_path: str | Path,
    min_width: int = 150,
    min_height: int = 150,
) -> tuple[str, list[tuple[str, bytes]]]:
    """Extract full text and deduplicated, meaningful figures from a PDF."""
    text_parts: list[str] = []
    images: list[tuple[str, bytes]] = []
    seen_xrefs: set[int] = set()

    with fitz.open(pdf_path) as doc:
        for page_num, page in enumerate(doc, start=1):
            page_text = page.get_text("text")
            if page_text.strip():
                text_parts.append(page_text)

            for img_idx, img_info in enumerate(page.get_images(full=True), start=1):
                xref = img_info[0]
                if xref in seen_xrefs:
                    continue
                seen_xrefs.add(xref)

                base_image = doc.extract_image(xref)
                raw_bytes = base_image["image"]

                try:
                    with Image.open(io.BytesIO(raw_bytes)) as pil_img:
                        if pil_img.width < min_width or pil_img.height < min_height:
                            continue
                        rgb_img = pil_img.convert("RGB")
                        buffer = io.BytesIO()
                        rgb_img.save(buffer, format="PNG")
                        label = f"Page {page_num} - Figure {img_idx}"
                        images.append((label, buffer.getvalue()))
                except Exception:
                    continue

    return "\n".join(text_parts), images


def chunk_text(text: str, chunk_size: int = 4000, overlap: int = 400) -> list[str]:
    """Split text into overlapping character chunks to preserve context across boundaries."""
    if chunk_size <= overlap:
        raise ValueError("chunk_size must be strictly greater than overlap.")

    chunks: list[str] = []
    start = 0
    step = chunk_size - overlap

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += step 

    return chunks


def summarize_chunk(client: genai.Client, chunk: str) -> str:
    """Summarize a single text chunk into key insights, methods, and conclusions."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=f"Summarize this research paper excerpt:\n\n{chunk}",
        config=types.GenerateContentConfig(
            system_instruction=(
                "You summarize academic research papers into concise, accurate "
                "key insights, methods, and conclusions."
            ),
            temperature=0.3,
        ),
    )
    return response.text or ""


def analyze_image(client: genai.Client, label: str, image_bytes: bytes) -> str:
    """Analyze an extracted research figure directly from PNG bytes (no Base64 needed)."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=[
            types.Part.from_bytes(data=image_bytes, mime_type="image/png"),
            (
                f"Analyze this research paper figure ({label}) and explain the key "
                "architecture, data trend, or insight it communicates."
            ),
        ],
        config=types.GenerateContentConfig(temperature=0.3),
    )
    return f"### {label}\n{response.text or 'No insight generated.'}"


def process_paper(
    client: genai.Client,
    pdf_path: str | Path,
    max_images: int = 6,
    delay_seconds: float = 1.0,
) -> dict[str, object]:
    """Run extraction, chunk summarization, and figure analysis on a PDF."""
    print(f"Extracting text and figures from: {pdf_path}")
    text, images = extract_pdf_content(pdf_path)

    print("Splitting text into chunks...")
    chunks = chunk_text(text)
    print(f"Created {len(chunks)} text chunks and found {len(images)} valid figures.")

    print("Summarizing text chunks...")
    summaries: list[str] = []
    for i, chunk in enumerate(chunks, start=1):
        print(f"  -> Summarizing chunk {i}/{len(chunks)}")
        summaries.append(summarize_chunk(client, chunk))
        time.sleep(delay_seconds)  

    print("Analyzing figures...")
    image_insights: list[str] = []
    for i, (label, img_bytes) in enumerate(images[:max_images], start=1):
        print(f"  -> Analyzing {label} ({i}/{min(len(images), max_images)})")
        image_insights.append(analyze_image(client, label, img_bytes))
        time.sleep(delay_seconds)

    return {
        "text_summary": "\n\n".join(summaries),
        "image_insights": image_insights,
    }

def generate_final_report(client: genai.Client, results: dict[str, object]) -> str:
    """Synthesize chunk summaries and visual insights into one structured report."""
    image_block = (
        "\n\n".join(results["image_insights"])
        if results["image_insights"]
        else "No figures were extracted from this paper."
    )

    prompt = (
        f"Text Summaries:\n{results['text_summary']}\n\n"
        f"Visual Insights:\n{image_block}"
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=(
                "Create a clear, structured research paper summary in Markdown with "
                "these exact sections: ## Overview, ## Methods, ## Key Findings, "
                "and ## Visual Insights."
            ),
            temperature=0.3,
        ),
    )
    return response.text or ""

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Summarize a research paper PDF (text + figures) using Gemini."
    )
    parser.add_argument("pdf_path", nargs="?", help="Path to a local PDF file")
    args = parser.parse_args()

    raw_path = args.pdf_path or input("Enter the path to your PDF file: ")
    pdf_file = Path(raw_path.strip().strip("\"'"))

    if not pdf_file.exists() or pdf_file.suffix.lower() != ".pdf":
        raise FileNotFoundError(f"Valid PDF not found at: '{pdf_file.resolve()}'")

    with genai.Client() as client:
        results = process_paper(client, pdf_file)
        print("\nGenerating final report...")
        report = generate_final_report(client, results)

    print("\n================ FINAL REPORT ================\n")
    print(report)

    output_path = pdf_file.with_suffix(".summary.md")
    output_path.write_text(report, encoding="utf-8")
    print(f"\nSaved summary to: {output_path}")