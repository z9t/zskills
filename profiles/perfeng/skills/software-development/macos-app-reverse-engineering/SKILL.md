---
name: macos-app-reverse-engineering
version: 1.0.0
description: Reverse engineer and trace macOS apps using Ghidra/static analysis plus active runtime observation.
triggers:
  - analyze a macOS app binary
  - install Ghidra and inspect an app
  - trace how a macOS app works during normal use
  - inspect Mach-O, entitlements, linked frameworks, runtime sockets, open files, or app containers
---

# macOS App Reverse Engineering

Use this skill when the user asks how a macOS app works, wants Ghidra analysis of an app, or wants an active trace during normal app use.

## User framing preference

First clarify or infer the goal: understanding normal operation is different from hunting for improper behavior. If the user has not expressed suspicion, avoid framing the analysis as malware/exfiltration-first. Report suspicious findings if found, but organize the work around the normal pipeline: inputs, processing, persistence, outputs, helper processes, permissions, and network behavior.

## Static analysis workflow

1. Identify the app and executable:
   - `file /Applications/App.app/Contents/MacOS/<binary>`
   - `stat`, `shasum -a 256`
   - `codesign -dv --verbose=4 /Applications/App.app`
   - `codesign -d --entitlements :- /Applications/App.app`
   - `plutil -p /Applications/App.app/Contents/Info.plist`
   - `otool -L /Applications/App.app/Contents/MacOS/<binary>`

2. For universal Mach-O binaries, thin the native slice before Ghidra import:
   - `lipo <binary> -thin arm64 -output <workdir>/<name>_arm64`

3. Import with Ghidra headless and run analysis. Capture:
   - loader/language/compiler
   - function counts
   - imported frameworks and symbols
   - interesting strings
   - decompiler excerpts for keyword-matched functions

4. For Swift/macOS binaries, expect partial decompiler quality. Use symbol names, Objective-C selectors, strings, entitlements, linked frameworks, and open resources as primary evidence. Treat decompiled C as supporting evidence, not ground truth.

## Ghidra macOS native component pitfall

Official Ghidra release zips may lack macOS native decompiler binaries for the current host. If headless analysis logs `os/mac_arm_64/decompile does not exist`, clone the matching NSA Ghidra source tag and build native components, then install the built `decompile` and `sleigh` into the distribution:

- clone matching source tag/branch
- install JDK and Gradle if needed
- run `gradle -I gradle/support/fetchDependencies.gradle buildNatives`
- copy `Ghidra/Features/Decompiler/build/os/mac_arm_64/decompile` and `sleigh` into `<ghidra>/Ghidra/Features/Decompiler/os/mac_arm_64/`

Do not record this as a permanent tool limitation; it is an install/setup fix.

## Active runtime trace workflow

Before starting the trace, tell the user:
- trace duration
- exactly when to exercise the app
- what normal actions to perform
- that you will check/report completion proactively

Do not ask the user to watch for or relay a background process completion notice. If the process is backgrounded, poll/wait yourself and report when done.

For a normal-use app trace, collect:
- process metadata and CPU/RSS polling
- corrected network sockets
- open files/resources
- unified logs for the app process
- app container and group container paths
- child/helper processes if relevant

Critical `lsof` pitfall: use `-a` when combining PID and network filters. Without `-a`, macOS `lsof` ORs the filters and can list network sockets for many unrelated processes.

Correct network command:

```bash
lsof -nP -a -p "$PID" -iTCP -iUDP
```

Incorrect for per-process network attribution:

```bash
lsof -nP -p "$PID" -iTCP -iUDP
```

## Interpreting results

Separate three evidence levels:
1. Static capability: linked frameworks, imports, strings, entitlements.
2. Idle runtime state: loaded frameworks, open files, no/yes idle sockets.
3. Exercised behavior: sockets/files/logs observed while the user performed the action.

Do not overclaim from idle traces. A clean idle trace means no observed idle socket/activity in that window; it does not prove the app never makes network calls.

## Transcript/history extraction workflow

When the user asks where prior dictations/transcripts are kept, inspect the app container storage in addition to static Ghidra evidence:

1. Resolve bundle ID and real sandbox container under `/Users/<user>/Library/Containers/<bundle-id>`; beware agent/profile `$HOME` overrides when constructing paths.
2. If the app is running, use `lsof -nP -p "$PID"` to reveal the actual container cwd/open files.
3. Search the container for plist, SQLite, JSON, audio, and history/transcript-like files.
4. Inspect sandboxed UserDefaults plists for keys such as `transcriptHistory`, `recent...`, counters, and JSON blobs stored as plist bytes.
5. If a JSON history key is found, export it read-only to JSON/CSV/Markdown; convert Apple epoch timestamps when present.
6. Compare full retained entries against aggregate counters so the report distinguishes “recent rolling history found” from “all historical transcripts recoverable.”

Reusable helper: `scripts/extract_userdefaults_json_key.py` extracts a JSON array from a plist key into JSON/CSV/Markdown. Session notes: `references/macos-dictation-transcript-storage.md`.

## References

- `references/voice-type-ghidra-runtime-trace.md` records a concrete macOS dictation-app/Ghidra/runtime-trace session with the Ghidra macOS native decompiler fix, corrected `lsof -a` network tracing pattern, and user-interaction lessons.
- `references/dictation-app-product-guidance.md` records how to turn a macOS dictation app analysis into product/architecture guidance for building a similar local-first menu bar speech-to-text app.
- `references/macos-dictation-transcript-storage.md` records the durable UserDefaults/plist transcript-history extraction pattern for sandboxed macOS dictation apps.

## Follow-on product guidance

If the user asks for recommendations after a Ghidra/runtime analysis, produce grounded follow-on artifacts rather than mixing everything into one dump:
- findings report: evidence and limitations
- recommendations report: MVP scope, architecture, sequencing, and tradeoffs
- practical tips/data guide: Swift models, state, permissions, privacy labels, diagnostics, and test probes

For macOS dictation apps, prefer the minimal first conduit: `MenuBarExtra`, explicit observable surface states, Apple local Speech first, paste/copy insertion first, visible microphone/speech/accessibility permission state, and diagnostics that avoid retaining transcript text by default.

## Report format

Provide concise paths to artifacts, then summarize:
- app identity and hashes
- static architecture/pipeline
- runtime observations
- limitations of the trace window
- suspicious findings, if any
- recommended next trace/action

Keep terminal-facing output simple and direct.