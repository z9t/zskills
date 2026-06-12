#!/bin/bash
# clip2md.sh — Convert rich clipboard to Markdown (silent, clipboard-only)
# Wrapper around clip2md.py. The Python script handles clipboard I/O internally
# via pbcopy, so this shell script produces zero stdout.
#
# Usage:
#   clip2md.sh        # silent — clipboard is updated in-place
#   clip2md.sh --stdout  # pipe to another tool instead

/Users/max/scripts/clip2md.py "$@" 2>/dev/null
