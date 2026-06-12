import Foundation
import CoreMIDI

// Zero-install APC MINI probe for macOS/CoreMIDI.
// Usage:
//   swift apc_mini_original_probe.swift sweep   # colour/velocity sweep
//   swift apc_mini_original_probe.swift shift   # note 98 only
//   swift apc_mini_original_probe.swift echo    # listen and echo pressed notes
//
// Original APC MINI verified map:
// - ch.1 notes 0-63 grid, 64-71 clip-stop row, 82-89 RHS buttons, 98 shift
// - ch.1 CC 48-55 faders, CC 56 master
// - velocity 127 = VDMX static-on; 0 off; 1..6 region-dependent colours/blinks

final class Box { var outPort = MIDIPortRef(); var dest = MIDIEndpointRef() }

func prop(_ obj: MIDIObjectRef, _ key: CFString) -> String? {
    var u: Unmanaged<CFString>?
    guard MIDIObjectGetStringProperty(obj, key, &u) == noErr, let x = u else { return nil }
    return x.takeRetainedValue() as String
}

func findDest() -> MIDIEndpointRef? {
    for i in 0..<MIDIGetNumberOfDestinations() {
        let ep = MIDIGetDestination(i)
        let name = prop(ep, kMIDIPropertyDisplayName) ?? prop(ep, kMIDIPropertyName) ?? ""
        print("dest[\(i)] \(name)")
        if name.uppercased().contains("APC") { return ep }
    }
    return nil
}

func findSource() -> MIDIEndpointRef? {
    for i in 0..<MIDIGetNumberOfSources() {
        let ep = MIDIGetSource(i)
        let name = prop(ep, kMIDIPropertyDisplayName) ?? prop(ep, kMIDIPropertyName) ?? ""
        print("source[\(i)] \(name)")
        if name.uppercased().contains("APC") { return ep }
    }
    return nil
}

func send(_ bytes: [UInt8], _ port: MIDIPortRef, _ dst: MIDIEndpointRef) {
    let capacity = MemoryLayout<MIDIPacketList>.size + bytes.count + 256
    let raw = UnsafeMutableRawPointer.allocate(byteCount: capacity, alignment: MemoryLayout<MIDIPacketList>.alignment)
    defer { raw.deallocate() }
    let packetList = raw.bindMemory(to: MIDIPacketList.self, capacity: 1)
    let packet = MIDIPacketListInit(packetList)
    _ = MIDIPacketListAdd(packetList, capacity, packet, 0, bytes.count, bytes)
    let status = MIDISend(port, dst, packetList)
    if status != noErr { print("MIDISend status", status, bytes) }
}

func clear(_ port: MIDIPortRef, _ dst: MIDIEndpointRef) {
    for n in 0...127 {
        send([0x80, UInt8(n), 127], port, dst)
        send([0x90, UInt8(n), 0], port, dst)
    }
}

func sweep(_ port: MIDIPortRef, _ dst: MIDIEndpointRef) {
    let vals: [UInt8] = [0, 1, 2, 3, 4, 5, 6, 127]
    clear(port, dst)
    for (i, v) in vals.enumerated() {
        let col = UInt8(i)
        send([0x90, col, v], port, dst)             // bottom grid row
        send([0x90, 56 + col, v], port, dst)        // top grid row
        send([0x90, 64 + col, v], port, dst)        // clip-stop row
        send([0x90, 82 + col, v], port, dst)        // RHS row
    }
    print("sent velocity sweep columns 0,1,2,3,4,5,6,127")
}

func shiftOnly(_ port: MIDIPortRef, _ dst: MIDIEndpointRef) {
    clear(port, dst)
    let vals: [UInt8] = [0, 1, 2, 3, 4, 5, 6, 127]
    for v in vals {
        print("shift note 98 velocity", v)
        send([0x90, 98, v], port, dst)
        Thread.sleep(forTimeInterval: 2.0)
    }
    send([0x80, 98, 127], port, dst)
    send([0x90, 98, 0], port, dst)
}

let mode = CommandLine.arguments.dropFirst().first ?? "sweep"
var client = MIDIClientRef()
var outPort = MIDIPortRef()
MIDIClientCreate("apc-mini-original-probe" as CFString, nil, nil, &client)
MIDIOutputPortCreate(client, "apc-probe-out" as CFString, &outPort)

guard let dst = findDest() else { print("No APC destination found"); exit(2) }

if mode == "sweep" { sweep(outPort, dst); exit(0) }
if mode == "shift" { shiftOnly(outPort, dst); exit(0) }

if mode == "echo" {
    guard let src = findSource() else { print("No APC source found"); exit(2) }
    let box = Box(); box.outPort = outPort; box.dest = dst
    var inPort = MIDIPortRef()
    MIDIInputPortCreateWithBlock(client, "apc-probe-in" as CFString, &inPort) { packetList, _ in
        let packets = packetList.pointee
        var packet = packets.packet
        for _ in 0..<packets.numPackets {
            let mirror = Mirror(reflecting: packet.data)
            let bytes = mirror.children.prefix(Int(packet.length)).compactMap { $0.value as? UInt8 }
            print("IN", bytes.map { String(format: "%02X", $0) }.joined(separator: " "))
            if bytes.count >= 3, bytes[0] & 0xF0 == 0x90, bytes[2] > 0 {
                send([0x90, bytes[1], 127], box.outPort, box.dest)
            }
            packet = MIDIPacketNext(&packet).pointee
        }
    }
    MIDIPortConnectSource(inPort, src, nil)
    print("echo mode for 20s: press APC controls")
    RunLoop.current.run(until: Date().addingTimeInterval(20))
    exit(0)
}

print("Unknown mode: \(mode). Use sweep, shift, or echo.")
exit(2)
