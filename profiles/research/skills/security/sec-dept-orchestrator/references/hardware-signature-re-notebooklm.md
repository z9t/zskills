# Hardware-Signature NotebookLM for Reverse Engineering

Use when Max asks for a NotebookLM based on his hardware signatures, Mac RE, firmware/low-level RE, or local profile-specific security research.

## Pattern

1. Check existing NotebookLM security notebooks first; report which Security profiles already have notebooks and which are missing.
2. Capture local hardware signatures with deterministic macOS probes:
   - `sw_vers`
   - `uname -a`
   - `sysctl -a` filtered to `hw.*`, CPU, kernel, arm64, Rosetta/hypervisor signals
   - `system_profiler SPHardwareDataType SPDisplaysDataType SPStorageDataType SPMemoryDataType SPUSBDataType`
   - `ioreg -p IODeviceTree -l`
   - `ioreg -rd1 -c IOPlatformExpertDevice`
   - `networksetup -listallhardwareports`
3. Create two local sources under `/Users/max/know/org/departments/security/...`:
   - raw capture for local reference
   - curated NotebookLM source for import
4. Redact before import:
   - serial numbers
   - UUIDs / UDIDs
   - MAC addresses
   - unique chip IDs
   - MLB / panel / cover-glass / controller unique IDs
   - storage volume UUIDs
5. Curate the imported source around RE-relevant facts:
   - model identifier / board / DeviceTree target
   - chip / CPU cores / performance-efficiency layout
   - page size / byte order / arm64 feature flags
   - PAC / MTE / BTI / Rosetta implications
   - firmware versions / boot path / DeviceTree signatures
   - DART/IOMMU, SEP, SMC, ANS, GPU, DCP, USB-C, WLAN, storage/network adapters
6. Add a short focus brief mapping the hardware profile to Security profiles:
   - `macsec`
   - `sec-re`
   - `sec-firmware`
   - `sec-forensics`
   - `sec-rf-netops`
7. Add external sources sparingly: Apple Platform Security, Apple developer Security / Endpoint Security, apple-oss xnu/dyld/objc4/Libc, Ghidra, Frida, Objective-See, jtool2, cctools/llvm-objdump.
8. Verify with a NotebookLM query. Ask for 5 bullets on RE-relevant hardware signatures and require direct Red Team skills / Blue Team skills wording if relevant.

## Style rule

Do not wrap this in generic safety prose. The useful output is hardware-grounded RE context and Red Team skills / Blue Team skills mapping.

## Good title

`SEC RE - Max Hardware Signatures`
