---
name: web-js-wasm-re
description: Use when reverse engineering JavaScript bundles, source maps, web clients, hostile/proprietary API flows, obfuscated browser malware, WASM modules, and protocol-first collectors from public or authorized targets.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [security, web, javascript, wasm, protocol-reverse-engineering]
    related_skills: [sec-dept-orchestrator, malware-triage-ioc-yara]
---

# Web, JavaScript, WASM, and Protocol Reverse Engineering

## Overview

The modern web client is a ruin with minified walls and source-map trapdoors. This skill recovers routes, API calls, auth/signing flows, feature flags, obfuscated JavaScript, and WASM behavior without pretending browser code is magic.

## When to Use

- JS bundle/source-map analysis, suspicious web malware, browser phishing kit JS, WASM module analysis, API/protocol RE from client code.
- User asks how a web app signs requests, computes tokens, calls APIs, or hides behavior.
- Use only against public or authorized targets. Do not bypass access controls.

## Workflow

1. Capture URLs, headers, app version/build IDs, script URLs, source maps if public, and hashes.
2. Beautify/minify safely and search for endpoints, auth headers, crypto, WebAssembly loading, eval/new Function, obfuscator patterns.
3. Map API call flow: UI event -> function -> request builder -> signer/auth -> transport.
4. For WASM: extract module, run `wasm2wat`/strings if available, identify imports/exports, memory usage, crypto/compression routines.
5. Reproduce protocol only with public/authorized endpoints and low-rate read-only calls unless scoped otherwise.
6. Report exact file offsets, function names/chunks, endpoints, and uncertainty.

## Command Palette

```bash
mkdir -p work/web
python3 - <<'PY'
import re, pathlib, sys
for p in pathlib.Path('work/web').glob('*.js'):
    s=p.read_text(errors='ignore')
    for m in sorted(set(re.findall(r'https?://[^\s"']+|/[A-Za-z0-9_./-]{3,}', s)))[:200]:
        print(p.name, m)
PY

# WASM when tools exist:
# wasm2wat module.wasm -o work/module.wat
# strings -a module.wasm | tee work/wasm.strings
```

Use browser devtools exports/HAR files when available; keep cookies/tokens out of reports unless explicitly scoped and redacted.

## Evidence Standard

- Keep original samples, captures, firmware, APKs, IPAs, memory dumps, and logs immutable. Work on copies.
- Record hashes, file sizes, tool versions, timestamps, and exact commands.
- Separate observed facts from hypotheses. Label confidence.
- Prefer read-only/static analysis first; run dynamic analysis only in a scoped lab.
- Do not retrieve stolen data, buy access, interact with criminal markets, or run unknown malware on host systems.
- Produce analyst notes that another agent can reproduce from paths and commands.



## Common Pitfalls

1. Treating minified variable names as semantic truth.
2. Missing public source maps.
3. Replaying authenticated requests without scope.
4. Ignoring build/chunk hashes, so evidence cannot be reproduced later.
5. Overlooking WASM imports/exports as the real API boundary.

## Verification Checklist

- [ ] Script/source-map/WASM URLs and hashes recorded.
- [ ] Endpoints and auth/signing flows traced with file/chunk locations.
- [ ] HAR/cookies/tokens redacted where needed.
- [ ] WASM imports/exports listed if present.
- [ ] Reproduction steps stay authorized/read-only.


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

