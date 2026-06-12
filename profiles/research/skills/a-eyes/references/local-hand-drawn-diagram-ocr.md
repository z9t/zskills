# Local hand-drawn diagram OCR fallback

Use this when a user provides local sketches, screenshots, Concepts exports, or handwritten project maps and the normal vision path is unavailable or insufficient.

## Concepts SVG exports

Concepts.app SVG exports may contain a single embedded PNG as a base64 `xlink:href="data:image/png;base64,..."`. Extract that PNG before OCR or visual processing:

```bash
python3 - <<'PY'
from pathlib import Path
import re, base64
svg = Path('/path/to/drawing.svg').read_text(errors='ignore')
m = re.search(r'xlink:href="data:image/png;base64,([^"]+)"', svg)
if not m:
    raise SystemExit('no embedded PNG found')
out = Path('/tmp/drawing_embedded.png')
out.write_bytes(base64.b64decode(m.group(1)))
print(out)
PY
```

## macOS Vision OCR from Swift

On macOS, Vision.framework can OCR local images without external binaries. This is useful when `tesseract`, ImageMagick, or Python OCR libraries are not installed.

```swift
import Foundation
import Vision
import AppKit

func recognize(_ path: String) {
    let url = URL(fileURLWithPath: path)
    guard let nsimg = NSImage(contentsOf: url),
          let tiff = nsimg.tiffRepresentation,
          let bitmap = NSBitmapImageRep(data: tiff),
          let cg = bitmap.cgImage else {
        print("NOIMAGE \(path)")
        return
    }

    let request = VNRecognizeTextRequest { req, err in
        if let err = err { print("ERR \(path): \(err)"); return }
        let obs = (req.results as? [VNRecognizedTextObservation]) ?? []
        print("\nFILE \(path)")
        for o in obs {
            let bb = o.boundingBox
            let cand = o.topCandidates(5)
                .map { "\($0.string) [\(String(format: "%.2f", $0.confidence))]" }
                .joined(separator: " | ")
            print(String(format: "bbox x=%.3f y=%.3f w=%.3f h=%.3f :: %@",
                         bb.origin.x, bb.origin.y, bb.width, bb.height, cand))
        }
    }
    request.recognitionLevel = .accurate
    request.usesLanguageCorrection = true
    request.recognitionLanguages = ["en-US"]

    do { try VNImageRequestHandler(cgImage: cg, options: [:]).perform([request]) }
    catch { print("PERFORMERR \(path): \(error)") }
}

for p in CommandLine.arguments.dropFirst() { recognize(p) }
```

Run it with:

```bash
swift /tmp/ocr.swift /path/to/screenshot.png /tmp/drawing_embedded.png
```

## Interpretation discipline

- Treat OCR as evidence, not truth: preserve uncertain readings and ask for a transcription when labels/arrows are important.
- For diagrams, extract: project names, arrows/relationships, clusters, lane labels, and repeated workflow verbs.
- If the user later provides a transcript/handoff, make it authoritative and correct earlier OCR guesses explicitly.
