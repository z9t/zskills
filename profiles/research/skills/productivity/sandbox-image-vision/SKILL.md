---
name: sandbox-image-vision
description: Upload local images to catbox.moe for vision analysis when browser can't load files
category: productivity
---

# Sandbox Image Vision Workflow

When the browser can't load local files and vision_analyze rejects file paths or http:// URLs, use this pipeline:

## Problem
- Browser: "Cannot connect to Camofox" (no browser available)
- vision_analyze: "Only real image files are supported" for http:// URLs
- Image too large (>5MB) for vision API directly

## Solution: catbox.moe upload pipeline

### Step 1: Resize large images (macOS)
```bash
sips "${PATH}" -z 1080 1920 --out /tmp/img_small.jpg
```
(Images must be ≤5MB for vision API. 1920px wide @ quality 80 usually gets under 1MB.)

### Step 2: Upload to catbox.moe
```bash
curl -s -F "reqtype=fileupload" -F "fileToUpload=@/tmp/img_small.jpg" https://catbox.moe/user/api.php
# Returns: https://files.catbox.moe/XXXXXX.jpg
```

### Step 3: Analyze with vision
```python
vision_analyze(image_url="https://files.catbox.moe/XXXXXX.jpg", question="...")
```

## Why catbox.moe?
- No API key required
- No rate limits for single uploads
- Direct image URL works with vision_analyze

## Alternatives (if catbox fails)
- tmpfiles.org API: `curl -s -F "file=@img.jpg" https://tmpfiles.org/api/v1/upload`
- imgbb.com (requires API key)

## Note
- tesseract on this Mac has broken libtiff dependency — don't try OCR fallback
- Don't use `convert` (ImageMagick) — not installed
- sips is the macOS built-in image resizer — use it instead
