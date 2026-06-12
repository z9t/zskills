# Knowledge placement pitfalls from paper-download sessions

Use this note when a user asks to download a paper/report and place it in `know`, `K-N-O-W`, or a similar voice-to-text spelling.

## Canonical interpretation

- `K-N-O-W`, `know`, or voice-transcribed `no folder` usually means `/Users/max/know`.
- Do **not** create literal folders such as `/max/K-N-O-W`, `/Users/max/K-N-O-W`, or `/Users/max/know/K-N-O-W` unless the user explicitly confirms that exact path.
- The user expects agents to “live in” `/Users/max/know`: inspect it, understand the library shape, and place artifacts in the right room.

## Paper/report delivery pattern

1. Download the paper and write the report.
2. Put the primary drop in:
   `/Users/max/know/max_knowall/AI_Research/Papers/00_Workflow/Inbox/Hermes_Drops/`
3. If the user also asks for a copy in `/Users/max/know`, create/use a relevant subject folder rather than root, e.g.:
   `/Users/max/know/AI_Research/Agent_Benchmarks/Terminal-Bench/`
4. Keep the bundle together: PDF, report, abstract HTML/metadata, and any provenance notes.
5. Do not delete original source/transcript/export artifacts. If cleaning root clutter, move or copy into a subject folder and preserve any duplicates when unsure.

## Example

For arXiv `2601.11868` Terminal-Bench:

- Paper drop inbox:
  `/Users/max/know/max_knowall/AI_Research/Papers/00_Workflow/Inbox/Hermes_Drops/2601.11868__terminal-bench-benchmarking-agents.pdf`
- Categorized knowledge copy:
  `/Users/max/know/AI_Research/Agent_Benchmarks/Terminal-Bench/2601.11868__terminal-bench-benchmarking-agents.pdf`
- Report beside it:
  `/Users/max/know/AI_Research/Agent_Benchmarks/Terminal-Bench/terminal-bench-paper-report.md`
