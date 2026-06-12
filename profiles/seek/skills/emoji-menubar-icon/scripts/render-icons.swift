#!/usr/bin/env swift

import AppKit
import Foundation

// From emoji-menubar-icon skill
func emojiToImage(_ emoji: String, size: NSSize) -> NSImage {
    let image = NSImage(size: size)
    image.lockFocusFlipped(true)
    defer { image.unlockFocus(); image.isTemplate = true }
    let fontSize: CGFloat = size.height * 0.85
    let font = NSFont.systemFont(ofSize: fontSize)
    let attrs: [NSAttributedString.Key: Any] = [
        .font: font,
        .foregroundColor: NSColor.black
    ]
    let string = NSAttributedString(string: emoji, attributes: attrs)
    let strSize = string.size()
    let x = (size.width - strSize.width) / 2
    let y = (size.height - strSize.height) / 2
    string.draw(at: NSPoint(x: x, y: y))
    return image
}

func savePNG(_ image: NSImage, path: String, size: NSSize) -> Bool {
    let retinaRep = NSBitmapImageRep(
        bitmapDataPlanes: nil,
        pixelsWide: Int(size.width * 2),
        pixelsHigh: Int(size.height * 2),
        bitsPerSample: 8,
        samplesPerPixel: 4,
        hasAlpha: true,
        isPlanar: false,
        colorSpaceName: .deviceRGB,
        bytesPerRow: 0,
        bitsPerPixel: 0
    )!
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: retinaRep)
    image.draw(in: NSRect(x: 0, y: 0, width: size.width * 2, height: size.height * 2),
               from: .zero, operation: .copy, fraction: 1.0)
    NSGraphicsContext.restoreGraphicsState()
    guard let png = retinaRep.representation(using: .png, properties: [:]) else { return false }
    try? png.write(to: URL(fileURLWithPath: path))
    return true
}

let iconSize = NSSize(width: 22, height: 18)

// Add your icons here:
let icons: [(emoji: String, name: String)] = [
    ("🎤", "mic-classic"),
    ("🎙️", "mic-studio"),
    ("🗣️", "speaking-head"),
    ("💬", "speech-bubble"),
]

let outputDir = CommandLine.arguments.count > 1
    ? CommandLine.arguments[1]
    : FileManager.default.currentDirectoryPath

for icon in icons {
    let image = emojiToImage(icon.emoji, size: iconSize)
    let path = "\(outputDir)/\(icon.name).png"
    let path2x = "\(outputDir)/\(icon.name)@2x.png"
    savePNG(image, path: path, size: iconSize)
    savePNG(image, path: path2x, size: iconSize)
    print("✓ \(icon.emoji)  \(icon.name)")
}

print("\n\(icons.count) icons rendered to \(outputDir)/")
