# DNSdish Menu Bar Icon Session Notes (2026-05-22)

## Problem

DNSdish menu bar icon rendered as unrecognizable blob ("bison", "spray can",
"explosion") when using 512x512 Pixelmator SVGs with `isTemplate = true`.

## Root cause

Pixelmator exports complex multi-path SVGs with shading layers, opacity, and
stroke/fill combinations. Template mode flattens ALL non-transparent pixels
into a single solid color — overlapping shading paths create a silhouette
blob that looks nothing like the intended icon.

## Attempted fixes (all failed)

1. **Template mode on complex SVGs** — blob
2. **Non-template mode on complex SVGs** — renders in original colors, but
   always black (no light/dark adaptation), still a blob at 22x18
3. **Programmatic NSBezierPath drawing** — finger looked like microphone,
   dish proportions wrong at menu bar scale
4. **Simplified inline SVGs** — rendered but design quality poor
5. **NSStatusBar with bundled SVGs** — resource bundle not copied to .app,
   status item didn't appear

## Solution

Render the 📡 emoji (U+1F4E1) from Noto Emoji font as a template image.
Same approach as SOOPBar rendering "S" from Fraunces font. Clean, crisp,
light/dark adaptive, zero rendering issues.

## Key takeaway

For menu bar icons: emoji/font glyph > simple single-path SVG > programmatic
drawing. Complex graphic-design SVGs are not suitable for menu bar template
rendering at any size.
