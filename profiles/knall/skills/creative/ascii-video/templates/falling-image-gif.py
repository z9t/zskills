#!/usr/bin/env python3
"""Falling/scrolling ASCII art GIF from a static image.
Usage: python3 falling-image-gif.py <image.jpg> [options]

Rows of the image's ASCII representation cascade downward in a continuous scroll,
with subtle per-frame brightness mutation for a flickering/morphing effect.
Customize the palette, density ramp, speed, and dimensions.
"""

import argparse, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# ── Defaults ──────────────────────────────────────────────────
COLS = 64
ROWS = 40
CELL_W = 8
CELL_H = 14
FPS = 12
DURATION = 4.0
FONT_SIZE = 12
FONT_PATH = "/System/Library/Fonts/Menlo.ttc"  # macOS default
MUTATION_STRENGTH = 0.04   # per-frame brightness jitter
BRIGHTNESS_CUTOFF = 0.04   # skip pixels darker than this

# Density ramp — space through solid (sorted by visual weight)
PALETTE = " .'`-:!><=+*^~?/|(){}[]#&$@%"

# Red palette — deep crimson through hot red
RED_PALETTE = [
    (20, 3, 3), (50, 6, 6), (90, 12, 10), (140, 20, 15),
    (180, 30, 20), (210, 45, 30), (235, 65, 40), (255, 95, 55),
]

# ── Font setup ────────────────────────────────────────────────
def setup_font(path, size):
    font = ImageFont.truetype(path, size)
    asc, desc = font.getmetrics()
    actual_ch = asc + desc
    return font, asc, desc, actual_ch

# ── Character bitmap cache ─────────────────────────────────────
def build_char_cache(palette, font, cell_w, cell_h):
    cache = {}
    for c in palette:
        if c == " ":
            continue
        img = Image.new("L", (cell_w, cell_h), 0)
        ImageDraw.Draw(img).text((0, 0), c, fill=255, font=font)
        bm = np.array(img, dtype=np.float32) / 255.0
        if bm.max() > 0.01:
            cache[c] = bm
    return cache

# ── Mapping helpers ────────────────────────────────────────────
def brightness_to_char(v, palette):
    n = len(palette) - 1
    return palette[min(int(round(v * n)), n)]

def brightness_to_color(v, color_palette):
    n = len(color_palette) - 1
    return color_palette[min(int(round(v * n)), n)]

# ── Render one frame ───────────────────────────────────────────
def render_frame(src_data, mut_data, char_cache, color_palette, char_palette,
                 offset, cols, rows, cell_w, cell_h, cutoff):
    """Render a single frame with the given vertical scroll offset."""
    gif_w = cols * cell_w
    gif_h = rows * cell_h
    canvas = np.zeros((gif_h, gif_w, 3), dtype=np.uint8)

    for row in range(rows):
        src_row = (row - offset) % rows
        py = row * cell_h
        if py + cell_h > gif_h:
            break

        for col in range(cols):
            v = mut_data[src_row, col]
            if v < cutoff:
                continue

            c = brightness_to_char(v, char_palette)
            if c == " " or c not in char_cache:
                continue

            px = col * cell_w
            if px + cell_w > gif_w:
                break

            r, g, b = brightness_to_color(v, color_palette)
            alpha_map = char_cache[c]

            # Additive blend (brighter overwrites darker)
            for ch in range(cell_h):
                for cw in range(cell_w):
                    a = alpha_map[ch, cw]
                    if a > 0.05:
                        cy, cx = py + ch, px + cw
                        existing = canvas[cy, cx].astype(np.float32)
                        new_val = np.array([r, g, b], dtype=np.float32) * a
                        canvas[cy, cx] = np.maximum(existing, new_val).astype(np.uint8)

    return canvas

# ── Main ───────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Falling ASCII art GIF from image")
    parser.add_argument("image", help="Path to source image")
    parser.add_argument("-o", "--output", default="falling_ascii.gif", help="Output path")
    parser.add_argument("--cols", type=int, default=COLS)
    parser.add_argument("--rows", type=int, default=ROWS)
    parser.add_argument("--cell-w", type=int, default=CELL_W)
    parser.add_argument("--cell-h", type=int, default=CELL_H)
    parser.add_argument("--fps", type=int, default=FPS)
    parser.add_argument("--duration", type=float, default=DURATION)
    parser.add_argument("--font-size", type=int, default=FONT_SIZE)
    parser.add_argument("--font", default=FONT_PATH)
    parser.add_argument("--mutation", type=float, default=MUTATION_STRENGTH)
    parser.add_argument("--cutoff", type=float, default=BRIGHTNESS_CUTOFF)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--palette", choices=["red", "green", "amber", "ice"], default="red")
    args = parser.parse_args()

    # Color palettes
    palettes = {
        "red": RED_PALETTE,
        "green": [(5, 30, 5), (10, 60, 10), (15, 100, 15), (25, 140, 25), (35, 180, 35)],
        "amber": [(40, 20, 0), (80, 50, 0), (140, 90, 0), (200, 140, 0), (255, 191, 0)],
        "ice": [(30, 80, 180), (60, 130, 230), (100, 170, 240), (150, 200, 250), (200, 230, 255)],
    }
    color_palette = palettes[args.palette]

    # Font
    font, asc, desc, actual_ch = setup_font(args.font, args.font_size)
    cell_h = args.cell_h or actual_ch  # use font metrics if not overridden

    # Char cache
    char_cache = build_char_cache(PALETTE, font, args.cell_w, cell_h)

    # Load source
    src = Image.open(args.image).convert("L")
    src_arr = np.array(
        src.resize((args.cols, args.rows), Image.LANCZOS), dtype=np.float32
    ) / 255.0

    # Mutation layers
    total_frames = int(args.duration * args.fps)
    rng = np.random.RandomState(args.seed)
    mutations = [
        np.clip(src_arr + rng.uniform(-args.mutation, args.mutation, (args.rows, args.cols)), 0, 1)
        for _ in range(total_frames)
    ]

    # Render
    print(f"Rendering {total_frames} frames at {args.cols * args.cell_w}x{args.rows * cell_h}...")
    frames = []
    for fi in range(total_frames):
        offset = fi % args.rows
        canvas = render_frame(
            src_arr, mutations[fi], char_cache, color_palette, PALETTE,
            offset, args.cols, args.rows, args.cell_w, cell_h, args.cutoff,
        )
        # Pillow 12+ prefers no mode argument
        frames.append(Image.fromarray(canvas))

        if (fi + 1) % 10 == 0:
            print(f"  frame {fi + 1}/{total_frames}")

    # Save
    frame_duration = int(1000 / args.fps)
    frames[0].save(
        args.output,
        save_all=True,
        append_images=frames[1:],
        duration=frame_duration,
        loop=0,
        optimize=False,
    )

    size_kb = os.path.getsize(args.output) / 1024
    print(f"Saved: {args.output}  ({size_kb:.0f} KB)  [{args.cols * args.cell_w}x{args.rows * cell_h} @ {args.fps}fps]")
