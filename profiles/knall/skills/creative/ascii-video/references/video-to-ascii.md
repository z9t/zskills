# Video-to-ASCII Conversion

Quick-turnaround video → ASCII GIF conversion using ffmpeg pipe extraction.

## Quick Script Template

Use `scripts/video_to_ascii.py` as a starting point. Configure the top section:
- `SRC_VIDEO` — path to video file
- `OUT_PATH` — output GIF path
- `FPS_OUT` — output framerate (8-12 for GIFs)
- `CELL_SIZE` — font size (8 = dense, 12 = readable)
- `MAX_DURATION` — clip length in seconds
- `target_cols` — character grid width (~60-120 depending on video detail)

## Workflow

1. Probe the video: `ffprobe -v error -show_entries stream=width,height,duration,r_frame_rate`
2. Configure grid and framerate based on source
3. Run the script — ffmpeg pipe extracts frames at target resolution, maps luminance→characters, preserves source colors
4. Output as GIF via Pillow

## Unicode Filename Pitfall

ffmpeg and Python can choke on filenames with composed Unicode characters (accents, smart quotes). **Always copy to `/tmp/simple_name.mp4` before processing:**

```python
import glob, shutil
files = glob.glob('/path/to/*keyword*.mp4')
shutil.copy2(files[0], '/tmp/simple.mp4')
```

## Dark Video Handling (Fireworks, Night Scenes)

Videos with black backgrounds (fireworks, night footage, space) produce nearly invisible ASCII output because most pixels are below the luminance threshold. Three adjustments:

1. **Gamma-lift luminance before thresholding**: `lum = np.power(np.clip(lum, 0, 1), 0.35)` — pushes dark values into visible range
2. **Lower the character threshold**: `if v < 0.008: continue` instead of `0.03`
3. **Boost color visibility**: `boost = np.clip(v * 4.0 + 0.5, 0.4, 1.0)`
4. **Denser grid**: use more character columns (100-120) so fine bright trails (fireworks bursts) aren't lost in the downscale

Even with these adjustments, expect sparse output (2-5% active pixels). That's correct for this content — the video IS mostly dark.

## Size Management

| Setting | Effect on size | When to use |
|---------|---------------|-------------|
| Lower FPS (6-8) | Linear reduction | Videos where motion is slow/bursty |
| Larger CELL_SIZE | Fewer characters, smaller canvas | Thumbnail/preview GIFs |
| Fewer cols | Fewer characters | Low-detail source video |
| Shorter MAX_DURATION | Linear reduction | Testing/adjusting parameters |
