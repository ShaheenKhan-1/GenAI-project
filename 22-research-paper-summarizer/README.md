# 22 - Research Paper Summarizer

A Python CLI application that extracts both text and figures from academic research paper PDFs, summarizes overlapping text chunks, analyzes charts and architecture diagrams with Gemini Vision, and generates a structured Markdown report.

---

## Features

- **Full-Paper Text Extraction & Overlapping Chunking:** Uses PyMuPDF (`fitz`) to extract document text and splits long papers into overlapping chunks (`15,000` characters with `1,000`-character overlap) to preserve context across section boundaries.
- **In-Memory Visual Figure Analysis:** Deduplicates embedded PDF images by `xref`, filters out small icons/logos (under `150×150` px), normalizes figures to PNG in memory with Pillow, and explains diagrams using Gemini multimodal input.
- **Resilient API Calls:** Implements exponential backoff and automatic model fallback (`gemini-3.5-flash-lite` → `gemini-3.8-flash` → `gemini-4-hydrogen` → `gemini-helium`) to handle temporary `429` rate limits, `503` demand spikes, or `404` model availability errors.
- **Structured Markdown Export:** Synthesizes all text and visual insights into a clean report (`Overview`, `Methods`, `Key Findings`, `Visual Insights`) printed to the terminal and saved as `<paper_name>.summary.md`.

---

## Tech Stack

- **Python 3.10+**
- **Google GenAI SDK** (`google-genai`)
- **PyMuPDF** (`pymupdf` / `fitz`)
- **Pillow** (`PIL`)
- **python-dotenv**

---

## Project Structure

```text
22-research-paper-summarizer/
├── summarizer.py       # Main CLI script (PDF extraction, chunking, vision analysis, report synthesis)
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

---

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure your API key
Make sure your `.env` file (in the repository root or project folder) contains your Gemini API key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

---

## Usage

> **Note:** Sample PDFs are intentionally excluded from this repository. Supply any local research paper PDF (for example, [*Attention Is All You Need*](https://arxiv.org/pdf/1706.03762) from arXiv).

**Pass a PDF path via CLI:**
```bash
python summarizer.py "path/to/paper.pdf"
```

**Or run interactively** (paste or drag-and-drop a PDF path when prompted):
```bash
python summarizer.py
```

The script prints the structured summary in the terminal and writes a copy to `path/to/paper.summary.md`.