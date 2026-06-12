# Siri → Hermes Voice Integration

Pattern for hands-free Hermes access via macOS Siri Shortcuts.

## Why

User is bed-bound or prefers voice. Siri is already on the Mac/iPhone.
Hermes supports STT (speech-to-text) and TTS (text-to-speech).

## Shortcut: "Talk to SOOP"

1. Open macOS Shortcuts app
2. Create new Shortcut, name it "Talk to SOOP"
3. Add action: Run Shell Script
4. Command: `hermes -p soop chat`
5. For voice mode: `hermes -p soop chat --voice`
6. Save
7. Siri trigger: "Hey Siri, talk to SOOP"

Siri maps the phrase to the Shortcut by name automatically.

## One-Shot Mode

Shortcut "Ask SOOP":
- Action: Run Shell Script
- Command: `hermes -p soop chat -q "$1"`
- Siri: "Hey Siri, ask SOOP what's my battery level"
- Siri passes the question text as Shortcut input

## Voice Config

Hermes needs STT and TTS configured:

**STT (Speech → Text):**
- Provider: `local` (faster-whisper) — free, no API key
- Install: `pip install faster-whisper`
- Config: `stt.enabled: true`, `stt.provider: local`

**TTS (Text → Speech):**
- Provider: `edge` (Edge TTS) — free, no API key
- Config: `tts.provider: edge`

Both default-free providers work offline after initial model download.

## Pitfalls

- Shortcuts need Full Disk Access in System Preferences → Privacy
- `hermes` must be in PATH for the Shortcut shell (use full path if needed)
- Voice mode requires a terminal with PTY — macOS Terminal.app works
- Shortcuts time out after ~2 minutes — fine for quick queries, use regular chat for longer sessions
- Microphone permission required for STT
