# macOS Ghidra case study: Voice Type app

This reference captures reusable details from a session that installed Ghidra and statically analyzed `/Applications/Voice Type.app` on Apple Silicon macOS.

## Situation

Target:

```text
/Applications/Voice Type.app/Contents/MacOS/Voice Type
```

The executable was a Mach-O universal binary with `x86_64` and `arm64` slices. The arm64 slice was thinned before Ghidra import.

Useful initial commands:

```bash
APP='/Applications/Voice Type.app'
BIN="$APP/Contents/MacOS/Voice Type"
file "$BIN"
stat -f 'size=%z bytes modified=%Sm' "$BIN"
shasum -a 256 "$BIN"
codesign -dv --verbose=4 "$APP" 2>&1 || true
codesign -d --entitlements :- "$APP" 2>/dev/null | plutil -p - || true
plutil -p "$APP/Contents/Info.plist" | head -n 120
otool -L "$BIN" | sed -n '1,160p'
```

## Install notes

Installed OpenJDK 21:

```bash
brew install openjdk@21
JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home
```

Downloaded official NSA release asset:

```text
https://github.com/NationalSecurityAgency/ghidra/releases/download/Ghidra_12.1_build/ghidra_12.1_PUBLIC_20260513.zip
```

Installed under:

```text
/Users/max/Applications/ghidra_12.1_PUBLIC
```

## macOS ARM native decompiler workaround

The official release zip on this machine had only:

```text
Ghidra/Features/Decompiler/os/linux_x86_64/decompile
```

Headless analysis initially logged:

```text
os/mac_arm_64/decompile does not exist
Could not find decompiler executable
```

The fix was to clone the matching source tag and build native components:

```bash
brew install gradle
mkdir -p /Users/max/src
git clone --depth 1 --branch Ghidra_12.1_build https://github.com/NationalSecurityAgency/ghidra.git /Users/max/src/ghidra
cd /Users/max/src/ghidra
JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home \
  gradle -I gradle/support/fetchDependencies.gradle buildNatives

install -d /Users/max/Applications/ghidra_12.1_PUBLIC/Ghidra/Features/Decompiler/os/mac_arm_64
install -m 755 /Users/max/src/ghidra/Ghidra/Features/Decompiler/build/os/mac_arm_64/decompile \
  /Users/max/Applications/ghidra_12.1_PUBLIC/Ghidra/Features/Decompiler/os/mac_arm_64/decompile
install -m 755 /Users/max/src/ghidra/Ghidra/Features/Decompiler/build/os/mac_arm_64/sleigh \
  /Users/max/Applications/ghidra_12.1_PUBLIC/Ghidra/Features/Decompiler/os/mac_arm_64/sleigh
```

After this, decompiler-dependent headless processing and targeted decompile scripts worked.

## Import and processing pattern

Thin the binary:

```bash
WORK=/Users/max/ghidra_projects/voice_type_analysis
THIN="$WORK/VoiceType_arm64"
mkdir -p "$WORK"
lipo "/Applications/Voice Type.app/Contents/MacOS/Voice Type" -thin arm64 -output "$THIN"
file "$THIN"
shasum -a 256 "$THIN"
```

Initial import:

```bash
JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home \
/Users/max/Applications/ghidra_12.1_PUBLIC/support/analyzeHeadless "$WORK" VoiceTypeProject \
  -import "$THIN" \
  -overwrite \
  -scriptPath /Users/max/ghidra_scripts \
  -postScript VoiceTypeSummary.java "$WORK/ghidra_summary.txt" \
  -log "$WORK/analyze.log" \
  -scriptlog "$WORK/script.log"
```

If destructive reimport/deletion is blocked or undesirable, process the existing project:

```bash
JAVA_HOME=/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home \
/Users/max/Applications/ghidra_12.1_PUBLIC/support/analyzeHeadless "$WORK" VoiceTypeProject \
  -process VoiceType_arm64 \
  -scriptPath /Users/max/ghidra_scripts \
  -postScript VoiceTypeSummary.java "$WORK/ghidra_summary_after_native.txt" \
  -postScript VoiceTypeDecompileKeywords.java "$WORK/decompile_keywords.txt" \
  -log "$WORK/process_with_decompiler.log" \
  -scriptlog "$WORK/script_with_decompiler.log"
```

Important: `-process VoiceType_arm64` succeeded; `-process /VoiceType_arm64` failed with `invalid filename specified`.

## Useful Ghidra post-script behavior

A summary script should gather:

- Program name, executable path, language/compiler, image base.
- Function counts and thunks.
- Interesting function names by keyword.
- External/library symbols grouped by framework-ish keyword.
- Defined strings grouped by keyword.
- Memory blocks.

A decompile script should:

- Open a `DecompInterface`.
- Match function names by keywords such as `transcribe`, `WhisperState`, `URLRequest`, `CGEvent`, `RegisterEventHotKey`, `SpeechAnalyzer`, `SpeechTranscriber`, `AudioQueue`, `AccessibilityPermission`, `paste`, `screen`, `keyboard`, `Authorization`.
- Cap output per function and overall function count.
- Write to a file instead of flooding the chat context.

## Findings pattern from Voice Type

Static evidence found:

- Local dictation stack: bundled `whisper.framework`, whisper.cpp imports, HuggingFace model URLs for ggml whisper models.
- Apple Speech APIs: `Speech.framework`, `SpeechTranscriber`, `SpeechAnalyzer`, `SFSpeechRecognizer` authorization flows.
- Keyboard/paste automation primitives: `CGEventCreateKeyboardEvent`, `CGEventPost`, `CGEventTapCreate`, `CGEventTapEnable`, `RegisterEventHotKey`, `NSPasteboard` references, pasteboard restore timing strings.
- Accessibility/screen permission flows: `AXIsProcessTrusted`, `AXIsProcessTrustedWithOptions`, `CGPreflightScreenCaptureAccess`, strings guiding the user to Accessibility settings.
- Network-capable LLM provider support: strings for OpenAI, Anthropic, OpenRouter, Perplexity, Mistral, Groq, DeepSeek, Cohere, Cerebras, xAI, Gemini-compatible endpoint, Azure OpenAI, DashScope, and Ollama localhost.
- Bundled MediaRemote helper: `MediaRemoteAdapter.framework` and a Perl DynaLoader script exposing media commands.

Reporting language used:

- "Imports include `CGEventPost`" rather than "the app keylogs".
- "Network-capable LLM rewrite/provider code is present" rather than "the app exfiltrates data".
- "No obvious hardcoded provider API key in extracted keyword hits" rather than "there are no secrets".

## Artifacts produced in that session

```text
/Users/max/ghidra_projects/voice_type_analysis/VoiceTypeProject.gpr
/Users/max/ghidra_projects/voice_type_analysis/ghidra_summary_after_native.txt
/Users/max/ghidra_projects/voice_type_analysis/decompile_keywords.txt
/Users/max/ghidra_projects/voice_type_analysis/process_with_decompiler.log
/Users/max/ghidra_projects/voice_type_analysis/ANALYSIS_REPORT.txt
```

Do not reuse the paths blindly for other users; reuse the workflow and adapt target/project names.
