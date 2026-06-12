# Voice Type / Ghidra / active trace session notes

This reference captures durable technique from a macOS app reverse-engineering session, not a one-off task log.

## App-under-test pattern

A dictation/menu-bar utility may legitimately use capabilities that look sensitive in isolation:
- microphone/audio frameworks
- Accessibility permission checks
- global hotkeys
- CGEvent keyboard injection
- pasteboard manipulation and restore
- optional network LLM providers

When the user asks how such an app works, present these as normal pipeline components unless evidence suggests otherwise.

## Ghidra 12.1 on macOS arm64

Observed issue: the official release zip had only `Ghidra/Features/Decompiler/os/linux_x86_64/decompile`. Headless analysis on macOS arm64 logged:

```text
ERROR os/mac_arm_64/decompile does not exist (see GettingStarted.md, 'Building Native Components')
Could not find decompiler executable
```

Fix used:

```bash
git clone --depth 1 --branch Ghidra_12.1_build https://github.com/NationalSecurityAgency/ghidra.git /Users/max/src/ghidra
cd /Users/max/src/ghidra
JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home \
  gradle -I gradle/support/fetchDependencies.gradle buildNatives
install -d /Users/max/Applications/ghidra_12.1_PUBLIC/Ghidra/Features/Decompiler/os/mac_arm_64
install -m 755 Ghidra/Features/Decompiler/build/os/mac_arm_64/decompile \
  /Users/max/Applications/ghidra_12.1_PUBLIC/Ghidra/Features/Decompiler/os/mac_arm_64/decompile
install -m 755 Ghidra/Features/Decompiler/build/os/mac_arm_64/sleigh \
  /Users/max/Applications/ghidra_12.1_PUBLIC/Ghidra/Features/Decompiler/os/mac_arm_64/sleigh
```

This is a setup fix, not a general claim that Ghidra is broken.

## Runtime trace lsof correction

Initial mistake: using this command in a loop:

```bash
lsof -nP -p "$PID" -iTCP -iUDP
```

On macOS, that can OR filters and produce sockets from unrelated processes. Correct command:

```bash
lsof -nP -a -p "$PID" -iTCP -iUDP
```

Always rerun with `-a` if per-process network attribution matters.

## User interaction lesson

Before a runtime trace, explicitly state the duration and that the agent will monitor completion. The user should not be asked to relay a background process notification. Say: “I’m starting a 3-minute trace now; please exercise the app normally. I’ll check when it finishes.”

## Trace interpretation lesson

If the user did not trigger the app during the trace, call it an idle trace. It can still be useful for idle sockets/open resources, but it does not describe the normal-use pipeline. Ask for a rerun while the user performs the intended action.
