---
name: frida-dynamic-instrumentation
description: Use when writing or reviewing Frida scripts for authorized Android, iOS, native, desktop, Gadget, tracing, TLS-pinning investigation, and dynamic confirmation of reverse-engineering hypotheses.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [security, frida, dynamic-analysis, instrumentation]
    related_skills: [android-malware-re, ios-frida-re, ghidra-malware-re]
---

# Frida Dynamic Instrumentation

## Overview

Frida is the torch in the buried chamber: powerful, but it lights only what you point it at. Use it to verify specific hypotheses from static analysis, trace arguments/returns, inspect runtime-decoded data, and avoid sprawling magic bypass scripts.

## When to Use

- Need runtime values: decrypted strings, API requests, crypto keys in memory, function arguments, return values.
- Android Java/Kotlin hooks, iOS ObjC/Swift hooks, native Interceptor hooks, Stalker/tracing.
- TLS pinning investigation in authorized apps/labs.
- Do not use as first resort when static analysis can answer the question.

## Workflow

1. Write the hypothesis and target symbol/class/method/address before scripting.
2. Choose attach vs spawn and device/process scope.
3. Start with passive logging hooks. Add mutation only if the report requires behavior confirmation.
4. Keep scripts small, named, versioned, and tied to one question.
5. Log timestamps, PID/process, Frida version, app version, and device/emulator state.
6. After dynamic observation, update static notes with the exact runtime evidence.

## Command Palette

```javascript
// Native export trace skeleton
const mod = Process.enumerateModules()[0].name;
const addr = Module.findExportByName(mod, 'target_function');
if (addr) {
  Interceptor.attach(addr, {
    onEnter(args) { console.log('enter target', args[0], args[1]); },
    onLeave(retval) { console.log('leave target', retval); }
  });
}
```

```bash
frida-ps -Uai
frida -U -f com.example.app -l trace.js --no-pause
frida -U -n ProcessName -l trace.js
```

Android Java hooks should use `Java.perform`; iOS ObjC hooks should check `ObjC.available` and selector names; native hooks should verify module base and pointer validity.

## Evidence Standard

- Keep original samples, captures, firmware, APKs, IPAs, memory dumps, and logs immutable. Work on copies.
- Record hashes, file sizes, tool versions, timestamps, and exact commands.
- Separate observed facts from hypotheses. Label confidence.
- Prefer read-only/static analysis first; run dynamic analysis only in a scoped lab.
- Do not retrieve stolen data, buy access, interact with criminal markets, or run unknown malware on host systems.
- Produce analyst notes that another agent can reproduce from paths and commands.



## Common Pitfalls

1. Hooking everything and producing logs no one can interpret.
2. Mutating behavior before passive observation.
3. Forgetting overloaded Java methods, class loaders, or Kotlin synthetic names.
4. Assuming Swift symbols are stable across builds.
5. Reusing public bypass scripts without explaining what each hook proves.

## Verification Checklist

- [ ] Hypothesis/target is written before script.
- [ ] Script is small and saved with case notes.
- [ ] Frida/app/device versions recorded.
- [ ] Logs prove or disprove a specific question.
- [ ] Static report was updated with dynamic evidence.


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

