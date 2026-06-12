# Beets on MM: music quarantine import notes

Session notes from SSHing into MM and inspecting the music workspace.

## Observed paths
- Active music root: `/home/z9t/Music`
- Beets config: `/home/z9t/.config/beets/music/config.yaml`
- Beets library DB: `/home/z9t/Music/Unified/library.db`
- Beets binary may need absolute path in non-interactive SSH: `/home/z9t/.local/bin/beet`

## Workspace layout
- `Music/` contains the source collection plus `_pre_beets_quarantine/`
- `MusicMp3/`, `Spotify/`, and `Music/` are major source trees
- `Unified/` is the current beets target/library tree

## Dedupe/enrichment findings
- `dupeduper` report (dry-run) found heavy overlap: 7,792 files scanned, 1,467 duplicate groups, 1,475 duplicates
- The main duplication pattern is between `MusicMp3` and `Spotify`
- Use the dupeduper report before deleting or pruning anything; it provides keep/duplicate evidence and a SQLite DB

## Beets import behavior seen on MM
- `beet stats` worked against the active config and DB
- `beet import --pretend -q` is useful for previewing what beets will consider an album/tree
- In quarantine trees with a mix of album structures and loose tracks, `-q` alone can skip many paths
- For unknown/loosely tagged material, `--quiet-fallback=asis` preserved items that would otherwise be skipped
- Importing one subtree at a time was more reliable than pointing beets at the entire quarantine root

## Successfully imported during the session
- `SANTIGOLD Santogold FLAC`
- `The Specials/The Specials`
- `Unknown Artist/Unknown Album` subset
- `musicForProgramming 1-52`

## Practical workflow
1. Check dupeduper report first.
2. Use the active config explicitly with `-c ~/.config/beets/music/config.yaml`.
3. Use the absolute beet binary path if PATH is incomplete.
4. Preview unknown trees with `--pretend` before importing.
5. Import one subtree at a time; add `--quiet-fallback=asis` when you want unknowns kept instead of skipped.
6. Re-run `beet stats` after imports to verify DB growth.
