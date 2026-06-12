---
name: falcon-ocr
category: mlops
description: |
  OCR for scanned books and documents using Falcon Perception (TII) on Apple Silicon MLX
  or NVIDIA GPU via PyTorch. Supports plain OCR (single page) and layout-aware OCR
  (multi-column academic papers). Works with PDF/image inputs; integrates with the
  annas-archive skill for daily book downloads.
  Full book mode: extracts covers, diagrams, tables, and all body pages at 300 DPI.
triggers:
  - "ocr a pdf"
  - "digitize book"
  - "extract text from scanned"
  - "falcon perception"
  - "anna.*ocr"
  - "book.*digitiz"
---

## Setup

### MacBook Pro M2 (Apple Silicon / MLX)

Requires: macOS 14+, Python 3.10+ (Homebrew installed)

```bash
# Clone repo (already done at /tmp/falcon-perception or your preferred location)
gh repo clone tiiuae/Falcon-Perception ~/code/falcon-perception

# Create uv environment with Python 3.10
cd ~/code/falcon-perception
uv venv .venv --python 3.10
source .venv/bin/activate

# Install MLX backend (Apple Silicon)
uv pip install -e ".[mlx]"

# Install PDF→image converter (poppler via Homebrew)
brew install poppler  # provides pdf2image conversion

# Verify
python demo/ocr_single_mlx.py --image https://huggingface.co/datasets/lmms-lab/OCRBench-v2/resolve/main/images/1.jpg
```

### WSL2 / Linux (NVIDIA GPU)

```bash
# Requires NVIDIA driver >= 570, CUDA 12.8
gh repo clone tiiuae/Falcon-Perception ~/code/falcon-perception
cd ~/code/falcon-perception
uv venv .venv --python 3.10
source .venv/bin/activate
uv pip install -e ".[torch]"

# Verify (requires CUDA)
python demo/ocr_single.py --image https://huggingface.co/datasets/lmms-lab/OCRBench-v2/resolve/main/images/1.jpg
```

### WSL2 / Linux (CPU only — slow)

```bash
uv pip install -e ".[torch]"
# CPU inference works but is very slow; only for light use
```

---

## Full Book OCR — Complete Scanned Book Pipeline

The `ocr_book.py` script processes **all pages** of a scanned book PDF, including:

| Book Region | Pages | Notes |
|------------|-------|-------|
| Front cover | 1–2 | Image-only; auto-detected |
| Title / copyright | 2–4 | Often mixed image + text |
| Table of contents | varies | May have columns |
| Body pages | all | Full OCR at 300 DPI |
| Figures / diagrams | throughout | Extracted and saved separately |
| Tables | throughout | Extracted inline |
| Back cover | last 1–2 | Image-only; auto-detected |

### Image Handling Approach

- **300 DPI** (default): Provides high-quality rendering for covers, diagrams, and tables. Covers and diagrams need higher resolution than simple text pages.
- **Figure detection**: Pages are analyzed via color variance to identify non-text regions likely to be figures or tables. Detected regions are cropped and saved as PNGs.
- **Image output**: Saved to `outputs/<bookname>/images/page_NNN_fig_M.png`
- **Inline markdown**: Each detected figure is referenced in the page markdown:
  ```markdown
  ## Detected Figures
  
  ![Page 12, Figure 1 (auto-detected, hash=a1b2c3d4)](images/page_012_fig_1.png)
  ```
- **Cover detection**: Pages 1–2 and the last 1–2 pages are flagged as cover pages in the output.

### New CLI Flags

| Flag | Default | Description |
|------|---------|-------------|
| `--dpi` | `300` | Resolution for PDF→image conversion. Use 200 for drafts, 400 for archival quality. |
| `--save-images` | `True` | Set `--no-save-images` to skip figure extraction and save disk space. |
| `--full-book` | `True` | Set `--no-full-book` to skip pages that appear to be image-only covers. |
| `--max-dim` | `1024` | Max image dimension in pixels. Reduce to 768 or 512 for very large PDFs to avoid OOM. |

### Example Usage

```bash
# Standard full-book OCR (300 DPI, all pages, images saved)
python scripts/ocr_book.py --pdf ~/Downloads/book.pdf --output book.md

# High-quality archival: 400 DPI, save everything
python scripts/ocr_book.py --pdf ~/Downloads/book.pdf --dpi 400 --save-images

# Draft mode: faster, no image extraction
python scripts/ocr_book.py --pdf ~/Downloads/draft.pdf --dpi 200 --no-save-images

# Large PDF (>500 pages): reduce resolution to avoid memory issues
python scripts/ocr_book.py --pdf ~/Downloads/large_book.pdf --dpi 200 --max-dim 768

# Skip cover pages (image-only pages)
python scripts/ocr_book.py --pdf ~/Downloads/book.pdf --no-full-book
```

### Output Structure

```
outputs/<bookname>/
├── book.md              # Full markdown with all pages
└── images/
    ├── page_001_fig_1.png  # Front cover figure
    ├── page_012_fig_1.png  # Figure from page 12
    ├── page_012_fig_2.png  # Second figure on page 12
    └── ...
```

### Post-OCR Report

After processing, the script reports:
```
OCR COMPLETE — bookname
============================================================
  Total pages:             324
  Pages with images:       47
  Images saved:            outputs/bookname/images/
  Total processing time:   892.3s
  Average per page:        2.8s
  Markdown output:         outputs/bookname/book.md
============================================================
```

---

## Single PDF (simple mode)

For short documents, receipts, or simple pages, use the inline demo script:

```python
#!/usr/bin/env python3
"""ocr_book.py — Convert a scanned PDF to markdown using Falcon Perception MLX."""

import argparse
import sys
import time
from pathlib import Path

# === SETUP: adjust to your install path ===
REPO_DIR = Path("~/code/falcon-perception").expanduser()
sys.path.insert(0, str(REPO_DIR))

import numpy as np
from PIL import Image

# Poppler utils (brew install poppler on Mac)
try:
    from pdf2image import convert_from_path
except ImportError:
    raise RuntimeError("pip install pdf2image  # also: brew install poppler")

from falcon_perception import OCR_MODEL_ID, build_prompt_for_task, load_and_prepare_model
from falcon_perception.data import load_image
from falcon_perception.mlx.batch_inference import BatchInferenceEngine, process_batch_and_generate


def ocr_image(pil_image, model, tokenizer, engine, model_args, task="ocr_plain"):
    """Run OCR on a single PIL image. Returns extracted text."""
    prompt = build_prompt_for_task("", task)
    batch = process_batch_and_generate(
        tokenizer,
        [(pil_image.convert("RGB"), prompt)],
        max_length=model_args.max_seq_len,
        min_dimension=64,
        max_dimension=1024,
    )
    stop_token_ids = [tokenizer.eos_token_id, tokenizer.end_of_query_token_id]
    output_tokens, _ = engine.generate(
        tokens=batch["tokens"],
        pos_t=batch["pos_t"],
        pos_hw=batch["pos_hw"],
        pixel_values=batch["pixel_values"],
        pixel_mask=batch["pixel_mask"],
        max_new_tokens=4096,
        temperature=0.0,
        stop_token_ids=stop_token_ids,
        task="detection",
    )
    all_toks = np.array(output_tokens[0]).flatten()
    n_prefill = batch["tokens"].shape[1]
    decoded_toks = all_toks[n_prefill:]
    stop_set = set(stop_token_ids + [tokenizer.pad_token_id])
    eos_positions = np.where(np.isin(decoded_toks, list(stop_set)))[0]
    n_decoded = int(eos_positions[0]) if len(eos_positions) > 0 else len(decoded_toks)
    text_ids = decoded_toks[:n_decoded].tolist()
    return tokenizer.decode(text_ids, skip_special_tokens=True)


def pdf_to_images(pdf_path, dpi=300):
    """Convert PDF pages to list of PIL images."""
    return convert_from_path(pdf_path, dpi=dpi)


def main():
    parser = argparse.ArgumentParser(description="OCR a scanned PDF with Falcon Perception")
    parser.add_argument("--pdf", type=str, required=True, help="Path to input PDF")
    parser.add_argument("--output", type=str, default=None, help="Output .md path")
    parser.add_argument("--dpi", type=int, default=300, help="DPI for PDF→image conversion")
    parser.add_argument("--task", type=str, default="ocr_plain",
                        choices=["ocr_plain", "ocr_layout"],
                        help="ocr_plain=simple, ocr_layout=multi-column academic papers")
    parser.add_argument("--model-id", type=str, default=OCR_MODEL_ID)
    parser.add_argument("--dtype", type=str, default="float16",
                        choices=["float16", "bfloat16", "float32"])
    args = parser.parse_args()

    output_path = Path(args.output) if args.output else Path(args.pdf).with_suffix(".md")

    # ── Load model once ─────────────────────────────────────────────
    print(f"Loading model {args.model_id} ...")
    t0 = time.perf_counter()
    model, tokenizer, model_args = load_and_prepare_model(
        hf_model_id=args.model_id,
        dtype=args.dtype,
        backend="mlx",
    )
    engine = BatchInferenceEngine(model, tokenizer)
    print(f"Model loaded in {time.perf_counter() - t0:.1f}s")

    # ── Convert PDF pages ──────────────────────────────────────────
    print(f"Converting {args.pdf} ...")
    pages = pdf_to_images(args.pdf, dpi=args.dpi)
    print(f"  {len(pages)} pages")

    # ── OCR each page ───────────────────────────────────────────────
    all_text = []
    for i, page in enumerate(pages):
        print(f"  OCR page {i+1}/{len(pages)} ...", end="", flush=True)
        t0 = time.perf_counter()
        text = ocr_image(page, model, tokenizer, engine, model_args, task=args.task)
        elapsed = time.perf_counter() - t0
        print(f" {elapsed:.1f}s")
        all_text.append(f"# Page {i+1}\n\n{text}")

    # ── Save ────────────────────────────────────────────────────────
    full_text = "\n\n---\n\n".join(all_text)
    output_path.write_text(full_text, encoding="utf-8")
    print(f"\nSaved: {output_path}")


if __name__ == "__main__":
    main()
```

### Usage

```bash
# Plain OCR (receipts, simple pages)
python ocr_book.py --pdf ~/Downloads/book.pdf --output book.md

# Layout-aware OCR (multi-column academic papers — uses PaddlePaddle layout model)
python ocr_book.py --pdf ~/Downloads/paper.pdf --output paper.md --task ocr_layout

# Anna's Archive: download → OCR in one shot
python ocr_book.py --pdf $(annas-archive download --title "book title") --output book.md
```

---

## Batch Mode (multiple files)

```bash
# Process all PDFs in a folder
for pdf in ~/Downloads/anna-archive/*.pdf; do
  python ocr_book.py --pdf "$pdf" --output "${pdf%.pdf}.md" --task ocr_layout
done
```

Or use the benchmark script for streamed dataset processing:
```bash
python demo/ocr_benchmark.py --limit 200 --out_dir ./outputs_ocr/
```

---

## API Server Mode

```bash
# Start FastAPI server (MLX on MacBook)
cd ~/code/falcon-perception
source .venv/bin/activate
uv pip install -e ".[server]"
python -m falcon_perception.server

# Server runs on http://localhost:8000
# POST /ocr with image file → returns extracted text
```

---

## Output Formats

| Mode | Best for |
|------|----------|
| `ocr_plain` | Simple documents, receipts, invoices, single-column text |
| `ocr_layout` | Multi-column academic papers, dense reports, complex layouts |

The layout mode (`ocr_layout`) auto-detects regions before extracting text per block. It uses PaddlePaddle's PP-DocLayoutV3 model (lazy-downloaded on first use).

---

## Limitations

| Issue | Workaround |
|-------|-----------|
| Very large PDFs (>500 pages) | Use `--dpi 200 --max-dim 768` to reduce memory usage |
| Memory OOM on MacBook | Reduce `--max-dim` to 768 or 512 |
| Password-protected PDFs | Decrypt with `qpdf --password=PWD --decrypt in.pdf out.pdf` first |
| EPUB/DjVu from Anna's | Convert to PDF first with Calibre (`ebook-convert`) or djvu2pdf |
| Figure detection is heuristic-based | Currently uses color variance; future versions may use Falcon layout model for structured captions |
| Image-only pages (covers) | Flagged with `*[Cover page]` marker; text extraction may return empty |

---

## Verification (first run)

```bash
# Test with a known sample from HuggingFace (no manual image needed)
python demo/ocr_single_mlx.py
# Expected: downloads model + sample, outputs OCR text with timing stats

# Verify model is on disk (reused on subsequent runs)
ls ~/.cache/huggingface/hub/ | grep -i falcon
```

---

## Anna's Archive Integration

The `annas-archive` skill handles discovery + download. The `falcon-ocr` skill handles OCR.

Pipeline:
```bash
# 1. Find & download
hermes >> annas-archive search "machine learning"
hermes >> annas-archive download --id <ID> --output ~/Downloads/

# 2. OCR the result (if scanned PDF)
cd ~/code/falcon-perception
source .venv/bin/activate
python scripts/ocr_book.py \
    --pdf ~/Downloads/book.pdf \
    --output ~/Downloads/book.md \
    --task ocr_layout   # for academic papers; use ocr_plain for simple pages

# 3. Review/edit the markdown in Obsidian
```

If Anna's returns an EPUB/DjVu instead of PDF, convert first:
```bash
# EPUB → PDF
ebook-convert input.epub output.pdf

# DjVu → PDF
djvu2pdf input.djvu output.pdf
```

---

## Verification Checklist

After setup, confirm each piece:
```bash
# 1. Poppler (PDF rendering)
pdftoppm -v   # should show version, not "command not found"
brew install poppler   # if missing

# 2. MLX import
source ~/code/falcon-perception/.venv/bin/activate
python -c "import mlx.core; print('MLX', mlx.core.__version__)"

# 3. Falcon Perception import
python -c "from falcon_perception import OCR_MODEL_ID; print('OCR model:', OCR_MODEL_ID)"

# 4. pdf2image
python -c "from pdf2image import convert_from_path; print('pdf2image OK')"

# 5. Full end-to-end with demo image (auto-downloads model on first run)
python demo/ocr_single_mlx.py   # ~60s first run (compile), <5s after
```

---

## Pitfalls

- **poppler missing**: `brew install poppler` (macOS). Without it, pdf2image raises `FileNotFoundError: pdftoppm`.
- **macOS 13 (Ventura)**: MLX requires macOS 14+. Upgrade macOS, or use WSL2 + PyTorch CUDA on a GPU machine.
- **Slow first run**: First invocation triggers MLX compilation + graph capture (~60s on M2). Subsequent pages: ~1-3s each.
- **Memory (large PDFs)**: 500+ page PDFs may OOM. Reduce with `--max-dim 768` or `--dpi 150`.
- **Layout OCR extra model**: `ocr_layout` auto-downloads PP-DocLayoutV3 (~350MB) from HuggingFace on first use.
- **Password-protected PDFs**: Decrypt with `qpdf --password=PWD --decrypt in.pdf out.pdf` before OCR.
- **EPUB/DjVu from Anna's**: Convert to PDF first with Calibre (`ebook-convert`) or djvu2pdf.
