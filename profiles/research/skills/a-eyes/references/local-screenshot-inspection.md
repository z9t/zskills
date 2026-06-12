# Local screenshot inspection fallback

Use this when a user references local screenshots and a direct visual path is inconclusive or file names contain awkward Unicode/spacing.

## Pattern

1. Preserve the originals. Copy screenshots to simple temporary names such as `/tmp/shot1.png`, `/tmp/shot2.png`.
2. Verify the images are real and comparable by reading dimensions with PIL:

```sh
python3 - <<'PY'
from PIL import Image
for path in ['/tmp/shot1.png', '/tmp/shot2.png']:
    im = Image.open(path)
    print(path, im.size)
PY
```

3. If a full vision pass is not available, create a low-resolution luminance/ASCII preview to reason about broad layout, scroll bars, large artifacts, and relative density. This is not a substitute for final visual QA, but it is useful for triage and advice.

```sh
python3 - <<'PY'
from PIL import Image
chars = ' .:-=+*#%@'
for idx in [1, 2]:
    im = Image.open(f'/tmp/shot{idx}.png').convert('L')
    w, h = im.size
    new_w = 70
    new_h = int(h / w * new_w * 0.45)
    im = im.resize((new_w, new_h))
    print('\nSHOT', idx, w, h)
    for y in range(new_h):
        print(''.join(chars[im.getpixel((x, y)) * len(chars) // 256] for x in range(new_w)))
PY
```

4. Be explicit about confidence. If the fallback only supports broad layout inference, say so; do not claim pixel-level inspection.

## UI guidance captured from this session

For small SwiftUI/popover panels, avoid an always-visible nested scrollbar for short-to-medium content. Prefer:

- natural height for the current/normal content,
- a threshold such as 5-8 rows before clipping,
- `+ N more` / `Show more` progressive disclosure for overflow,
- optional scroll only in the expanded or genuinely long state.

This keeps the default view legible and avoids making a small panel feel cramped while still handling growth.