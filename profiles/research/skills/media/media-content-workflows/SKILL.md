---
name: media-content-workflows
description: "Use when searching, downloading, transcribing, visualizing, or generating media: GIFs, YouTube transcripts, audio feature plots, songwriting, and AI music generation services."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [media, youtube, gifs, audio, music, transcripts]
    related_skills: []
---

# Media Content Workflows

## Overview

Use this umbrella for media retrieval, transcription, visualization, and music/audio generation. It covers GIF search, YouTube transcript extraction, audio spectrogram/feature visualization, lyrics/songwriting, and AI music generation workflows.

## When to Use

- User shares a YouTube URL or asks for video transcript/summary.
- User asks to find or download GIFs.
- User asks to visualize audio as spectrograms/features.
- User asks to write lyrics, structure a song, or prepare prompts for AI music tools.
- User asks to generate music/audio through a configured service or CLI.

## YouTube Transcripts

Prefer transcript APIs before downloading video when the user asks for a regular YouTube transcript/summary.

```bash
python3 scripts/fetch_transcript.py "https://youtube.com/watch?v=VIDEO_ID"
```

Handle shorts, youtu.be links, embeds, and raw IDs. If no transcript exists, state the blocker and offer audio download/transcription if appropriate.

### Official transcript + media alignment

When the user requires an official transcript aligned to video/audio (e.g. Hansard/parliamentary Question Time, court records, hearings), do **not** use YouTube captions or platform auto-captions as the transcript. Use official transcript text as the authoritative source, official video/audio as the media source, and local ASR/forced alignment only as a timing scaffold. Preserve official wording, store alignment confidence, and flag low-confidence spans rather than inventing timings. See `references/official-transcript-media-alignment.md`.

## GIF Search

Use Tenor API with a configured key.

```bash
curl "https://tenor.googleapis.com/v2/search?q=excited&key=$TENOR_API_KEY&limit=5"
```

Return preview URLs, dimensions, and source where helpful. Avoid unsafe/NSFW results unless requested and allowed.

## Audio Visualization

Use `songsee` for spectrograms, mel/chroma/MFCC-like panels, and audio-feature plots.

```bash
songsee track.mp3 -o spectrogram.png
songsee track.mp3 --viz spectrogram,mel,chroma,loudness -o panel.png
```

Verify ffmpeg support for nonstandard formats.

## Songwriting and AI Music

Start with musical intent: genre, point of view, emotional arc, rhyme density, structure, tempo/energy, and reference constraints. Then produce lyrics plus AI music prompt fields:

- style/genre description
- bracketed metatags (`[Verse]`, `[Chorus]`, `[Bridge]`, performance notes)
- negative constraints if supported

## AI Music / HeartMuLa-style Generation

When a configured generator is available, submit structured lyrics/tags and verify the returned artifact URL/path. Do not claim generation succeeded without an actual handle.

## Common Pitfalls

1. **Downloading when transcript API works.** Use lighter retrieval first.
2. **Returning media without attribution/metadata.** Include URLs and formats.
3. **Writing unsingable lyrics.** Check meter, phrase length, and chorus lift.
4. **Assuming generator availability.** Verify configured backend/CLI before promising output.
5. **Ignoring rights/safety.** Do not clone living artists or copyrighted voices unless policy and user rights permit.

## Verification Checklist

- [ ] Correct retrieval/generation path chosen.
- [ ] Media output has a URL/path and was checked.
- [ ] Transcript/audio extraction errors are reported honestly.
- [ ] Song prompts include structure, genre, and performance tags.
- [ ] File formats and dependencies are documented.
