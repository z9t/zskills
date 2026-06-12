---
name: firmware-uefi-re
description: Use when analyzing firmware images, embedded Linux dumps, UEFI/bootkit artifacts, PLC/OT firmware, binwalk extractions, Ghidra raw imports, QEMU emulation candidates, and firmware malware/backdoor evidence.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [security, firmware, uefi, iot, plc, reverse-engineering]
    related_skills: [sec-dept-orchestrator, ghidra-malware-re, malware-triage-ioc-yara]
---

# Firmware, UEFI, and PLC Reverse Engineering

## Overview

Firmware is a dig site with layers: containers, filesystems, bootloaders, kernels, drivers, configs, certificates, scripts, and raw blobs. Excavate in order. Do not throw the idol into Ghidra before you know which temple wall it came from.

## When to Use

- Router/IoT/embedded firmware, UEFI images, BIOS dumps, PLC/OT firmware, bootkit persistence analysis.
- User asks for binwalk extraction, filesystem triage, firmware malware/backdoor hunt, hardcoded secrets, init scripts, web admin endpoints.
- Use `ghidra-malware-re` for native binaries extracted from firmware.

## Workflow

1. Hash the firmware and identify container/compression/filesystem layers.
2. Extract with binwalk/7z/unsquashfs where available; record failures.
3. Build an inventory: filesystems, init scripts, services, binaries, certificates, keys, web roots, configs, package manifests.
4. Search for credentials, endpoints, update mechanisms, debug services, telnet/ssh/dropbear, suspicious cron/init persistence.
5. Identify architecture for native binaries and import selected targets into Ghidra.
6. For UEFI: use UEFITool/chipsec-style checks when available; preserve volume/module hierarchy.
7. For dynamic emulation, define what QEMU should prove before attempting it.

## Command Palette

```bash
shasum -a 256 firmware.bin
file firmware.bin
binwalk firmware.bin | tee work/binwalk.txt
binwalk -eM firmware.bin -C work/extracted
find work/extracted -maxdepth 4 -type f | tee work/file-list.txt
find work/extracted -type f -maxdepth 6 -print0 | xargs -0 file | tee work/file-types.txt
grep -RInE 'password|passwd|dropbear|telnet|ssh|token|private key|BEGIN .* KEY|update|firmware' work/extracted 2>/dev/null | tee work/high-signal-grep.txt
```

If binwalk is missing, use `file`, `strings`, `xxd`, `7z l`, and archive tools as fallback.

## Evidence Standard

- Keep original samples, captures, firmware, APKs, IPAs, memory dumps, and logs immutable. Work on copies.
- Record hashes, file sizes, tool versions, timestamps, and exact commands.
- Separate observed facts from hypotheses. Label confidence.
- Prefer static analysis first; write the dynamic-analysis question before running anything.
- Keep outputs framed as Red Team skills and Blue Team skills: extraction, inventory, triage, emulation targets, detections, hardening notes, and evidence trails.
- Produce analyst notes that another agent can reproduce from paths and commands.



## Common Pitfalls

1. Treating binwalk output as complete; firmware often needs manual carving.
2. Destroying directory provenance during recursive extraction.
3. Missing init scripts and update paths while obsessing over one binary.
4. Importing raw blobs into Ghidra with wrong architecture/base address.
5. Running firmware services on the host network.

## Verification Checklist

- [ ] Original firmware hash captured.
- [ ] Extraction tree and file inventory saved.
- [ ] Architecture/endian/base assumptions recorded.
- [ ] Interesting configs/scripts/binaries listed.
- [ ] UEFI/PLC/OT caveats and unknowns called out.


## Source Notes

Built from this expedition's public-source inventory, especially:
- mukul975/Anthropic-Cybersecurity-Skills: https://github.com/mukul975/Anthropic-Cybersecurity-Skills
- Trail of Bits curated Ghidra headless skill: https://github.com/trailofbits/skills-curated
- mitsuhiko Ghidra skill: https://github.com/mitsuhiko/agent-stuff/tree/main/skills/ghidra
- ReVa / reverse-engineering-assistant: https://github.com/cyberkaida/reverse-engineering-assistant
- Cellebrite Ghidra RPC: https://github.com/cellebrite-labs/ghidra-rpc
- P4nda0s reverse skills: https://github.com/P4nda0s/reverse-skills
- Android RE skill: https://github.com/SimoneAvogadro/android-reverse-engineering-skill
- CTF reverse skill corpus: https://github.com/ljagiello/ctf-skills

Use these as quarries, not commandments. Verify commands locally before running them against evidence.

