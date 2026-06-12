# Source-Image Animation Archetypes

Proven patterns for converting a static source image into an animated ASCII GIF. Each archetype is a complete visual language — choose based on the source image's mood and desired effect.

## Archetype 1: Ember Cascade
**Source: bold graphic design (tshirt/poster), warm tones**

- **Motion**: Uniform vertical fall with column-staggered phases (`col_phase + t * base_speed % ROWS`)
- **Background**: fBM smooth noise in deep crimson (4 octaves, `bri=0.35`) — never flat black
- **Palette**: PAL_DENSE (11-level density ramp)
- **Color**: Discrete red→amber palette (deep crimson through hot orange)
- **Particles**: Sparse ember dots (PAL_DOTS chars), amber-hot colors, drifting between columns
- **Blend**: Screen-blend all layers
- **Shaders**: Vignette (strength 0.15) + grain (amt 5)
- **Looping**: Set `DURATION = ROWS / base_speed` for exact one-cycle loop. At slow speeds (<1 rows/sec) the loop discontinuity is negligible even without exact matching.
- **Tuning**: User iterates by numeric parameters — `base_speed`, `gamma`, `n_embers`

## Archetype 2: Ripple
**Source: dark atmospheric background, cool tones**

- **Motion**: Horizontal sine wave displacement. Three wave layers: slow main (freq 0.8), secondary (freq 1.3), fine ripple (freq 2.1). Fractional column sampling for smooth displacement.
- **Background**: Subtle per-frame static noise (density 0.03, brightness 0.15)
- **Palette**: PAL_DENSE
- **Color**: Monochrome teal/cyan phosphor palette (cold CRT aesthetic)
- **Particles**: None
- **Blend**: Max of ripple and dim background
- **Shaders**: Vignette (strength 0.12) + scanlines (intensity 0.03, spacing 3)
- **Best for**: Dark source images (mean luminance <60). Use `src_data * 1.4` contrast boost for very dark sources.

## Archetype 3: Terrain Scan
**Source: topographical/data-visualization imagery, cool dark tones**

- **Motion**: Vertical scanline sweeps bottom→top. Characters at scanline = full brightness. Exponential fade behind (`v * exp(-dist * 0.8)`). Dim preview below scanline (0.12x). Residual glow above trail (0.06x).
- **Background**: Faint grid lines (horizontal every row, vertical every 8 cols) in dark blue
- **Palette**: PAL_DENSE
- **Color**: Arctic blue discrete palette (cold LIDAR feel)
- **Particles**: None
- **Shaders**: Vignette only (strength 0.10)
- **Best for**: Very dark sources. Apply `np.clip(src * 1.4, 0, 1)` contrast boost for sources with mean luminance <60.

## Universal Patterns

### Tonemap Gamma Tuning
User tunes brightness via gamma, not linear multipliers:
- 0.85: dark, restrained (mean brightness ~13)
- 0.65: moderate
- 0.40: aggressive shadow lift (mean brightness ~22)

Always use the adaptive `tonemap()` (percentile-based normalization + gamma) — never `canvas * N`.

### User Tuning Style
This user provides precise numeric adjustments with minimal words:
- "0.2 per sec pls 0.4 gamma ans 25 embers" → `base_speed=0.2, GAMMA=0.4, n_embers=25`
- "even slower pls amd darker is good too" → decrease speed, increase gamma
- "200 embers pls" → `n_embers=200`

Accept brief numeric instructions without asking for clarification. Apply all changes in one pass.

### Font (macOS)
Always `Menlo.ttc`, cell height via `font.getmetrics()` (ascent + descent), not textbbox.
