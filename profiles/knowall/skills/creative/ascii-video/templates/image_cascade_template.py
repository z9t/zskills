#!/usr/bin/env python3
"""Ember Cascade — Image-driven looping ASCII GIF template.
Modify SRC_PATH, VW/VH, base_speed, GAMMA, palettes, colors to customize.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os, time

# ── Configuration ──────────────────────────────────────────────
SRC_PATH = "source.jpg"
OUT_PATH = "output.gif"

VW, VH = 480, 480
FPS = 15
CELL_SIZE = 16
GAMMA = 0.85
base_speed = 2.5  # rows/sec

PAL_DENSE  = " .:;+=xX$#@\u2588"
PAL_DOTS   = "\u00b7\u2218\u2022\u25cf\u2605\u2736*+#"

# Color palettes (customize per image)
MAIN_PALETTE = [(25,4,4), (55,8,6), (95,16,12), (140,28,20),
                (185,42,28), (220,60,38), (245,85,50), (255,120,70)]
BG_PALETTE   = [(8,2,2), (15,4,3), (22,6,5), (30,10,8), (40,14,10)]

# ── Font ───────────────────────────────────────────────────────
FONT_PATH = "/System/Library/Fonts/Menlo.ttc"
font = ImageFont.truetype(FONT_PATH, CELL_SIZE)
asc, desc = font.getmetrics()
CH = asc + desc
CW = font.getbbox("M")[2] - font.getbbox("M")[0]
COLS = VW // CW; ROWS = VH // CH
ox = (VW - COLS * CW) // 2; oy = (VH - ROWS * CH) // 2
DURATION = ROWS / base_speed
total_frames = int(round(DURATION * FPS))

# ── Pre-rasterize ──────────────────────────────────────────────
def rasterize(chars_str):
    bm = {}
    for c in chars_str:
        if c == " ": continue
        img = Image.new("L", (CW, CH), 0)
        ImageDraw.Draw(img).text((0, 0), c, fill=255, font=font)
        arr = np.array(img, dtype=np.float32) / 255.0
        if arr.max() > 0.01: bm[c] = arr
    return bm
bm_dense = rasterize(PAL_DENSE)
bm_dots  = rasterize(PAL_DOTS)

# ── Source image ──────────────────────────────────────────────
src = Image.open(SRC_PATH).convert("L")
src_data = np.array(src.resize((COLS, ROWS), Image.LANCZOS), dtype=np.float32) / 255.0

# ── Per-cell char/color helpers (scalar, not array) ────────────
def _char(v, pal):
    n = len(pal) - 1; ci = min(int(round(v * n)), n); return pal[ci]
def _color(v, palette):
    n = len(palette) - 1; idx = min(int(round(v * n)), n); return palette[idx]

# ── Render char (additive blend) ───────────────────────────────
def render_char(canvas, ch, px, py, color, bm_cache):
    if ch == " " or ch not in bm_cache: return
    alpha = bm_cache[ch]; y2 = min(py + CH, VH); x2 = min(px + CW, VW)
    ah, aw = y2 - py, x2 - px
    if ah <= 0 or aw <= 0: return
    a = alpha[:ah, :aw, np.newaxis]
    col = np.array(color, dtype=np.float32).reshape(1, 1, 3)
    existing = canvas[py:y2, px:x2].astype(np.float32)
    canvas[py:y2, px:x2] = np.maximum(existing, a * col).astype(np.uint8)

# ── Background: animated smooth noise ──────────────────────────
def _hash2d(ix, iy):
    n = ix * 374761393 + iy * 668265263
    n = (n ^ (n >> 13)) * 1274126177
    return ((n ^ (n >> 16)) & 0x7fffffff).astype(np.float32) / 0x7fffffff

def _smootherstep(t):
    t = np.clip(t, 0, 1); return t*t*t*(t*(t*6 - 15) + 10)

def _value_noise_2d(x, y):
    ix = np.floor(x).astype(np.int64); iy = np.floor(y).astype(np.int64)
    fx = _smootherstep(x - ix); fy = _smootherstep(y - iy)
    n00 = _hash2d(ix, iy); n10 = _hash2d(ix+1, iy)
    n01 = _hash2d(ix, iy+1); n11 = _hash2d(ix+1, iy+1)
    nx0 = n00*(1-fx) + n10*fx; nx1 = n01*(1-fx) + n11*fx
    return nx0*(1-fy) + nx1*fy

def render_background(t, grid_cc, grid_rr):
    val = np.zeros((ROWS, COLS), dtype=np.float32); amp = 1.0; freq = 0.06
    for i in range(4):
        phase = t*(0.15 + i*0.08)
        x = grid_cc*freq + phase + i*17.3; y = grid_rr*freq*0.85 - phase*0.6 + i*31.7
        val += _value_noise_2d(x, y) * amp; amp *= 0.5; freq *= 2.0
    val = np.clip(val / ((1 - 0.5**4) / 0.5) * 0.35, 0, 1)
    canvas = np.zeros((VH, VW, 3), dtype=np.uint8)
    for row in range(ROWS):
        py = oy + row * CH
        for col in range(COLS):
            v = val[row, col]
            if v < 0.02: continue
            ch = _char(v, PAL_DENSE)
            render_char(canvas, ch, ox + col*CW, py, _color(v, BG_PALETTE), bm_dense)
    return canvas

# ── Image cascade layer ────────────────────────────────────────
col_phase = np.linspace(0, ROWS * 0.7, COLS)

def render_cascade(t, mutation_rng):
    offsets = (col_phase + t * base_speed) % ROWS
    canvas = np.zeros((VH, VW, 3), dtype=np.uint8)
    for row in range(ROWS):
        for col in range(COLS):
            src_row = int((row + offsets[col]) % ROWS)
            v = src_data[src_row, col]
            v = np.clip(v + mutation_rng.uniform(-0.03, 0.03), 0, 1)
            if v < 0.04: continue
            ch = _char(v, PAL_DENSE)
            if ch == " " or ch not in bm_dense: continue
            render_char(canvas, ch, ox + col*CW, oy + row*CH, _color(v, MAIN_PALETTE), bm_dense)
    return canvas

# ── Ember particles ───────────────────────────────────────────
def render_embers(t, rng):
    canvas = np.zeros((VH, VW, 3), dtype=np.uint8)
    rng_state = rng.get_state(); rng.seed(int(t*1000) % (2**31-1))
    for _ in range(60):
        col = rng.uniform(0, COLS-1); row = (rng.uniform(0, ROWS) + t*rng.uniform(4,9)) % ROWS
        px = ox + int(col*CW); py = oy + int(row*CH)
        b = rng.uniform(0.3, 1.0)
        ch = rng.choice(list(bm_dots.keys())) if bm_dots else "."
        render_char(canvas, ch, px, py, (int(200*b+55), int(60*b+20), int(15*b+5)), bm_dots)
    rng.set_state(rng_state)
    return canvas

# ── Blend & shaders ───────────────────────────────────────────
def blend_screen(base, top):
    af = base.astype(np.float32)/255.0; bf = top.astype(np.float32)/255.0
    return np.clip((1 - (1-af)*(1-bf))*255, 0, 255).astype(np.uint8)

def tonemap(canvas, gamma=0.75):
    f = canvas.astype(np.float32); sub = f[::4, ::4]
    lo = np.percentile(sub, 1); hi = np.percentile(sub, 99.5)
    if hi - lo < 10: hi = max(hi, lo + 10)
    return (np.clip((f - lo)/(hi - lo), 0, 1) ** gamma * 255).astype(np.uint8)

_vig_cache = None
def sh_vignette(canvas, strength=0.15):
    global _vig_cache
    if _vig_cache is None or _vig_cache.shape[:2] != canvas.shape[:2]:
        h, w = canvas.shape[:2]
        Y = np.linspace(-1, 1, h, dtype=np.float32)[:, None]
        X = np.linspace(-1, 1, w, dtype=np.float32)[None, :]
        _vig_cache = np.clip(1.0 - np.sqrt(X**2 + Y**2) * strength, 0.1, 1.0)[:,:,None]
    return np.clip(canvas.astype(np.float32) * _vig_cache, 0, 255).astype(np.uint8)

def sh_grain(canvas, amt=5):
    h, w = canvas.shape[:2]
    noise = np.random.randint(-amt, amt+1, (h//2, w//2, 1), dtype=np.int16)
    noise = np.repeat(np.repeat(noise, 2, axis=0), 2, axis=1)[:h, :w]
    return np.clip(canvas.astype(np.int16) + noise, 0, 255).astype(np.uint8)

# ── Render ────────────────────────────────────────────────────
grid_cc = np.tile(np.arange(COLS, dtype=np.float32), (ROWS, 1))
grid_rr = np.tile(np.arange(ROWS, dtype=np.float32)[:, None], (1, COLS))
mutation_rng = np.random.RandomState(42)
particle_rng = np.random.RandomState(7)

frames = []; t_start = time.time()
print(f"Grid: {COLS}x{ROWS} | Duration: {DURATION:.1f}s | Frames: {total_frames}")
for fi in range(total_frames):
    t = fi / FPS
    bg = render_background(t, grid_cc, grid_rr)
    cascade = render_cascade(t, mutation_rng)
    embers = render_embers(t, particle_rng)
    canvas = blend_screen(bg, cascade)
    canvas = blend_screen(canvas, embers)
    canvas = tonemap(canvas, gamma=GAMMA)
    canvas = sh_vignette(canvas, 0.15)
    canvas = sh_grain(canvas, 5)
    frames.append(Image.fromarray(canvas))
    if (fi+1) % 20 == 0: print(f"  {fi+1}/{total_frames}")

frames[0].save(OUT_PATH, save_all=True, append_images=frames[1:],
               duration=int(1000/FPS), loop=0, optimize=False)
elapsed = time.time() - t_start
size_kb = os.path.getsize(OUT_PATH) / 1024
mid = np.array(frames[len(frames)//2], dtype=float)
print(f"Done in {elapsed:.1f}s | {OUT_PATH}")
print(f"  {VW}x{VH} | {total_frames}f | {DURATION:.1f}s@{FPS}fps | {size_kb:.0f}KB")
print(f"  Brightness: mean={mid.mean():.1f} max={mid.max():.0f}")
