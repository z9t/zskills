# Why Emoji for Menu Bar Icons

The DNSdish icon implementation went through multiple failures before
landing on emoji rendering. This documents what didn't work and why.

## Attempt 1: Complex Pixelmator SVGs + Template Mode

Max exported SVG icons from Pixelmator Pro at 512×512 with 97+ path elements,
multiple layers, opacity tricks, and shading. When rendered as NSImage with
`isTemplate = true` at 22×18px, the overlapping paths collapsed into an
unrecognisable blob. Max described the results as: "cow's head", "bison",
"round explosion thing", "spray can lid".

**Why it fails:** Template mode maps all non-transparent pixels to a single
colour. With 97 overlapping shaded paths, the silhouette bears no resemblance
to the original design.

## Attempt 2: Programmatic Drawing

NSBezierPath drawings for the dish and finger-up icons. The dish worked but
the finger consistently looked like a "microphone." Getting hand-drawn shapes
right at 18×18px is surprisingly difficult — proportions that work at full
size look wrong when tiny.

## Attempt 3: Simplified Single-Path SVGs

Hand-crafted simple SVGs with `viewBox="0 0 22 18"`, single `fill="#000"` path.
These rendered cleanly as templates but Max's versions were overwritten by the
simplified ones, creating confusion about which SVGs were loaded. SPM resource
bundling cache meant old SVGs persisted even after source files changed.

## Attempt 4: What Worked — Emoji

SOOPBar's approach: render a character from a font as an NSImage template.
Their "S" came from the Fraunces variable font. DNSdish uses 📡 (U+1F4E1)
from Noto Emoji. Single character, system-rendered, perfectly scaled.

## Key Lessons

1. **Never use complex multi-path SVGs at menu bar size with template mode.**
   The silhouette will not resemble the design.

2. **SPM caches resource bundles aggressively.** After changing SVG resources,
   run `swift package clean && swift build` — incremental builds won't pick
   up new resource files.

3. **Programmatic drawing at 18×18 is error-prone.** Stick to established
   shapes or use emoji/fonts.

4. **`git checkout -- <file>` nukes uncommitted work with no undo.**
   If recent features exist only in the working tree, checkout destroys them.
   Commit or stash before reverting.

5. **The emoji approach works because the system font handles all rendering.**
   No SVG scaling, no path complexity, no template mode artifacts. Just a
   character drawn at the right size.
