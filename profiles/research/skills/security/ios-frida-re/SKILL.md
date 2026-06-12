---
name: ios-frida-re
description: Use when reverse engineering iOS IPA/.app/Mach-O/.dylib/.framework artifacts, Objective-C/Swift surfaces, entitlements, URLSession/Alamofire clients, and authorized Frida-based dynamic analysis.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [security, ios, frida, macho, mobile]
    related_skills: [sec-dept-orchestrator, frida-dynamic-instrumentation, ghidra-malware-re]
---

# iOS / Mach-O Reverse Engineering

## Overview

Static-first iOS and Mach-O analysis with a clean handoff to Frida. The grail is a reproducible map of bundles, entitlements, classes, Swift/ObjC surfaces, network paths, and native functions — not a bag of jailbreak incantations.

## When to Use

- IPA, `.app`, Mach-O binary, `.dylib`, `.framework`, entitlements, URLSession/Alamofire/Moya network flow.
- User asks about iOS app behavior, strings/classes/selectors, Swift/ObjC method surfaces, or dynamic instrumentation.
- Use only on apps/devices the user is authorized to analyze.

## Workflow

1. Hash and unpack IPA; preserve original.
2. Extract Info.plist, entitlements, embedded frameworks, URL schemes, ATS settings, keychain groups.
3. Use `file`, `otool`, `nm`, `strings`, `jtool2`/`ipsw`/`class-dump` when available.
4. Search for URLSession/Alamofire/Moya/WebView/crypto/keychain references.
5. For Swift, expect mangled symbols and optimized generic noise; demangle where tools exist.
6. For dynamic work, write a Frida question first: what method/function/value must be observed or altered?
7. Keep Frida scripts minimal and log-only unless there is a scoped reason to modify behavior.

## Command Palette

```bash
mkdir -p work/ipa
unzip -q app.ipa -d work/ipa
find work/ipa -maxdepth 4 -type f \( -name 'Info.plist' -o -name '*.dylib' -o -perm +111 \) -print
/usr/bin/plutil -p work/ipa/Payload/*.app/Info.plist 2>/dev/null
find work/ipa/Payload -type f -maxdepth 4 -print0 | xargs -0 file | tee work/file-types.txt
strings -a work/ipa/Payload/*.app/* 2>/dev/null | tee work/strings.txt
```

For Ghidra, import the main Mach-O or relevant framework binary and use `ghidra-malware-re` for function-level work.

## Evidence Standard

- Keep original samples, captures, firmware, APKs, IPAs, memory dumps, and logs immutable. Work on copies.
- Record hashes, file sizes, tool versions, timestamps, and exact commands.
- Separate observed facts from hypotheses. Label confidence.
- Prefer read-only/static analysis first; run dynamic analysis only in a scoped lab.
- Do not retrieve stolen data, buy access, interact with criminal markets, or run unknown malware on host systems.
- Produce analyst notes that another agent can reproduce from paths and commands.



## Common Pitfalls

1. Confusing encrypted App Store binaries with analyzable decrypted Mach-O.
2. Treating class/selector names as proof of behavior without call context.
3. Ignoring entitlements and app groups.
4. Using broad Frida bypass scripts when a small observation hook would answer the question.
5. Forgetting arm64e/PAC/Swift optimization can obscure clean call paths.

## Verification Checklist

- [ ] IPA/app hash and bundle metadata recorded.
- [ ] Entitlements/Info.plist/framework list captured.
- [ ] Network/storage/security-relevant classes traced.
- [ ] Frida plan is question-driven and authorized.
- [ ] Static findings and dynamic observations are separated.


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

