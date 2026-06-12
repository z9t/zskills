# YouTube Music Playlist Extraction

Extract track lists from YouTube Music playlists using yt-dlp.
Works for seeding music curator agents with known-good taste data.

## Extract Tracks

```bash
python3 -m pip install yt-dlp -q
python3 -m yt_dlp --flat-playlist --print "%(title)s — %(uploader)s" \
  "https://music.youtube.com/playlist?list=<PLAYLIST_ID>"
```

The `--flat-playlist` flag avoids downloading anything — just metadata.
`--print` formats each line as "Track — Artist".

## Save to File

```bash
python3 -m yt_dlp --flat-playlist --print "%(title)s — %(uploader)s" \
  "https://music.youtube.com/playlist?list=<ID>" 2>/dev/null | grep "—" > tracks.txt
```

## Notes

- YouTube Music URLs redirect to youtube.com/playlist — yt-dlp handles this
- 8 unavailable videos may be hidden (YouTube restriction, not a failure)
- No API key needed for metadata extraction
- For search and playback, use YouTube Data API v3 (needs API key)
- Playlist ID is the `list=` parameter in the URL
