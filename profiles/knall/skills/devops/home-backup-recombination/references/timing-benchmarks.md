# Real timing benchmarks for large tarball extraction

Extracted from /Volumes/AA/m2/TAR_ARCHIVES session (May 2026):

| Tarball | Size | Entries | Wall time | Notes |
|---------|------|---------|-----------|-------|
| `dot_hermes.tar` | 5.1 GB | 129,832 | ~11 min | "Error exit delayed" at end — some files had issues, majority extracted fine |
| `dot_codex.tar` | 1.9 GB | 8,155 | ~10 min | Fewer entries despite large size |
| `dot_local.tar` | 1.6 GB | 26,302 | ~35 min | Slowest despite not largest — many small files |
| `dot_claude.tar` | 666 MB | 29,255 | ~15 min expected | Session ended while this was running |
| `dot_config.tar` | 630 MB | 1,199 | ~5 min | Fast — few large entries |
| `phase1_packs__codex_m2_migration_sessions.tar` | 1.6 GB | 295 | ~5 min | Fast despite size — tiny entry count |

Rule of thumb: count of entries matters more than raw size. dot_local (26K entries) was slower than dot_codex (8K entries) despite being smaller.

Parallelism: ran 2 large extractions in parallel — no I/O thrashing observed with 2 concurrent. 3-4 would likely degrade.