---
name: binary-diffing-re
description: Use when comparing binary versions, patched vs vulnerable releases, malware variants, firmware revisions, or functions across Ghidra Version Tracking, BinDiff, Diaphora, ghidriff, or Binary Ninja WARP-style workflows.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [security, reverse-engineering, binary-diffing, bindiff, ghidra]
    related_skills: [sec-dept-orchestrator, ghidra-malware-re]
---

# Binary Diffing and Version Tracking

## Overview

This fills the gap the dig uncovered: there was no strong standalone skill for BinDiff/Diaphora/ghidriff/WARP. Use it when the question is not “what does this binary do?” but “what changed, and why does that matter?”

## When to Use

- Patch diffing, vulnerable vs fixed binary, malware variant comparison, firmware revision comparison.
- Need to identify changed functions, imported symbols, strings, CFG differences, or likely vulnerability fixes.
- Use after each binary has basic metadata and architecture confirmed.

## Workflow

1. Hash and identify both binaries; confirm architecture/compiler/stripping level.
2. Normalize names where possible: symbols, debug info, imports, exports, demangled names.
3. Run available diff tool: Ghidra Version Tracking, BinDiff, Diaphora, ghidriff, Binary Ninja/WARP equivalents.
4. Prioritize unmatched or low-confidence changed functions near security-sensitive imports/strings.
5. For each changed function, compare pseudocode, disassembly, CFG shape, constants, calls, and boundary checks.
6. Report changes as evidence; avoid claiming CVE root cause without source or exploit validation.

## Command Palette

```bash
shasum -a 256 old.bin new.bin
file old.bin new.bin
strings -a old.bin > work/old.strings
strings -a new.bin > work/new.strings
diff -u work/old.strings work/new.strings | tee work/string-diff.patch

# Tool-specific examples depend on local installation:
# ghidriff old.bin new.bin -o report/ghidriff
# diaphora.py old.idb new.idb
# Ghidra Version Tracking via GUI/headless scripts
```

If only Ghidra is available, create projects for both binaries and use Version Tracking or export functions/strings/calls for a lightweight diff.

## Evidence Standard

- Keep original samples, captures, firmware, APKs, IPAs, memory dumps, and logs immutable. Work on copies.
- Record hashes, file sizes, tool versions, timestamps, and exact commands.
- Separate observed facts from hypotheses. Label confidence.
- Prefer read-only/static analysis first; run dynamic analysis only in a scoped lab.
- Do not retrieve stolen data, buy access, interact with criminal markets, or run unknown malware on host systems.
- Produce analyst notes that another agent can reproduce from paths and commands.



## Common Pitfalls

1. Comparing different architectures/build configs as if they were one patch.
2. Trusting auto-matched functions without checking confidence.
3. Ignoring string/import changes because CFG diff looks small.
4. Claiming exploitability from a patch diff alone.
5. Losing old/new address mapping in notes.

## Verification Checklist

- [ ] Both binaries hashed and identified.
- [ ] Diff tool/version recorded.
- [ ] Changed functions ranked by relevance/confidence.
- [ ] Old/new addresses and evidence captured.
- [ ] Claims stop at what the diff proves.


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

