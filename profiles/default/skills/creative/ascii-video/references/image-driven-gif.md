# Image-Driven Looping ASCII GIF

Convert a single source image into a seamlessly looping animated ASCII GIF.  
**Mode**: Image-driven generative — sits between Generative and Video-to-ASCII.  
**Output**: GIF (Pillow direct, no ffmpeg needed).

> **See also:** architecture.md · composition.md · effects.md · troubleshooting.md

## Creative Standard

Same bar as the full pipeline: multi-layer composition, animated background, proper tonemap, shaders. No flat black. Loops cleanly without visible discontinuity.

## Architecture

```
IMAGE → ASCII BRIGHTNESS MAP → LAYERED ANIMATION → COMPOSITE → TONEMAP → SHADERS → GIF
```

### Layers (minimum 2, typically 3)

| Layer | Purpose | Grid | Palette | Blend |
|-------|---------|------|---------|-------|
| Background | Animated texture — never flat black | md | PAL_DENSE | base |
| Image cascade | Source image as scrolling/staggered ASCII | md | PAL_DENSE | screen |
| Particles | Sparse accents (embers, sparks, dots) | md | PAL_DOTS | screen |

### Seamless Looping

The critical constraint: frame 0 must visually match frame N. Achieved by setting `DURATION = ROWS / base_speed` so the image completes exactly one full scroll cycle:

```python
base_speed = 2.5  # rows/sec — tune for desired pace
DURATION = ROWS / base_speed
total_frames = int(round(DURATION * FPS))
```

At `t = DURATION`, the global offset wraps exactly to `ROWS`, matching `t = 0`. Column-phase staggering doesn't break this since all columns advance at the same uniform rate — only their starting phase differs.

### Column-Phase Staggering

For a cascading/waterfall effect without per-column speed variation (which breaks looping):

```python
col_phase = np.linspace(0, ROWS * 0.7, COLS)  # spread columns across 70% of image
offsets = (col_phase + t * base_speed) % ROWS
```

Each column samples from a different starting row. Uniform drift advances all columns together. The stagger comes from phase, not speed.

### Per-Cell Character Selection (Scalar Pitfall)

When iterating cell-by-cell, don't call `val2char()` on scalar values — it expects arrays. Compute directly:

```python
n = len(pal) - 1
ci = min(int(round(v * n)), n)
ch = pal[ci]
```

### Background Requirement

Never flat black. Use animated smooth noise (fBM) in a dark tint matching the image's dominant color:

```python
def render_background(t, grid_cc, grid_rr):
    val = np.zeros((ROWS, COLS), dtype=np.float32)
    amp = 1.0; freq = 0.06
    for i in range(4):  # 4-octave fBM
        phase = t * (0.15 + i * 0.08)
        x = grid_cc * freq + phase + i * 17.3
        y = grid_rr * freq * 0.85 - phase * 0.6 + i * 31.7
        val += _value_noise_2d(x, y) * amp
        amp *= 0.5; freq *= 2.0
    val = val / ((1 - 0.5**4) / 0.5)
    val = np.clip(val * 0.35, 0, 1)  # keep dim
    # Render with dark palette colors
```

### Composite Pipeline

```python
canvas = blend_screen(bg, cascade)     # screen: always brightens, safe for dark inputs
canvas = blend_screen(canvas, embers)  # add particles on top
canvas = tonemap(canvas, gamma=0.85)   # lift shadows, don't clip
canvas = sh_vignette(canvas, 0.15)     # edge darkening
canvas = sh_grain(canvas, amt=5)       # film texture
```

## Tuning Knobs

| Parameter | Effect | Default |
|-----------|--------|---------|
| `base_speed` | Fall speed (ROWS / DURATION) | 2.5 |
| `GAMMA` | Brightness lift (<1=brighter, >1=darker) | 0.85 |
| `n_embers` | Particle count | 60 |
| `vignette_strength` | Edge darkening | 0.15 |
| `grain_amt` | Film grain intensity | 5 |
| `col_phase_spread` | How far columns are staggered (fraction of ROWS) | 0.7 |
| Background `val * multiplier` | Background visibility | 0.35 |

## Resolution Guidance

| Canvas | ROWS (16px font) | DURATION at 2.5 rows/sec | Frames at 15fps | Approx Size |
|--------|------------------|--------------------------|-----------------|-------------|
| 480×480 | 25 | 10.0s | 150 | ~16 MB |
| 640×640 | 33 | 13.2s | 198 | ~35 MB |
| 320×320 | 16 | 6.4s | 96 | ~6 MB |

Prefer 480×480 or smaller for GIFs. MP4 output scales better if larger canvas is needed.

## Complete Script Template

See `scripts/image_cascade_template.py` — self-contained script with background fBM, column-phase cascade, ember particles, tonemap, vignette, and grain. Accepts source image path and outputs GIF.
