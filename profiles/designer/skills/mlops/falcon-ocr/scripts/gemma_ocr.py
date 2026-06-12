#!/usr/bin/env python3
"""
OCR scanned PDFs using Gemma 3 via Ollama.
Converts PDF pages to images and sends them to gemma3:4b for text extraction.
"""

import argparse
import base64
import io
import json
import os
import sys
import time
from pathlib import Path

import requests
from pdf2image import convert_from_path


OLLAMA_API = "http://localhost:11434/api/generate"
MODEL = "gemma3:4b"

OCR_PROMPT = """You are an expert OCR system. Your task is to carefully analyze this page image and extract all content accurately.

REQUIREMENTS:
1. TEXT EXTRACTION: Extract ALL text exactly as written, preserving:
   - Line breaks and paragraph structure
   - Capitalization and punctuation
   - Any unusual characters, symbols, or special formatting
   - Headers, footers, page numbers
   - Marginalia or handwritten annotations if visible

2. IMAGE/DIAGRAM DESCRIPTION: For any images, figures, diagrams, charts, graphs, or tables found on this page, describe them in detail using this format:
   ![description of what you see](image_description)

3. PAGE TYPE IDENTIFICATION: Note if this page appears to be:
   - Front cover
   - Back cover
   - Inside front cover / inside flap
   - Inside back cover / inside flap
   - Title page
   - Copyright page
   - Normal content page

OUTPUT FORMAT:
Start with page type identification, then extract all text preserving layout. Include image descriptions inline where images appear.

Be thorough and precise - do not skip any content."""


def encode_image_to_base64(image) -> str:
    """Convert PIL Image to base64-encoded JPEG."""
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG", quality=95)
    return base64.b64encode(buffer.getvalue()).decode("utf-8")


def send_to_ollama(image_base64: str, prompt: str, timeout: int = 180) -> str:
    """Send image to Ollama and get OCR response."""
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "images": [image_base64],
        "stream": False,
    }
    
    response = requests.post(
        OLLAMA_API,
        json=payload,
        timeout=timeout
    )
    response.raise_for_status()
    return response.json().get("response", "")


def process_pdf(pdf_path: str, output_path: str = None, dpi: int = 300) -> None:
    """Process a PDF file and generate markdown OCR output."""
    pdf_path = Path(pdf_path).expanduser().resolve()
    
    if not pdf_path.exists():
        print(f"ERROR: PDF not found: {pdf_path}")
        sys.exit(1)
    
    if output_path is None:
        output_path = str(pdf_path.with_suffix(".md"))
    else:
        output_path = Path(output_path).expanduser().resolve()
    
    print(f"Processing: {pdf_path}")
    print(f"Output: {output_path}")
    print(f"DPI: {dpi}")
    print("-" * 50)
    
    # Convert PDF to images
    print("Converting PDF to images...")
    try:
        images = convert_from_path(str(pdf_path), dpi=dpi)
    except Exception as e:
        print(f"ERROR: Failed to convert PDF: {e}")
        sys.exit(1)
    
    total_pages = len(images)
    print(f"Total pages: {total_pages}")
    print("-" * 50)
    
    # Process each page
    markdown_output = []
    errors = []
    
    for page_num, image in enumerate(images, start=1):
        page_start = time.time()
        print(f"Processing page {page_num}/{total_pages}...", end=" ", flush=True)
        
        try:
            # Encode image
            img_base64 = encode_image_to_base64(image)
            
            # Send to Ollama
            result = send_to_ollama(img_base64, OCR_PROMPT)
            
            # Format output
            page_md = f"# Page {page_num}\n\n{result.strip()}\n"
            markdown_output.append(page_md)
            
            elapsed = time.time() - page_start
            print(f"OK ({elapsed:.1f}s)")
            
        except requests.exceptions.Timeout:
            elapsed = time.time() - page_start
            print(f"TIMEOUT ({elapsed:.1f}s)")
            errors.append((page_num, "timeout"))
            markdown_output.append(f"# Page {page_num}\n\n[ERROR: Request timed out after {elapsed:.1f}s]\n")
            
        except Exception as e:
            elapsed = time.time() - page_start
            print(f"ERROR ({elapsed:.1f}s): {e}")
            errors.append((page_num, str(e)))
            markdown_output.append(f"# Page {page_num}\n\n[ERROR: {e}]\n")
    
    # Write output
    print("-" * 50)
    print(f"Writing output to {output_path}...")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"# OCR Output: {pdf_path.name}\n\n")
        f.write(f"Source: {pdf_path}\n")
        f.write(f"Total pages: {total_pages}\n")
        f.write(f"Processed: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("---\n\n")
        f.write("\n\n".join(markdown_output))
    
    # Summary
    print(f"\nDONE!")
    print(f"Output saved to: {output_path}")
    print(f"Total pages: {total_pages}")
    print(f"Successful: {total_pages - len(errors)}")
    if errors:
        print(f"Errors: {len(errors)}")
        for page, err in errors:
            print(f"  - Page {page}: {err}")


def main():
    parser = argparse.ArgumentParser(
        description="OCR scanned PDFs using Gemma 3 via Ollama"
    )
    parser.add_argument(
        "--pdf", "-p",
        required=True,
        help="Path to PDF file (required)"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output markdown path (defaults to <pdf>.md)"
    )
    parser.add_argument(
        "--dpi", "-d",
        type=int,
        default=300,
        help="DPI for image conversion (default: 300)"
    )
    
    args = parser.parse_args()
    
    process_pdf(args.pdf, args.output, args.dpi)


if __name__ == "__main__":
    main()