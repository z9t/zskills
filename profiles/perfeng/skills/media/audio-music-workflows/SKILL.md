---
name: audio-music-workflows
description: "Use when working with audio and music: songwriting craft, AI song generation, open-source music models, spectrogram/audio-feature visualization, and music-platform playback decisions."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [audio, music, songwriting, ai-music, spectrograms, spotify, heartmula, songsee]
    related_skills: [spotify]
---

# Audio and Music Workflows

## Overview

Use this umbrella for music/audio tasks that are not just media retrieval. It covers creative songwriting, AI music prompts/generation, open-source song models, audio visualization, and when to hand off to playback tools.

## Decision Table

| Intent | Primary path |
|---|---|
| Write lyrics, improve a song, prepare Suno-style prompt | Songwriting & AI Music section |
| Generate full songs from lyrics/tags with open-source models | HeartMuLa section |
| Plot spectrograms, mel/chroma/MFCC, visual audio analysis | songsee section |
| Play/search/queue/manage Spotify | Spotify skill/toolset |

## Songwriting & AI Music Prompts

Treat songwriting guidance as craft, not rules. Start from the user's genre, emotional target, constraints, and desired structure. Common skeletons include verse/chorus, AABA, build/drop, spoken-word, and experimental forms, but the right structure is the one that serves the song.

Prompt elements for AI music systems:

- Genre and era
- Vocal style and language
- Mood/emotional arc
- Instrumentation and production notes
- Tempo/energy
- Structure tags (intro, verse, chorus, bridge, outro)
- Negative constraints if supported

Keep lyrics singable: concise lines, repeatable hooks, concrete imagery, and phonetic rhythm.

## HeartMuLa / Open-Source Music Generation

HeartMuLa is an open-source music generation family for lyrics + tags, with related codec/transcription/alignment components. Use it when the user wants a Suno-like open-source path or local/controllable generation rather than a hosted music service.

Checklist:

1. Confirm model availability and hardware constraints.
2. Prepare lyrics and tags.
3. Run generation in a tracked process.
4. Save audio artifact with a clear filename.
5. Verify the produced file exists and is playable/analyzable.

## Audio Visualization with songsee

`songsee` generates spectrograms and audio feature visualizations such as mel, chroma, and MFCC panels.

Install:

```bash
go install github.com/steipete/songsee/cmd/songsee@latest
```

Use `ffmpeg` when conversion is needed for unsupported formats. Verify output image paths and report dimensions/file locations when delivering visual artifacts.

## Spotify Boundary

For playback, search, playlists, queueing, and device control, load/use Spotify-specific tooling. Do not use generation/analysis workflows for account playback tasks.

## Common Pitfalls

1. **Over-structuring songs.** Preserve artistic intent; use craft guidance lightly.
2. **Claiming generation succeeded without an artifact.** Verify the file path and playable format.
3. **Forgetting conversion.** Many visualization tools need WAV/MP3 or `ffmpeg` support.
4. **Mixing playback and creation.** Spotify controls existing music; HeartMuLa/songwriting create or transform music.

## Verification Checklist

- [ ] Correct audio/music lane selected.
- [ ] Required CLI/model/tool exists or installation blocker reported.
- [ ] Generated/visualized artifacts verified on disk.
- [ ] User-facing summary includes real paths/commands where applicable.
