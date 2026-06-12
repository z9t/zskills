#!/usr/bin/env python3
"""
ocr_book.py — Convert a scanned PDF (e.g. Anna's Archive daily download)
to markdown using Falcon Perception on Apple Silicon MLX or NVIDIA GPU.

Full book OCR mode extracts:
- Front/back covers (pages 1-2 and last pages)
- Copyright and title pages
- All body pages with full text OCR
- Diagrams, figures, tables (saved as images with inline markdown references)

Usage:
    python ocr_book.py --pdf ~/Downloads/book.pdf --output book.md
    python ocr_book.py --pdf ~/Downloads/paper.pdf --output paper.md --task ocr_layout
    python ocr_book.py --pdf ~/Downloads/large_book.pdf --output book.md --dpi 300 --save-images

Requirements (MacBook Pro M2):
    brew install poppler
    uv pip install pdf2image pillow
    # Falcon Perception already installed via: uv pip install -e ".[mlx]"
"""

import argparse
import shutil
import sys
import time
from pathlib import Path

# ── Adjust this to your Falcon Perception checkout ──────────────────────────
REPO_DIR = Path(__file__).parent.parent.parent  # points to <repo>/scripts/../../
# If you installed via pip (pip install -e .) you can remove the sys.path hack
# and just: from falcon_perception import ...
sys.path.insert(0, str(REPO_DIR))

import numpy as np
from PIL import Image

from pdf2image import convert_from_path  # pip install pdf2image

from falcon_perception import OCR_MODEL_ID, build_prompt_for_task, load_and_prepare_model
from falcon_perception.data import load_image
from falcon_perception.mlx.batch_inference import BatchInferenceEngine, process_batch_and_generate


def detect_images_in_page(page: Image.Image, page_num: int, output_dir: Path, save_images: bool = True) -> tuple[str, list[str]]:
    """
    Detect and extract images/figures from a page.
    
    Returns:
        Tuple of (inline_markdown_snippet, list_of_saved_image_paths)
    
    For now this uses simple region detection — the Falcon model can be extended
    to provide structured figure bounding boxes in future versions.
    """
    import hashlib
    
    inline_parts: list[str] = []
    saved_paths: list[str] = []
    
    if not save_images:
        return "", []
    
    # Convert to RGB for analysis
    img_rgb = page.convert("RGB")
    img_array = np.array(img_rgb)
    
    # Simple heuristic: look for large rectangular regions that differ significantly
    # from the background (likely figures/tables). This is a basic approach;
    # a more sophisticated version would use the Falcon layout model.
    width, height = page.size
    
    # Detect potential figure regions using color variance
    # Divide page into a grid and find regions with high variance (content) vs low (text background)
    grid_x, grid_y = 4, 6  # columns x rows
    cell_w = width // grid_x
    cell_h = height // grid_y
    
    figure_regions = []
    
    for gy in range(grid_y):
        for gx in range(grid_x):
            x0 = gx * cell_w
            y0 = gy * cell_h
            x1 = x0 + cell_w
            y1 = y0 + cell_h
            
            cell = img_array[y0:y1, x0:x1]
            
            # Compute variance of color channels
            variance = np.var(cell)
            
            # Skip edges (margins) and small variance cells (likely text)
            is_margin = gx == 0 or gx == grid_x - 1 or gy == 0 or gy == grid_y - 1
            is_content = variance > 500 and not is_margin
            
            if is_content:
                figure_regions.append((x0, y0, x1, y1, variance))
    
    # Sort by variance (highest first) and take top regions as potential figures
    figure_regions.sort(key=lambda r: r[4], reverse=True)
    selected = figure_regions[:3]  # max 3 figures per page
    
    for fig_idx, (x0, y0, x1, y1, _) in enumerate(selected, 1):
        # Add small padding around detected region
        pad = 5
        x0 = max(0, x0 - pad)
        y0 = max(0, y0 - pad)
        x1 = min(width, x1 + pad)
        y1 = min(height, y1 + pad)
        
        # Crop the figure region
        figure_img = page.crop((x0, y0, x1, y1))
        
        # Save the figure
        fig_filename = f"page_{page_num:03d}_fig_{fig_idx}.png"
        fig_path = output_dir / fig_filename
        figure_img.save(fig_path, "PNG")
        saved_paths.append(str(fig_path))
        
        # Generate a hash-based description placeholder
        # In a full implementation, a vision model would caption this
        img_hash = hashlib.md5(np.array(figure_img).tobytes()[:256]).hexdigest()[:8]
        
        inline_parts.append(f"![Page {page_num}, Figure {fig_idx} (auto-detected, hash={img_hash})](images/{fig_filename})")
    
    return "\n\n".join(inline_parts), saved_paths


def is_cover_page(page_num: int, total_pages: int) -> bool:
    """Detect if page is likely a front/back cover."""
    # Front cover: pages 1-2 (often have no text or are image-only)
    # Back cover: last 1-2 pages
    if page_num <= 2:
        return True
    if page_num >= total_pages - 1:
        return True
    return False


def ocr_image(pil_image, model, tokenizer, engine, model_args, task: str = "ocr_plain") -> str:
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


def pdf_to_images(pdf_path: str, dpi: int = 300) -> list[Image.Image]:
    """Convert PDF pages to a list of PIL images using poppler (pdf2image)."""
    return convert_from_path(pdf_path, dpi=dpi)


def main():
    parser = argparse.ArgumentParser(description="OCR a scanned PDF with Falcon Perception — full book mode")
    parser.add_argument("--pdf", type=str, required=True, help="Path to input PDF")
    parser.add_argument("--output", type=str, default=None, help="Output .md path (default: <pdf>.md)")
    parser.add_argument(
        "--dpi", type=int, default=300,
        help="DPI for PDF→image conversion (default: 300; use 200 for drafts, 400 for high-quality)"
    )
    parser.add_argument(
        "--task", type=str, default="ocr_plain",
        choices=["ocr_plain", "ocr_layout"],
        help="ocr_plain=simple pages, ocr_layout=multi-column academic papers (uses PaddlePaddle PP-DocLayoutV3)",
    )
    parser.add_argument("--model-id", type=str, default=OCR_MODEL_ID)
    parser.add_argument(
        "--dtype", type=str, default="float16",
        choices=["float16", "bfloat16", "float32"],
        help="MLX dtype (float16 recommended for M2, float32 for full precision)",
    )
    parser.add_argument(
        "--backend", type=str, default="mlx",
        choices=["mlx", "torch"],
        help="mlx=Apple Silicon, torch=NVIDIA GPU (auto-detected from platform)",
    )
    parser.add_argument(
        "--max-dim", type=int, default=1024,
        help="Max image dimension in pixels (default: 1024, reduce if OOM on large PDFs)",
    )
    parser.add_argument(
        "--save-images", action=argparse.BooleanOptionalAction, default=True,
        help="Extract and save detected figures/diagrams as PNGs (default: True)"
    )
    parser.add_argument(
        "--full-book", action=argparse.BooleanOptionalAction, default=True,
        help="Process all pages including front/back covers (default: True); set False to skip image-only pages"
    )
    args = parser.parse_args()

    pdf_path = Path(args.pdf)
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {args.pdf}")

    # Output directory and paths
    book_name = pdf_path.stem
    output_dir = Path("outputs") / book_name
    images_dir = output_dir / "images"
    
    output_path = Path(args.output) if args.output else output_dir / f"{book_name}.md"

    # Create output directories
    output_dir.mkdir(parents=True, exist_ok=True)
    if args.save_images:
        images_dir.mkdir(parents=True, exist_ok=True)

    # ── Detect backend ────────────────────────────────────────────────────────
    if args.backend == "auto":
        import platform
        args.backend = "mlx" if platform.system() == "Darwin" and platform.machine() == "arm64" else "torch"

    # ── Load model once ───────────────────────────────────────────────────────
    print(f"Loading Falcon Perception ({args.model_id}) on {args.backend} ...")
    t0 = time.perf_counter()
    model, tokenizer, model_args = load_and_prepare_model(
        hf_model_id=args.model_id,
        dtype=args.dtype,
        backend=args.backend,
    )
    engine = BatchInferenceEngine(model, tokenizer)
    load_time = time.perf_counter() - t0
    print(f"  ready in {load_time:.1f}s  |  max_seq_len={model_args.max_seq_len}")

    # ── Convert PDF pages to images ──────────────────────────────────────────
    print(f"\nConverting PDF: {args.pdf}  (dpi={args.dpi})")
    pages = pdf_to_images(args.pdf, dpi=args.dpi)
    total_pages = len(pages)
    print(f"  {total_pages} pages detected")

    # Identify cover pages
    front_cover_pages = {1, 2} | {total_pages - 1, total_pages}
    print(f"  Cover pages detected: {sorted(front_cover_pages & set(range(1, total_pages + 1)))}")

    # ── OCR each page ────────────────────────────────────────────────────────
    all_text: list[str] = []
    total_time = 0.0
    pages_with_images = 0

    print(f"\n{'='*60}")
    print(f"Starting full-book OCR: {total_pages} pages @ {args.dpi} DPI")
    print(f"  Save images: {args.save_images}")
    print(f"  Output dir:  {output_dir}")
    print(f"{'='*60}\n")

    for i, page in enumerate(pages, start=1):
        is_cover = is_cover_page(i, total_pages)
        page_label = "COVER" if is_cover else f"page {i}"
        
        print(f"  [{i:>3}/{total_pages}] {page_label:<20} ...", end="", flush=True)
        t0 = time.perf_counter()
        
        # Run OCR on the page
        text = ocr_image(page, model, tokenizer, engine, model_args, task=args.task)
        
        # Detect and save any figures/diagrams
        inline_figure_md, saved_figs = [], []
        if args.save_images:
            inline_figure_md, saved_figs = detect_images_in_page(
                page, i, images_dir, save_images=args.save_images
            )
            if saved_figs:
                pages_with_images += 1
        
        elapsed = time.perf_counter() - t0
        total_time += elapsed
        
        # Build page content
        page_lines = [f"# Page {i}"]
        
        if is_cover:
            page_lines.append(f"\n*[Cover page — image-only or front/back matter]*")
        
        # Add extracted text
        if text.strip():
            page_lines.append(f"\n{text.strip()}")
        elif not is_cover:
            print(f"  {elapsed:>5.1f}s  (no text — may be image-only)")
            page_lines.append(f"\n*[No text detected — image-only page]*")
        
        # Add inline figure references
        if inline_figure_md:
            page_lines.append(f"\n\n## Detected Figures\n\n{inline_figure_md}")
        
        all_text.append("\n".join(page_lines))
        
        status = f"{elapsed:>5.1f}s"
        if saved_figs:
            status += f"  [{len(saved_figs)} figure{'s' if len(saved_figs) > 1 else ''}]"
        print(f"  {status}")

    # ── Save markdown ────────────────────────────────────────────────────────
    full_text = "\n\n---\n\n".join(all_text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(full_text, encoding="utf-8")

    # ── Final report ─────────────────────────────────────────────────────────
    avg_time = total_time / total_pages if total_pages else 0
    print(f"\n{'='*60}")
    print(f"OCR COMPLETE — {book_name}")
    print(f"{'='*60}")
    print(f"  Total pages:             {total_pages}")
    print(f"  Pages with images:       {pages_with_images}")
    print(f"  Images saved:            {images_dir}")
    print(f"  Total processing time:   {total_time:.1f}s")
    print(f"  Average per page:        {avg_time:.1f}s")
    print(f"  Markdown output:         {output_path}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
