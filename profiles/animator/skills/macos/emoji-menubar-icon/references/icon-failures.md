# DNSDish Icon — What Failed

Documenting everything attempted so the next builder doesn't repeat it.

## Goal
Replace the programmatic NSBezierPath menu bar icon with a proper SVG/emoji
icon supporting three states: normal (dish), thinking (animated), error (finger).

## Attempts (in order)

### 1. Load 512×512 Pixelmator SVGs as template images
**File:** `dns-dish_menubar.svg` et al. (62KB, 97 paths)
**Approach:** `NSImage(contentsOfFile:)` → `isTemplate = true` → 22×22
**Result:** Blob — complex multi-path SVGs with shading/strokes/opacity collapse
into an unrecognizable silhouette when template-rendered at menu bar size.

### 2. Same SVGs without template mode
**Result:** "Round explosion thing" / "bison head" — SVG shading paths designed for
512×512 don't scale to 22×18.

### 3. Rasterize SVGs to PNG via qlmanage
**Result:** qlmanage hung/timed out, no output files produced.

### 4. Programmatic drawing — dish + finger shapes
**Result:** Dish looked like "spray can head" / "microphone".

### 5. Simplified single-path SVGs embedded as strings
**Result:** Shapes didn't match intended design — "dish facing the ground."

### 6. Max's Pixelmator exports at 22×18
**Result:** Pixelmator adds shading paths even at small sizes.

### 7. Emoji rendering (CURRENT — WORKING)
**Approach:** `NSAttributedString` with emoji, drawn into NSImage, isTemplate = true.

## What Actually Works
- Emoji rendered via system font as template images
- Frame size: 22×18 (icon) inside 24×18 (MenuBarExtra padding)
- `image.isTemplate = true` for light/dark mode adaptation

## What NOT to try
- Complex multi-path SVGs at any size with `isTemplate = true`
- Programmatic NSBezierPath drawing at 18×18
- qlmanage for SVG rasterization
- Pixelmator exports for template icons
