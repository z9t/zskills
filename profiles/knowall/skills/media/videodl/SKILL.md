---
name: videodl
description: Download videos from YouTube and other sites using yt-dlp with ffmpeg for best quality. Use whenever asked to download a video.
triggers:
  - download video
  - youtube-dl
  - yt-dlp
  - save video from
---

## Steps

1. Use yt-dlp from miniconda3: `/Users/max/miniconda3/bin/python3 -m yt_dlp`
2. Always use `--ignore-config` to bypass broken system config at `/etc/yt-dlp.conf`
3. For best quality: `-f "bestvideo+bestaudio/best" --merge-output-format mp4 -o "%(title)s [%(id)s].%(ext)s"`
4. For re-download: add `--force-overwrite`
5. Move downloaded file to `~/Movies/` when done

## Pitfalls

- The system `/etc/yt-dlp.conf` has a broken `--default -search ytsearch` line that breaks all URL handling. Always use `--ignore-config`.
- The system `youtube-dl` binary at `/usr/local/bin/youtube-dl` is corrupted (returns HTML). Use miniconda3 yt-dlp instead.
- yt-dlp in miniconda3 at `/Users/max/miniconda3/bin/python3 -m yt_dlp`
- ffmpeg is installed via Homebrew at `/opt/homebrew/bin/ffmpeg`
- ffmpeg IS needed for merging video+audio into a single MP4

## Verification

- Run `ls -lh ~/Movies/` to confirm file was moved
