# Official transcript + media alignment

Use this reference when building corpora where the transcript must come from an official source and media must be aligned to it (parliamentary Hansard, court transcripts, hearings, lectures with official notes).

## Core rule

Do not use platform captions (YouTube auto-captions, auto-generated subtitles, streamer captions) as the transcript when the user requires an official transcript.

Acceptable roles:
- Official transcript: authoritative text source.
- Official video/audio: media source.
- Local ASR: timing scaffold only, not the final transcript.
- Platform captions: avoid; use only for diagnostics if explicitly allowed.

## Preferred workflow

1. Collect official media.
   - Prefer official publisher channels or official archive download controls.
   - Record URL, date, title, jurisdiction/body, chamber/session, duration, and access terms.

2. Collect official transcript.
   - Prefer XML/structured HTML over PDF.
   - Preserve raw source files unchanged.
   - Record transcript URL, publication status (proof/final), and source type.

3. Normalize transcript.
   - Extract speaker, role/electorate where available, section heading, paragraph/sentence text.
   - Preserve official wording; do not silently rewrite to match ASR.

4. Generate timing scaffold locally.
   - Extract audio with ffmpeg.
   - Run local ASR/word timestamps (Whisper/WhisperX/faster-whisper) or forced aligner.
   - Treat this text as disposable alignment evidence.

5. Align official text to media.
   - Fuzzy-match official transcript paragraphs/sentences against ASR chunks.
   - Assign start/end timestamps to official text.
   - Keep confidence scores and alignment method.
   - Flag low-confidence sections rather than inventing timings.

6. Export clips after alignment.
   - Sentence/paragraph clip = official text span start/end plus requested trailing padding (often 1–2 sec).
   - Remove long silence only after timestamps are established.

## Data fields

Recommended row fields:

```json
{
  "jurisdiction": "commonwealth",
  "body": "parliament",
  "chamber": "house",
  "sitting_date": "YYYY-MM-DD",
  "section": "Question Time",
  "speaker": "...",
  "speaker_role": "...",
  "official_text": "...",
  "transcript_source": "official_hansard",
  "transcript_url": "...",
  "media_source": "official_youtube|official_archive|official_download",
  "media_url": "...",
  "timing_source": "local_asr_alignment|forced_alignment|manual",
  "start_sec": 0.0,
  "end_sec": 0.0,
  "trailing_pad_sec": 1.5,
  "alignment_confidence": 0.0,
  "notes": "proof/final, edited transcript caveats, interjections"
}
```

## Parliamentary/Hansard caveats

Hansard is official but often edited: false starts, repetitions, interjections, and procedural noise may be omitted or regularized. Store this explicitly with fields such as `text_kind=official_edited_transcript` and `alignment_kind=approximate_audio_alignment`.

For Australian parliamentary Question Time specifically, use official Hansard/parliament transcript text. YouTube captions are not acceptable as transcript source; official YouTube can still be a media source if it is the official parliament channel.

## Polite access pattern

- Prefer official APIs, XML links, RSS feeds, sitemap pages, public archive downloads, and official YouTube channels before scraping.
- Use scraping/proxy services sparingly, only when direct/normal official-source retrieval is blocked or inadequate.
- Cache raw files and metadata; do not repeatedly hit government sites.
- Rate-limit scheduled jobs; daily/weekly is appropriate for parliamentary sittings.

## Verification checklist

- [ ] Transcript source is official, not platform captions.
- [ ] Media source is official or clearly labeled.
- [ ] Raw transcript and raw metadata are preserved.
- [ ] ASR text is not used as final transcript.
- [ ] Alignment confidence and method are stored.
- [ ] Low-confidence spans are flagged, not fabricated.
- [ ] Silence trimming happens after alignment, not before.
