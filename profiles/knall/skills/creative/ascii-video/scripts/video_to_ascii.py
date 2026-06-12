#!/usr/bin/env python3
"""Video-to-ASCII GIF converter using ffmpeg pipe.
Configure the top section, then run. Single self-contained file.
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import subprocess, os, time

# ── Configuration ──────────────────────────────────────────────
SRC_VIDEO = "/tmp/video.mp4"     # copy here first to avoid unicode filename issues
OUT_PATH = "/Users/$USER/output.gif"

FPS_OUT = 10                     # 8-12 recommended for GIFs
CELL_SIZE = 8                    # font size (8 = dense, 12 = readable)
MAX_DURATION = 8.0               # clip length in seconds

# Density palette — 19-level ramp
PAL = " .'`-:;!><=+*^~?/|(){}[]#&$@%"
PAL_N = len(PAL) - 1

# ── Font ───────────────────────────────────────────────────────
FONT_PATH = "/System/Library/Fonts/Menlo.ttc"   # macOS
font = ImageFont.truetype(FONT_PATH, CELL_SIZE)
asc, desc = font.getmetrics()
CH = asc + desc
CW = font.getbbox("M")[2] - font.getbbox("M")[0]

# ── Grid: adjust target_cols for widescreen (16:9) or square (1:1) ──
target_cols = 80                 # character columns
VW = target_cols * CW
target_rows = int(target_cols * 9 / 16)   # 16:9 widescreen
VH = target_rows * CH

COLS = VW // CW
ROWS = VH // CH
ox = (VW - COLS * CW) // 2
oy = (VH - ROWS * CH) // 2

print(f"Grid: {COLS}x{ROWS} cells ({VW}x{VH}px)")

# ── Pre-rasterize characters ───────────────────────────────────
char_bm = {}
for c in PAL:
    if c == " ": continue
    img = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(img).text((0, 0), c, fill=255, font=font)
    arr = np.array(img, dtype=np.float32) / 255.0
    if arr.max() > 0.01:
        char_bm[c] = arr

# ── ffmpeg pipe ────────────────────────────────────────────────
total_frames = int(MAX_DURATION * FPS_OUT)

cmd = [
    "ffmpeg", "-y",
    "-i", SRC_VIDEO,
    "-t", str(MAX_DURATION),
    "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{COLS}x{ROWS}",
    "-r", str(FPS_OUT),
    "-"
]
pipe = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
frame_size = COLS * ROWS * 3
frames = []
t0 = time.time()

for fi in range(total_frames):
    raw = pipe.stdout.read(frame_size)
    if len(raw) < frame_size: break

    frame = np.frombuffer(raw, dtype=np.uint8).reshape(ROWS, COLS, 3)
    r, g, b = frame[:,:,0].astype(np.float32), frame[:,:,1].astype(np.float32), frame[:,:,2].astype(np.float32)

    # Luminance → characters
    lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
    # For dark videos, uncomment: lum = np.power(np.clip(lum, 0, 1), 0.35)

    canvas = np.zeros((VH, VW, 3), dtype=np.uint8)

    for row in range(ROWS):
        py = oy + row * CH
        for col in range(COLS):
            v = lum[row, col]
            if v < 0.03: continue   # lower to 0.008 for dark videos

            ci = min(int(round(v * PAL_N)), PAL_N)
            ch = PAL[ci]
            if ch == " " or ch not in char_bm: continue

            # Preserve source colors, boost for visibility
            sr, sg, sb = r[row,col], g[row,col], b[row,col]
            boost = np.clip(v * 1.8 + 0.25, 0.3, 1.0)
            color = (
                min(255, int(sr * boost)),
                min(255, int(sg * boost)),
                min(255, int(sb * boost)),
            )

            alpha = char_bm[ch]
            px = ox + col * CW
            y1, x1 = py, px
            y2, x2 = min(py+CH, VH), min(px+CW, VW)
            ah, aw = y2-y1, x2-x1
            if ah <= 0 or aw <= 0: continue

            a = alpha[:ah, :aw, np.newaxis]
            col_arr = np.array(color, dtype=np.float32).reshape(1,1,3)
            existing = canvas[y1:y2, x1:x2].astype(np.float32)
            canvas[y1:y2, x1:x2] = np.maximum(existing, a * col_arr).astype(np.uint8)

    frames.append(Image.fromarray(canvas))

    if (fi+1) % 10 == 0:
        print(f"  frame {fi+1}/{total_frames}  ({(fi+1)/(time.time()-t0):.1f} fps)")

pipe.stdout.close()
pipe.wait()

if not frames:
    print("ERROR: No frames extracted. Check SRC_VIDEO path.")
    exit(1)

# ── Save GIF ───────────────────────────────────────────────────
frame_dur = int(1000 / FPS_OUT)
frames[0].save(OUT_PATH, save_all=True, append_images=frames[1:],
               duration=frame_dur, loop=0, optimize=False)

elapsed = time.time() - t0
size_kb = os.path.getsize(OUT_PATH) / 1024
sample = np.array(frames[len(frames)//2], dtype=float)
print(f"\nDone in {elapsed:.1f}s — {OUT_PATH}")
print(f"  {VW}x{VH} | {len(frames)} frames | {len(frames)/FPS_OUT:.1f}s @ {FPS_OUT}fps | {size_kb:.0f} KB")
print(f"  Mid-frame: mean={sample.mean():.1f}  max={sample.max():.0f}  active={(sample.max(axis=2)>10).mean()*100:.1f}%")
