#!/usr/bin/env python3
"""Parse Claude Code session files from an external source and generate reports.

Usage:
  python parse_external_sessions.py

Configure DATA_BASE and OUT_DIR below, then run. Uses telemetry_extract adapters.
Pure Python — no MCP tools needed.

Output:
  out_dir/know.md       — knowledge digest
  out_dir/eval.md       — evaluation digest (SOOP classification)
  out_dir/summary.json  — structured data
"""

from __future__ import annotations
import json, re, sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

# ── Configure these ─────────────────────────────────────────────────
DATA_BASE = Path("/path/to/external/.claude")  # the .claude directory
OUT_DIR = Path("/path/to/output/runN")
# ─────────────────────────────────────────────────────────────────────

sys.path.insert(0, str(Path.home() / "Documents/SessionFiles"))
from telemetry_extract.adapters.stubs import (
    ClaudeCodeAdapter, _decode_claude_project_path,
)
from telemetry_extract.models import ExtractionRoots, SourceArtifact

SOOP_RE = re.compile(
    r'(?i)(?:#(?:eval|know|dev|ops|mail|design)?_?soop\b'
    r'|\b(?:soop|sooper|boop|booper|doop|pidge|sesh_boop|logz_boop'
    r'|know_soop|eval_soop|dev_soop|ops_soop)\b)'
)
TASK_RE = re.compile(
    r'(?i)\b(?:add|build|categori[sz]e|check|create|draft|eval(?:uate)?'
    r'|file|fix|implement|ingest|investigate|make|organi[sz]e|parse'
    r'|review|route|scan|search|send|ship|sort|summari[sz]e|test'
    r'|triage|update|write)\b'
)
NOW = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def clean_text(value):
    return re.sub(r'\s+', ' ', str(value or '')).strip()


def looks_tasklike(text):
    compact = clean_text(text)
    if not compact:
        return False
    if 'automation:' in compact.lower():
        return True
    return bool(TASK_RE.search(compact))


def classify(user_messages):
    tc = sum(1 for m in user_messages if looks_tasklike(m))
    if any(SOOP_RE.search(m or '') for m in user_messages):
        return 'soop', tc
    return ('no_soop', tc) if tc else ('unknown', tc)


def scan_standalone(sessions_dir: Path) -> list[dict]:
    sessions = []
    for p in sorted((sessions_dir or Path()).glob("*.json")):
        try:
            d = json.loads(p.read_text("utf-8"))
        except Exception:
            continue
        sessions.append({
            "native_session_id": str(d.get("sessionId") or p.stem),
            "pid": d.get("pid"), "cwd": d.get("cwd"),
            "started_at": d.get("startedAt"), "version": d.get("version"),
            "kind": d.get("kind"), "status": d.get("status"),
            "source_path": str(p),
        })
    return sessions


def parse_projects(projects_dir: Path, history_path: Path | None = None):
    adapter = ClaudeCodeAdapter()
    roots = ExtractionRoots(roots=(projects_dir,))
    artifacts = list(adapter.discover(roots))
    if history_path and history_path.exists():
        artifacts.append(SourceArtifact("claude_code", history_path.resolve(), "jsonl"))

    sessions = {}
    total_events = parse_errors = 0
    for art in artifacts:
        project_path = _decode_claude_project_path(art.path)
        for event in adapter.parse(art):
            total_events += 1
            if event["quality"]["parse_status"] == "failed":
                parse_errors += 1
                continue
            sid = event["session"]["id"]
            if not sid:
                continue
            if sid not in sessions:
                sessions[sid] = {
                    "session_id": sid,
                    "project_path": event["session"].get("project_path") or project_path,
                    "cwd": event["session"].get("cwd"),
                    "source_path": str(art.absolute_path),
                    "user_messages": [], "assistant_messages": [],
                    "tool_calls": 0, "tool_names": Counter(),
                    "models": set(), "first_event": None, "last_event": None,
                    "total_tokens": 0, "input_tokens": 0, "output_tokens": 0,
                }
            s = sessions[sid]
            ts = event["event"].get("timestamp")
            if ts:
                s["first_event"] = s["first_event"] or ts
                s["last_event"] = ts
            model = event["usage"].get("model")
            if model:
                s["models"].add(model)
            for key in ("input_tokens", "output_tokens"):
                v = event["usage"].get(key)
                if isinstance(v, (int, float)):
                    s[key] += int(v)
            s["total_tokens"] += event["usage"].get("total_tokens") or 0
            role = event["event"].get("role")
            text = event["content"].get("text", "")
            if role == "user" and text:
                s["user_messages"].append(text)
            elif role == "assistant" and text:
                s["assistant_messages"].append(text)
            if event["event"].get("type") == "tool_call":
                s["tool_calls"] += 1
                tn = event["tool"].get("name")
                if tn:
                    s["tool_names"][tn] += 1
    return sessions, total_events, parse_errors, len(artifacts)


def merge_standalone(standalone, project_sessions):
    cwd_map = {}
    for s in standalone:
        cwd_map.setdefault(s.get("cwd"), []).append(s)
    for sid, ps in project_sessions.items():
        cwd = ps.get("cwd") or ps.get("project_path")
        if cwd and cwd in cwd_map and cwd_map[cwd]:
            m = cwd_map[cwd][0]
            ps["standalone_meta"] = m
            ps["cwd"] = ps["cwd"] or m.get("cwd")
            ps["version"] = m.get("version")
            ps["kind"] = m.get("kind")
    return project_sessions


def write_reports(out_dir, project_sessions, standalone, stats):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    buckets = {"soop": [], "no_soop": [], "unknown": []}
    for sid, s in project_sessions.items():
        flag, tc = classify(s["user_messages"])
        s["soop_flag"] = flag
        s["task_like_messages"] = tc
        buckets[flag].append(s)
    for k in buckets:
        buckets[k].sort(key=lambda x: x["tool_calls"], reverse=True)

    # know.md
    lines = ["# Session Files — Knowledge Digest", "",
             f"- Generated: `{NOW}`", f"- Sessions: `{len(project_sessions)}`",
             f"- Events: `{stats['total_events']}`", ""]
    for label, key in [("SOOP", "soop"), ("No-SOOP Tasks", "no_soop"), ("Unknown", "unknown")]:
        lines.extend([f"## {label}", f"Count: {len(buckets[key])}"])
        for s in buckets[key][:30]:
            proj = s.get("project_path") or s.get("cwd") or "n/a"
            lines.append(f"- `{s['session_id'][:12]}...` tools=`{s['tool_calls']}` tokens=`{s['total_tokens']}`")
            lines.append(f"  project: {proj}")
            if s["user_messages"]:
                lines.append(f"  first: {clean_text(s['user_messages'][0])[:200]}")
    (out_dir / "know.md").write_text("\n".join(lines), "utf-8")

    # eval.md
    all_tools = Counter()
    for s in project_sessions.values():
        for t, c in s["tool_names"].items():
            all_tools[t] += c
    el = ["# Session Files — Eval Digest", "",
          f"- Generated: `{NOW}`", "",
          "## Buckets",
          f"- soop: {len(buckets['soop'])}",
          f"- no_soop: {len(buckets['no_soop'])}",
          f"- unknown: {len(buckets['unknown'])}", "",
          "## Throughput",
          f"- Sessions: {len(project_sessions)}",
          f"- User messages: {sum(len(s['user_messages']) for s in project_sessions.values())}",
          f"- Tool calls: {sum(s['tool_calls'] for s in project_sessions.values())}",
          f"- Total tokens: {sum(s['total_tokens'] for s in project_sessions.values())}",
          "", "## Top Tools"]
    for tool, count in all_tools.most_common(30):
        el.append(f"- `{tool}`: {count}")
    (out_dir / "eval.md").write_text("\n".join(el), "utf-8")

    # summary.json
    summary = {
        "generated_at": NOW, "stats": stats,
        "buckets": {k: len(v) for k, v in buckets.items()},
        "top_tools": dict(all_tools.most_common(50)),
        "sessions": {
            k: [{
                "session_id": s["session_id"],
                "project": s.get("project_path") or s.get("cwd"),
                "tool_calls": s["tool_calls"], "tokens": s["total_tokens"],
                "models": list(s["models"]),
                "user_msg_count": len(s["user_messages"]),
                "first_user": clean_text(s["user_messages"][0])[:300] if s["user_messages"] else None,
            } for s in v]
            for k, v in buckets.items()
        },
    }
    (out_dir / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False, sort_keys=True), "utf-8")

    return buckets


def main():
    print(f"Data: {DATA_BASE}")
    print(f"Output: {OUT_DIR}")

    standalone = scan_standalone(DATA_BASE / "sessions")
    print(f"  Standalone stubs: {len(standalone)}")

    projects = DATA_BASE / "projects"
    history = DATA_BASE / "history.jsonl"
    sessions, total, errors, files = parse_projects(projects, history)
    print(f"  Source files: {files}")
    print(f"  Sessions: {len(sessions)}")
    print(f"  Events: {total}  Errors: {errors}")

    sessions = merge_standalone(standalone, sessions)
    stats = {"source_files": files, "total_events": total, "parse_errors": errors}
    buckets = write_reports(OUT_DIR, sessions, standalone, stats)

    print(f"\n  SOOP: {len(buckets['soop'])}  "
          f"No-SOOP: {len(buckets['no_soop'])}  "
          f"Unknown: {len(buckets['unknown'])}")
    print(f"  Reports: {OUT_DIR}/{{know,eval,summary}}.*")


if __name__ == "__main__":
    main()
