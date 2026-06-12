---
name: media-content-workflows
description: "Class-level media workflows: YouTube transcripts, GIF search, music prompts/generation, and audio feature visualization."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [media, youtube, gifs, music, audio, spectrograms]
---

# Media Content Workflows

Use this umbrella for retrieving and transforming media content: YouTube transcript summaries, GIF search/download, Suno/HeartMuLa music prompting/generation, songwriting support, and audio spectrogram/feature extraction.

## YouTube/content extraction

Fetch transcripts when available, then summarize into the requested form: brief, outline, blog post, thread, study notes, or action list. If no transcript is available, state the blocker and use metadata or video analysis only when appropriate.

## GIF search

Search/download GIFs with the configured GIF CLI/API. Return a usable URL or local media path and include alt/context text.

## Songwriting and AI music

Separate craft from generation: write lyrics/structure first, then produce model tags/prompts. Include genre, mood, tempo, instrumentation, vocal style, structure, and negative constraints.

## HeartMuLa/Suno-style generation

Use the music generation CLI when configured. Save the output path/URL, include prompt/tags used, and verify the resulting file exists or the provider returned a valid handle.

## Audio visualization

For spectrograms and features, run the audio tool, save images/data files, and explain mel/chroma/MFCC or other features in terms the user can act on.
