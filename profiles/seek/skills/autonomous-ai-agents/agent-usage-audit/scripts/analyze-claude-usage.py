#!/usr/bin/env python3
"""
analyze-claude-usage.py — scan Claude Code command history and session files.
Produces: tool usage counts, repeated patterns, project breakdown, waste estimates.
Usage:
    python3 analyze-claude-usage.py /path/to/export/ [--project PM]
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path


def analyze_command_history(path: Path) -> dict:
    """Analyze command-history.jsonl."""
    entries = []
    with open(path) as f:
        for line in f:
            try:
                obj = json.loads(line.strip())
                if obj.get("display"):
                    entries.append(obj)
            except json.JSONDecodeError:
                continue

    display_counts = Counter()
    slash_cmds = Counter()
    projects = Counter()
    image_pastes = 0
    confirms = 0

    for e in entries:
        display = e["display"].strip()
        display_counts[display] += 1
        if display.startswith("/"):
            slash_cmds[display.split()[0]] += 1
        if "[Image" in display or "[Pasted" in display:
            image_pastes += 1
        if display.lower() in ("y", "yes", "ok", "go", "done", "yeah", "okay", "continue"):
            confirms += 1
        proj = e.get("project", "")
        if proj:
            projects[proj] += 1

    repeated = [(cmd, n) for cmd, n in display_counts.items() if n >= 5]

    return {
        "total_commands": len(entries),
        "unique_displays": len(display_counts),
        "repeated_5plus": repeated,
        "slash_commands": slash_cmds.most_common(),
        "projects": projects.most_common(),
        "image_pastes": image_pastes,
        "confirms": confirms,
    }


def analyze_sessions(sessions_dir: Path) -> dict:
    """Analyze project session JSONL files."""
    tool_use = Counter()
    total_messages = 0
    total_tools = 0
    session_tool_counts = defaultdict(Counter)

    for f in sessions_dir.iterdir():
        if f.suffix != ".jsonl":
            continue
        with open(f) as fh:
            for line in fh:
                try:
                    obj = json.loads(line.strip())
                except json.JSONDecodeError:
                    continue
                total_messages += 1
                if obj.get("type") != "assistant":
                    continue
                msg = obj.get("message", {})
                content = msg.get("content", [])
                if not isinstance(content, list):
                    continue
                for block in content:
                    if isinstance(block, dict) and block.get("type") == "tool_use":
                        name = block.get("name", "?")
                        tool_use[name] += 1
                        total_tools += 1
                        session_tool_counts[f.stem][name] += 1

    return {
        "total_messages": total_messages,
        "total_tools": total_tools,
        "unique_tools": len(tool_use),
        "tool_counts": tool_use.most_common(),
        "top_sessions": sorted(
            [(sid, sum(tc.values()), dict(tc.most_common(3)))
             for sid, tc in session_tool_counts.items()],
            key=lambda x: x[1], reverse=True
        )[:10],
    }


def print_report(hist: dict, sessions: dict):
    """Print a formatted optimization report."""
    print("=" * 60)
    print("CLAUDE CODE USAGE AUDIT")
    print("=" * 60)

    print(f"\n--- Command History ---")
    print(f"Total commands: {hist['total_commands']}")
    print(f"Unique commands: {hist['unique_displays']}")
    print(f"Image pastes: {hist['image_pastes']}")
    print(f"One-word confirms: {hist['confirms']}")

    print(f"\nTop slash commands:")
    for cmd, n in hist["slash_commands"][:10]:
        print(f"  {n:4d}  {cmd}")

    print(f"\nTop projects:")
    for proj, n in hist["projects"][:10]:
        print(f"  {n:4d}  {Path(proj).name if '/' in proj else proj}")

    print(f"\nCommands repeated 5+ times ({len(hist['repeated_5plus'])}):")
    for cmd, n in hist["repeated_5plus"][:20]:
        print(f"  {n:3d}x  {cmd[:100]}")

    if sessions["total_tools"] > 0:
        print(f"\n--- Session Tool Usage ---")
        print(f"Total messages: {sessions['total_messages']}")
        print(f"Total tool calls: {sessions['total_tools']}")
        print(f"Unique tools: {sessions['unique_tools']}")

        print(f"\nTool distribution:")
        for name, n in sessions["tool_counts"][:20]:
            pct = n / sessions["total_tools"] * 100
            print(f"  {n:5d} ({pct:4.1f}%)  {name}")

        print(f"\nTop sessions by tool use:")
        for sid, total, top3 in sessions["top_sessions"][:8]:
            print(f"  {sid[:8]}...  {total:4d} tools  {top3}")

    # Waste estimates
    confirms = hist["confirms"]
    images = hist["image_pastes"]
    clear = sum(1 for cmd, _ in hist["slash_commands"] if cmd in ("/clear", "/compact"))
    commits = sum(n for cmd, n in hist["repeated_5plus"] if "commit" in cmd.lower())
    print(f"\n--- Waste Estimate ---")
    print(f"  commit+push rounds: ~{commits} ({commits*700:,} tokens)")
    print(f"  /clear or /compact: {clear} ({clear*1500:,} tokens)")
    print(f"  one-word confirms: {confirms} ({confirms*200:,} tokens)")
    print(f"  image pastes: {images} ({images*2000:,} tokens)")
    total_waste = commits*700 + clear*1500 + confirms*200 + images*2000
    print(f"  ESTIMATED WASTE: {total_waste:,} tokens")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Analyze Claude Code usage")
    parser.add_argument("export_dir", help="Path to Claude Code export directory")
    parser.add_argument("--project", "-p", help="Specific project to analyze sessions for")
    args = parser.parse_args()

    export = Path(args.export_dir)

    # Command history
    cmd_hist = export / "claude-command-history.jsonl"
    if not cmd_hist.exists():
        print(f"command-history.jsonl not found in {export}", file=sys.stderr)
        sys.exit(1)
    hist = analyze_command_history(cmd_hist)

    # Session files
    sessions = {"total_messages": 0, "total_tools": 0, "unique_tools": 0,
                "tool_counts": [], "top_sessions": []}
    if args.project:
        # Find project session dir
        for pattern in [f"*-{args.project}", f"*{args.project}*"]:
            for d in export.glob(f"**/.claude/projects/{pattern}"):
                if d.is_dir():
                    sessions = analyze_sessions(d)
                    break

    print_report(hist, sessions)
