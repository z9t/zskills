---
name: ghidra-reverse-engineering
description: Use when installing Ghidra, importing native binaries, performing static reverse-engineering triage, or following up with light active runtime privacy tracing of macOS/iOS/Linux/Windows executables. Covers headless Ghidra workflows, native decompiler fixes, symbol/string extraction, active socket/open-file tracing, and security/privacy reporting.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [ghidra, reverse-engineering, static-analysis, macos, binaries, security]
    related_skills: [systematic-debugging, spike]
---

# Ghidra Reverse Engineering

## Overview

Use this skill for practical static analysis of native applications with Ghidra: installing Ghidra, preparing binaries, importing into a project, running headless analyzers, extracting symbol/string evidence, decompiling selected functions, and writing a grounded triage report.

The goal is a working Ghidra project plus evidence-backed findings, not a hand-wavy description. Treat the binary like a complex engine room: first identify architecture, signing, libraries, entitlements/capabilities, and resource files; then run Ghidra; then correlate Ghidra findings with platform-native metadata.

For macOS apps, static analysis should combine:

- `file`, `lipo`, `otool`, `codesign`, and `plutil` for platform metadata.
- Ghidra headless import/analysis for disassembly, symbol recovery, and decompilation.
- Custom post-scripts for strings, imports, framework/API indicators, and keyword-targeted decompile excerpts.
- A final report that separates proven static evidence from runtime hypotheses.

Session-specific details and a macOS Voice Type case study live in `references/macos-ghidra-voice-type.md`. For follow-up runtime privacy checks, use `references/macos-active-app-tracing.md`.

## When to Use

Use this when the user asks to:

- Install or use Ghidra for binary analysis.
- Reverse-engineer a macOS `.app`, Mach-O binary, iOS binary, ELF, PE, firmware blob, or native library.
- Audit an app for privacy/security behavior using static evidence.
- Extract indicators: linked libraries, entitlements, strings, URLs, API names, hotkeys, pasteboard access, network endpoints, model downloads, hardcoded secrets.
- Produce a Ghidra project and report backed by real tool output.
- Follow a static privacy/security pass with a light active trace of process sockets, open files, resource use, and unified logs.

Do not use this for:

- Source-code review of a normal repo; use code-review/debugging skills instead.
- Malware execution or dynamic sandboxing unless explicitly requested and safe tooling is available.
- Exploit development or bypassing protections. Keep the work defensive and analytical.

## Workflow

### 1. Establish target and scope

Before installing or importing, identify the exact binary and what architecture to analyze.

For macOS apps:

```bash
APP='/Applications/Some App.app'
BIN="$APP/Contents/MacOS/$(/usr/libexec/PlistBuddy -c 'Print CFBundleExecutable' "$APP/Contents/Info.plist")"
file "$BIN"
stat -f 'size=%z bytes modified=%Sm' "$BIN"
shasum -a 256 "$BIN"
codesign -dv --verbose=4 "$APP" 2>&1 || true
codesign -d --entitlements :- "$APP" 2>/dev/null | plutil -p - || true
plutil -p "$APP/Contents/Info.plist" | sed -n '1,140p'
otool -L "$BIN" | sed -n '1,160p'
```

Record:

- Bundle ID, version, team ID, signing authority.
- Universal/slice architectures.
- Hashes of both the original binary and any thinned copy.
- Entitlements and Info.plist privacy/capability keys.
- Linked frameworks and embedded frameworks.

### 2. Install Ghidra and Java

Ghidra requires a suitable JDK. Use a pinned LTS JDK unless the release notes say otherwise.

On macOS with Homebrew:

```bash
brew install openjdk@21
JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home
"$JAVA_HOME/bin/java" -version
```

Download the official release asset from NSA GitHub, verify the release name, and extract to a user-controlled directory such as `~/Applications` rather than modifying `/Applications` unnecessarily.

```bash
mkdir -p ~/Applications ~/Downloads
cd ~/Downloads
curl -L --fail -o ghidra_VERSION_PUBLIC_DATE.zip RELEASE_URL
unzip -q ghidra_VERSION_PUBLIC_DATE.zip -d ~/Applications
chmod +x ~/Applications/ghidra_VERSION_PUBLIC/support/analyzeHeadless
JAVA_HOME="$JAVA_HOME" ~/Applications/ghidra_VERSION_PUBLIC/support/analyzeHeadless 2>&1 | head -n 20
```

### 3. Fix missing native decompiler components when needed

Some Ghidra release zips may not contain the native decompiler for the host platform/architecture. If headless analysis logs contain:

```text
os/mac_arm_64/decompile does not exist
Could not find decompiler executable
```

then Ghidra can still import/analyze partially, but decompiler-dependent analyzers and script decompilation will fail. The durable fix is to build native components from the matching Ghidra source tag and install them into the distribution.

Pattern:

```bash
brew install gradle
mkdir -p ~/src
git clone --depth 1 --branch Ghidra_XX.Y_build https://github.com/NationalSecurityAgency/ghidra.git ~/src/ghidra
cd ~/src/ghidra
JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home \
  gradle -I gradle/support/fetchDependencies.gradle buildNatives

install -d ~/Applications/ghidra_XX.Y_PUBLIC/Ghidra/Features/Decompiler/os/mac_arm_64
install -m 755 Ghidra/Features/Decompiler/build/os/mac_arm_64/decompile \
  ~/Applications/ghidra_XX.Y_PUBLIC/Ghidra/Features/Decompiler/os/mac_arm_64/decompile
install -m 755 Ghidra/Features/Decompiler/build/os/mac_arm_64/sleigh \
  ~/Applications/ghidra_XX.Y_PUBLIC/Ghidra/Features/Decompiler/os/mac_arm_64/sleigh
file ~/Applications/ghidra_XX.Y_PUBLIC/Ghidra/Features/Decompiler/os/mac_arm_64/decompile
```

Generalize the `os/<platform>` path for Linux/Windows or Intel macOS as needed. Use the matching release tag to avoid ABI/API mismatches.

### 4. Prepare binary for import

For universal Mach-O binaries, thin to the native/currently relevant architecture so Ghidra imports the intended slice cleanly.

```bash
WORK=~/ghidra_projects/app_analysis
mkdir -p "$WORK"
lipo "$BIN" -thin arm64 -output "$WORK/App_arm64"
file "$WORK/App_arm64"
shasum -a 256 "$WORK/App_arm64"
```

If analyzing both x86_64 and arm64 matters, create separate imports/projects or clearly separate program names.

### 5. Run headless Ghidra analysis

Use headless mode for repeatability and real logs.

```bash
JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home \
~/Applications/ghidra_VERSION_PUBLIC/support/analyzeHeadless "$WORK" AppProject \
  -import "$WORK/App_arm64" \
  -overwrite \
  -scriptPath "$WORK/scripts" \
  -postScript SummaryScript.java "$WORK/ghidra_summary.txt" \
  -log "$WORK/analyze.log" \
  -scriptlog "$WORK/script.log"
```

If the user or safety layer blocks destructive deletion/reimport, do not fight it. Process the existing project instead:

```bash
JAVA_HOME="$JAVA_HOME" ~/Applications/ghidra_VERSION_PUBLIC/support/analyzeHeadless "$WORK" AppProject \
  -process App_arm64 \
  -scriptPath "$WORK/scripts" \
  -postScript SummaryScript.java "$WORK/ghidra_summary_after_native.txt" \
  -postScript DecompileKeywords.java "$WORK/decompile_keywords.txt" \
  -log "$WORK/process.log" \
  -scriptlog "$WORK/process_script.log"
```

Do not pass `/ProgramName` to `-process`; use the project program name without a leading slash.

### 6. Extract useful static evidence

A good post-script should output:

- Program name, executable path, language/compiler, image base.
- Function counts and thunk counts.
- Keyword-matched function names and addresses.
- External/library symbols grouped by framework/API keyword.
- Defined strings grouped by keyword.
- Memory blocks and permissions.

For privacy/security triage, include keyword groups like:

```text
http, https, api, token, secret, Authorization, Bearer,
openai, anthropic, openrouter, whisper, speech, microphone, audio,
pasteboard, clipboard, accessibility, AX, CGEvent, NSEvent,
keyboard, hotkey, screen, camera, network, analytics, sentry, firebase
```

Then write a second script to decompile only keyword-matched functions. Avoid decompiling everything into the context window; generate a file and summarize the high-signal excerpts.

### 7. Correlate with platform-native evidence

Ghidra is one gauge on the panel; platform metadata is another. For macOS, correlate Ghidra findings with:

- `otool -L` linked libraries.
- `codesign` entitlements and signing chain.
- `Info.plist` privacy usage descriptions and bundle metadata.
- Embedded frameworks/resources under `Contents/Frameworks` and `Contents/Resources`.
- Scripts or helpers bundled in resources.

If Ghidra shows `CGEventPost` and strings show `pasteboardRestoreAfterKeyboardPasteSec`, state exactly that the app contains keyboard/paste automation primitives. Do not overstate it as malicious without dynamic proof.

### 8. Optional active app trace after static privacy triage

When the user asks whether the app is actively calling out, run a short runtime trace and ask/encourage the user to trigger the behavior of interest during the window: start dictation, stop/paste, run LLM rewrite, download a model, etc.

For macOS, use the recipe in `references/macos-active-app-tracing.md`. Critical pitfall: when checking process-owned sockets with `lsof`, use `-a` to AND the PID and network filters:

```bash
lsof -nP -a -p "$PID" -iTCP -iUDP
```

Do **not** use `lsof -p "$PID" -iTCP -iUDP` for attribution; it can list network sockets from unrelated processes and create false positives. Report corrected output conservatively: "no active sockets observed during this trace window" is valid; "the app never uses the network" is not.

Also capture:

- `ps` polling for CPU/RSS/state.
- `lsof -p "$PID"` filtered for containers, frameworks, model/audio/cache files.
- `log show --predicate 'process == "App Name"' --last Ns` for app logs.
- A concise report with the trace directory and the exact trigger conditions.

## Reporting Standards

The final report should have these sections:

1. Scope and file paths.
2. Installation/project artifacts.
3. Binary identity and hashes.
4. Ghidra import/analyzer result.
5. High-level findings with evidence bullets.
6. Security/privacy notes: what is proven, what is only plausible, what requires runtime confirmation.
7. Recommended next steps.

Use precise language:

- Say "imports include `CGEventPost`" not "the app keylogs".
- Say "network-capable provider endpoints are present" not "the app exfiltrates data".
- Say "no obvious hardcoded API key in searched strings" not "there are no secrets".
- Say "static analysis cannot prove runtime behavior" where appropriate.

Always leave the user with artifact paths they can open directly.

## Common Pitfalls

1. **Stopping after install.** The deliverable is a working project and analysis output. Run headless import, save the project, and write a report.

2. **Ignoring missing native decompiler binaries.** If `decompile` is missing for the host platform, build native components from the matching source tag and install them into `Ghidra/Features/Decompiler/os/<platform>/`.

3. **Analyzing the wrong architecture.** Universal Mach-O imports can surprise you. Use `lipo -thin` and hash the thinned slice.

4. **Confusing Info.plist keys with signed entitlements.** Info.plist may contain sandbox/privacy-looking keys, but the actual signed entitlements are from `codesign -d --entitlements :-`.

5. **Treating strings as behavior.** Strings and imports are evidence of capability/configuration, not proof that a path executes. Label runtime hypotheses.

6. **Flooding the response with decompile output.** Save decompiler excerpts to a file. Summarize evidence in the response.

7. **Fighting safety prompts.** If deletion/reimport is denied, process the existing Ghidra project instead of retrying the destructive command.

8. **Misattributing macOS network sockets.** `lsof -p PID -iTCP -iUDP` can OR filters and show sockets from other processes. Use `lsof -nP -a -p PID -iTCP -iUDP` for process-owned sockets.

9. **Overclaiming from an idle active trace.** No sockets during an idle 45–90 second window means no active sockets observed in that window; it does not prove the app never makes network calls. Rerun while triggering the specific behavior.

10. **Losing logs.** Always write `-log` and `-scriptlog` files so warnings and analysis success are verifiable.

## Verification Checklist

- [ ] Ghidra launches or `analyzeHeadless` prints usage under the intended Java runtime.
- [ ] Target binary path, architecture, size, and SHA-256 are recorded.
- [ ] Ghidra project exists and contains the imported program.
- [ ] Headless analysis completed with saved project output.
- [ ] Native decompiler is present and keyword decompile excerpts were generated when needed.
- [ ] Findings are backed by Ghidra output, platform metadata, or resource file contents.
- [ ] Report distinguishes static evidence from runtime behavior.
- [ ] If active tracing was requested, network attribution used `lsof -a`, trigger conditions are stated, and absence of sockets is scoped to the trace window.
- [ ] Final response includes paths to project, logs, summary, decompile excerpts, and report.
