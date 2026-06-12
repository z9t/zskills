# Ghidra conference / presentation research workflow

Use when the user asks to compile public talks/presentations mentioning Ghidra or another technical tool across conferences.

## Search map

Search across both major and niche venues:
- Black Hat, DEF CON, REcon, r2con/radare2, CCC/media.ccc.de/FrOSCon, HITB, INFILTRATE, BSides, Virus Bulletin, Botconf.
- Also try OffensiveCon, NorthSec, ShmooCon, SAS/Kaspersky, Hack.lu, Nullcon, BlueHat, RSA, FIRST, PHDays, Hardwear.io, Troopers.
- Use query variants: `"Ghidra" "<conference>" presentation`, `"Ghidra" "<conference>" YouTube`, `"Ghidra" "<conference>" slides`, `"Ghidra" site:infocondb.org/con`, `"Ghidra" "media.ccc.de"`.

## Retrieval workflow

1. Build a manifest with conference, title, URL, video ID, transcript status, transcript path, slide/source URL, and notes.
2. For YouTube talks, fetch transcripts with `youtube-content` helper first:
   `python3 <youtube-content skill>/scripts/fetch_transcript.py <url> --timestamps`
3. If the helper fails, fall back to `yt-dlp --skip-download --write-auto-subs --write-subs --sub-langs 'en.*' --sub-format vtt` and strip VTT timestamps.
4. Use `yt-dlp --dump-json --skip-download <url>` for title, channel, upload date, duration, and canonical URL.
5. For slide PDFs, try direct conference material indexes and GitHub raw/wiki URLs; extract text with `pdftotext` when available.
6. Save transcripts in a dedicated folder and generate `manifest.json`; then write a report with one section per talk.

## Per-presentation report schema

For each talk include:
- Conference / title / speaker if known.
- Video URL, slide URL, transcript path.
- Main Ghidra use.
- Complementary software/tools.
- Techniques mentioned.
- Pitfalls / watch-outs.
- Concise value: why this presentation matters.

## Technique taxonomy useful for Ghidra talks

- Architecture/internals: SLEIGH, p-code, decompiler component, Java plugins, services/events, script manager, headless analyzer, version tracking.
- Firmware/embedded: raw import, memory maps, base address, ARM/Thumb, reset vectors, SVD/CMSIS, HAL/RTOS, UEFI EFI/TE, GUIDs, protocols, CHIPSEC, UEFITool.
- Malware/language-specific: Go PCLNTAB, Go strings/types, Windows API hash recovery, anti-debug detection, Mirai config extraction, packers/unpacking.
- Automation: Java/Jython scripts, Python 3 bridges/Pyhidra/JPype, Eclipse Ghidra Dev, JSON/Markdown/HTML reports, batch/headless mode.
- Companion tools: IDA/Hex-Rays, Binary Ninja, radare2/Cutter/r2ghidra, GDB/GEF, WinDbg, x64dbg, VICE, QEMU/Unicorn, Wireshark, capa, FLOSS, BinDiff, Diaphora, ghidriff.

## Watch-outs

- Do not claim exhaustive global coverage; obscure local BSides and unindexed conference pages may remain.
- Label whether evidence came from a full transcript, slide PDF, conference abstract, search snippet, or forum/index page.
- Conference talks can contain operational security content; summarize techniques and analysis value without turning malware evasion/exploitation into step-by-step abuse instructions.
- Decompiler output is not truth; talks repeatedly emphasize verification with assembly, p-code, dynamic behavior, platform docs, or known metadata.
