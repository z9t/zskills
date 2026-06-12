import Foundation
import CoreMIDI

// Generic CoreMIDI JSONL capture script for hardware-controller mapping.
// Usage:
//   swift midi_jsonl_capture.swift --source-contains SINCO --seconds 60 --out /tmp/midi-capture.jsonl

struct Options {
    var sourceContains = ""
    var seconds: Double = 60
    var outPath = "/tmp/midi-capture.jsonl"
    var listOnly = false
}

func property(_ obj: MIDIObjectRef, _ key: CFString) -> String {
    var unmanaged: Unmanaged<CFString>?
    if MIDIObjectGetStringProperty(obj, key, &unmanaged) == noErr, let s = unmanaged?.takeRetainedValue() {
        return s as String
    }
    return ""
}

func parseArgs() -> Options {
    var o = Options()
    var args = Array(CommandLine.arguments.dropFirst())
    while !args.isEmpty {
        let a = args.removeFirst()
        switch a {
        case "--source-contains": if !args.isEmpty { o.sourceContains = args.removeFirst() }
        case "--seconds": if !args.isEmpty { o.seconds = Double(args.removeFirst()) ?? o.seconds }
        case "--out": if !args.isEmpty { o.outPath = args.removeFirst() }
        case "--list": o.listOnly = true
        default: break
        }
    }
    return o
}

func kindName(_ status: UInt8) -> String {
    switch status & 0xF0 {
    case 0x80: return "noteOff"
    case 0x90: return "noteOn"
    case 0xA0: return "polyAftertouch"
    case 0xB0: return "controlChange"
    case 0xC0: return "programChange"
    case 0xD0: return "channelAftertouch"
    case 0xE0: return "pitchBend"
    default: return String(format: "0x%02X", status)
    }
}

func decode(_ bytes: [UInt8]) -> [String: Any] {
    guard let status = bytes.first else { return ["kind": "empty", "bytes": bytes] }
    let channel = Int(status & 0x0F) + 1
    var kind = kindName(status)
    var obj: [String: Any] = ["kind": kind, "channel": channel, "status": Int(status), "bytes": bytes.map(Int.init)]
    if bytes.count > 1 { obj["data1"] = Int(bytes[1]) }
    if bytes.count > 2 { obj["data2"] = Int(bytes[2]) }
    if kind == "noteOn" || kind == "noteOff" {
        obj["note"] = bytes.count > 1 ? Int(bytes[1]) : NSNull()
        obj["velocity"] = bytes.count > 2 ? Int(bytes[2]) : NSNull()
        if kind == "noteOn", bytes.count > 2, bytes[2] == 0 { kind = "noteOffViaZeroVelocity"; obj["kind"] = kind }
    } else if kind == "controlChange" {
        obj["cc"] = bytes.count > 1 ? Int(bytes[1]) : NSNull()
        obj["value"] = bytes.count > 2 ? Int(bytes[2]) : NSNull()
    } else if kind == "programChange" {
        obj["program"] = bytes.count > 1 ? Int(bytes[1]) : NSNull()
    }
    return obj
}

let opts = parseArgs()
print("CoreMIDI sources:")
var matched: [(Int, MIDIEndpointRef, String)] = []
for i in 0..<MIDIGetNumberOfSources() {
    let ep = MIDIGetSource(i)
    let name = property(ep, kMIDIPropertyDisplayName)
    print("\(i): \(name)")
    if opts.sourceContains.isEmpty || name.localizedCaseInsensitiveContains(opts.sourceContains) {
        matched.append((i, ep, name))
    }
}
if opts.listOnly { exit(0) }
if matched.isEmpty { fputs("No matching sources\n", stderr); exit(2) }

let outURL = URL(fileURLWithPath: opts.outPath)
try? FileManager.default.createDirectory(at: outURL.deletingLastPathComponent(), withIntermediateDirectories: true)
FileManager.default.createFile(atPath: opts.outPath, contents: nil)
let out = try FileHandle(forWritingTo: outURL)
defer { try? out.close() }

var client = MIDIClientRef()
var port = MIDIPortRef()
let start = Date()
MIDIClientCreateWithBlock("midi-jsonl-capture" as CFString, &client) { _ in }
MIDIInputPortCreateWithBlock(client, "capture-input" as CFString, &port) { packetList, srcConnRefCon in
    let source = srcConnRefCon != nil ? Unmanaged<NSString>.fromOpaque(srcConnRefCon!).takeUnretainedValue() as String : "unknown"
    var packet = packetList.pointee.packet
    for _ in 0..<packetList.pointee.numPackets {
        let bytes = Mirror(reflecting: packet.data).children.prefix(Int(packet.length)).compactMap { $0.value as? UInt8 }
        var obj = decode(bytes)
        obj["timestamp"] = ISO8601DateFormatter().string(from: Date())
        obj["elapsed"] = Date().timeIntervalSince(start)
        obj["source"] = source
        if let data = try? JSONSerialization.data(withJSONObject: obj, options: [.sortedKeys]), let line = String(data: data, encoding: .utf8) {
            print(line)
            try? out.write(contentsOf: Data((line + "\n").utf8))
        }
        packet = MIDIPacketNext(&packet).pointee
    }
}

var retained: [Unmanaged<NSString>] = []
for (idx, ep, name) in matched {
    let u = Unmanaged.passRetained(NSString(string: name))
    retained.append(u)
    MIDIPortConnectSource(port, ep, u.toOpaque())
    print("Connected source \(idx): \(name)")
}
print("Recording for \(opts.seconds)s -> \(opts.outPath)")
RunLoop.current.run(until: Date().addingTimeInterval(opts.seconds))
for u in retained { u.release() }
print("Done -> \(opts.outPath)")
