import Foundation
import CoreMIDI

// Generic CoreMIDI LED/output test for MIDI control surfaces.
// Usage examples:
//   swift midi_led_test.swift --dest-contains SINCO --notes 46,47,94,93,95 --channels 1 --velocities 1,20,64,100,127
//   swift midi_led_test.swift --dest-contains "APC MINI" --notes 0,1,2,3 --channels 1 --velocities 1,3,5

struct Options {
    var destContains = ""
    var notes: [UInt8] = [0]
    var channels: [UInt8] = [1]
    var velocities: [UInt8] = [0, 20, 64, 100, 127]
    var dwellUS: UInt32 = 250_000
    var allDests = true
    var offAtEnd = true
    var loops = 1
    var listOnly = false
}

func prop(_ obj: MIDIObjectRef, _ key: CFString) -> String {
    var u: Unmanaged<CFString>?
    if MIDIObjectGetStringProperty(obj, key, &u) == noErr, let s = u?.takeRetainedValue() { return s as String }
    return ""
}

func csv(_ s: String) -> [UInt8] {
    s.split(separator: ",").compactMap { UInt8($0.trimmingCharacters(in: .whitespaces)) }
}

func parseArgs() -> Options {
    var o = Options(); var args = Array(CommandLine.arguments.dropFirst())
    while !args.isEmpty {
        let a = args.removeFirst()
        switch a {
        case "--dest-contains": if !args.isEmpty { o.destContains = args.removeFirst() }
        case "--notes": if !args.isEmpty { o.notes = csv(args.removeFirst()) }
        case "--channels": if !args.isEmpty { o.channels = csv(args.removeFirst()) }
        case "--velocities": if !args.isEmpty { o.velocities = csv(args.removeFirst()) }
        case "--dwell-ms": if !args.isEmpty { o.dwellUS = (UInt32(args.removeFirst()) ?? 250) * 1000 }
        case "--loops": if !args.isEmpty { o.loops = Int(args.removeFirst()) ?? 1 }
        case "--single-dest": o.allDests = false
        case "--leave-on": o.offAtEnd = false
        case "--list": o.listOnly = true
        default: break
        }
    }
    return o
}

func send(_ bytes: [UInt8], to dest: MIDIEndpointRef, via port: MIDIPortRef) {
    var packetList = MIDIPacketList()
    var packet = MIDIPacketListInit(&packetList)
    _ = MIDIPacketListAdd(&packetList, 1024, packet, 0, bytes.count, bytes)
    MIDISend(port, dest, &packetList)
}

let opts = parseArgs()
print("CoreMIDI destinations:")
var dests: [(Int, MIDIEndpointRef, String)] = []
for i in 0..<MIDIGetNumberOfDestinations() {
    let ep = MIDIGetDestination(i)
    let name = prop(ep, kMIDIPropertyDisplayName)
    print("\(i): \(name)")
    if opts.destContains.isEmpty || name.localizedCaseInsensitiveContains(opts.destContains) { dests.append((i, ep, name)) }
}
if opts.listOnly { exit(0) }
if !opts.allDests, let first = dests.first { dests = [first] }
if dests.isEmpty { fputs("No matching destinations\n", stderr); exit(2) }

var client = MIDIClientRef(); var port = MIDIPortRef()
MIDIClientCreate("midi-led-test" as CFString, nil, nil, &client)
MIDIOutputPortCreate(client, "led-test-out" as CFString, &port)

print("Testing notes \(opts.notes), channels \(opts.channels), velocities \(opts.velocities), loops \(opts.loops)")
for loop in 1...max(1, opts.loops) {
    print("loop \(loop)")
    for channel in opts.channels {
        let statusOn = UInt8(0x90 | ((channel - 1) & 0x0F))
        let statusOff = UInt8(0x80 | ((channel - 1) & 0x0F))
        for velocity in opts.velocities {
            for note in opts.notes {
                for (_, dest, name) in dests {
                    print("ch=\(channel) note=\(note) vel=\(velocity) -> \(name)")
                    send([statusOn, note, velocity], to: dest, via: port)
                }
                usleep(opts.dwellUS)
            }
        }
        if opts.offAtEnd {
            for note in opts.notes {
                for (_, dest, _) in dests {
                    send([statusOff, note, 0], to: dest, via: port)
                    send([statusOn, note, 0], to: dest, via: port)
                }
            }
        }
    }
}
print("Done")
