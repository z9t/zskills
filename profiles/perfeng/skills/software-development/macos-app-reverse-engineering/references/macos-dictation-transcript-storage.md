# macOS dictation app transcript storage extraction

Session-derived pattern from inspecting Voice Type (`com.carelesswhisper.app`) on macOS.

## Durable lesson

For sandboxed macOS dictation apps, do not stop at Ghidra strings/imports when the user asks where prior transcripts live. The cleanest answer is often in the app's sandboxed preferences/UserDefaults plist, not in a visible SQLite database.

Check the sandbox container directly using the real user home, not an agent/profile `$HOME` override:

```bash
BID="com.example.app"
C="/Users/max/Library/Containers/$BID"
find "$C" -maxdepth 8 -type f 2>/dev/null \
  | grep -Ei 'sqlite|sqlite3|\.db$|\.json$|\.plist$|\.txt$|\.wav$|\.m4a$|\.caf$|transcript|history|record|audio|speech|whisper|realm|store|data'
```

If the app is running, `lsof` can reveal the actual container path even when earlier discovery used the wrong home directory:

```bash
PID=$(pgrep -x "App Name" | head -n 1)
lsof -nP -p "$PID" > /tmp/app-open-files.txt
```

Look for `cwd` or open files under:

- `/Users/<user>/Library/Containers/<bundle-id>/Data`
- `/Users/<user>/Library/Group Containers/...`
- `/Users/<user>/Library/Application Support/...`
- `/Users/<user>/Library/Preferences/...`

## UserDefaults transcript-history pattern

Voice Type stored recent transcript history in:

```text
/Users/max/Library/Containers/com.carelesswhisper.app/Data/Library/Preferences/com.carelesswhisper.app.plist
```

The relevant key was:

```text
transcriptHistory
```

It was a JSON array stored as plist `bytes`, with entries shaped like:

```json
{
  "id": "UUID",
  "timestamp": 802331195.10393,
  "duration": 26.113489985466003,
  "stopToPasteMs": 989,
  "wordCount": 58,
  "isFileTranscription": false,
  "text": "..."
}
```

`timestamp` used Apple's epoch: seconds since `2001-01-01T00:00:00Z`.

A clean extractor should:

1. Load the plist with Python `plistlib`.
2. Decode the key if it is `bytes`.
3. Parse JSON.
4. Convert Apple epoch seconds to ISO timestamps.
5. Export JSON, CSV, and Markdown without modifying the app container.

## Retention caveat

Compare transcript text entries with aggregate counters. In the Voice Type inspection, the plist had counters for thousands of transcriptions but only 100 retained full transcript-history entries. Report this as a rolling recent-history reservoir, not as evidence that all older transcript text is recoverable.

Useful counters to inspect in dictation apps:

- `totalTranscriptions`
- `totalWordsTranscribed`
- `totalRecordingTimeSeconds`
- `totalSpeechAudioSeconds`
- `totalTranscriptionTimeSeconds`
- `stopToPasteCount`

## Audio and diagnostics

Voice Type also had a current/last audio file at:

```text
Data/Documents/output.wav
```

Use `file` and `afinfo` to identify format/duration. Treat diagnostics as metadata unless they contain full transcript text. In this case, slow stop-to-paste diagnostics contained timing/state fields such as text length and counts, not full transcripts.

## Reporting language

Use precise claims:

- “I found 100 recent transcript entries in `transcriptHistory`.”
- “The app counters indicate more total transcriptions than retained transcript text.”
- “Older transcript text was not found in obvious local persistent storage.”

Avoid overclaiming:

- Do not say “all transcripts are recoverable” unless every retained source is identified.
- Do not say “older transcripts are deleted forever” without checking backups, app sync, and external exports.
