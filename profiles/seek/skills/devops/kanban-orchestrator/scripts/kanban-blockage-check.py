#!/usr/bin/env python3
"""
Kanban blockage escalation — detect blocked tasks and trigger qa-eval → soop pipeline.

Runs as a periodic check (cron job on soop's gateway).
For each newly-detected blocked Kanban task:
  1. Log the blockage to ~/.hermes/profiles/soop/blockage-log.jsonl
  2. Create a Kanban task for qa-eval to evaluate the blockage
  3. qa-eval's evaluation gets routed to soop for resolution

Resolution strategies (handled by soop):
  - Break task into smaller sub-tasks
  - Contact Max if human input is needed
  - Reassign to a different agent
  - Mark as won't-fix with reason

IMPORTANT: When invoked from a cron job, always set these env vars to avoid
profile HOME isolation:
  HOME=/Users/max HERMES_KANBAN_DB=/Users/max/.hermes/kanban.db
"""

import json
import os
import sqlite3
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

BLOCKAGE_LOG = os.path.expanduser("~/.hermes/profiles/soop/blockage-log.jsonl")


def get_db_path() -> str:
    """Find the kanban database — env var, soop board, and fallback paths."""
    # 1. Explicit env var (set by hermes kanban system)
    env_db = os.environ.get("HERMES_KANBAN_DB")
    if env_db and os.path.exists(env_db):
        return env_db

    # 2. Board-scoped database for soop
    soop_board_db = os.path.expanduser("~/.hermes/kanban/boards/soop/kanban.db")
    if os.path.exists(soop_board_db):
        return soop_board_db

    # 3. Profile-specific fallbacks (when HOME is overridden by profile)
    paths = [
        os.path.expanduser("~/.hermes/kanban.db"),
        "/Users/max/.hermes/kanban/boards/soop/kanban.db",
        "/Users/max/.hermes/kanban.db",
    ]
    for p in paths:
        if os.path.exists(p):
            return p
    return ""


def get_blocked_tasks(db_path: str) -> list[dict]:
    """Query kanban.db for tasks in 'blocked' status.

    NOTE: Do NOT use mode=ro or PRAGMA journal_mode=WAL — the DB may be
    opened by multiple processes and read-only + WAL is mutually exclusive.
    """
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Try the Hermes kanban schema (body, not description; no updated_at)
    queries = [
        "SELECT id, title, status, assignee, body, created_at FROM tasks WHERE status = 'blocked'",
        "SELECT id, title, status, assignee, description, created_at, updated_at FROM kanban_tasks WHERE status = 'blocked'",
        "SELECT id, title, status, assignee, description, created_at, updated_at FROM cards WHERE status = 'blocked'",
    ]

    for q in queries:
        try:
            cursor.execute(q)
            rows = cursor.fetchall()
            if rows:
                conn.close()
                return [dict(r) for r in rows]
        except sqlite3.OperationalError:
            continue

    conn.close()
    return []


def load_blockage_log() -> set[str]:
    """Load previously seen blockage IDs."""
    seen = set()
    try:
        if os.path.exists(BLOCKAGE_LOG):
            with open(BLOCKAGE_LOG) as f:
                for line in f:
                    try:
                        entry = json.loads(line.strip())
                        seen.add(entry.get("task_id", ""))
                    except json.JSONDecodeError:
                        pass
    except Exception:
        pass
    return seen


def log_blockage(task: dict):
    """Record a blockage detection to avoid duplicate handling."""
    entry = {
        "task_id": task["id"],
        "title": task.get("title", ""),
        "assignee": task.get("assignee", ""),
        "status": task.get("status", ""),
        "detected_at": datetime.now(timezone.utc).isoformat(),
    }
    Path(BLOCKAGE_LOG).parent.mkdir(parents=True, exist_ok=True)
    with open(BLOCKAGE_LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")


def main():
    db_path = get_db_path()
    if not db_path:
        print("NO_KANBAN_DB: no kanban database found")
        return

    blocked = get_blocked_tasks(db_path)
    if not blocked:
        print("NO_BLOCKED_TASKS: kanban board is clean")
        return

    seen = load_blockage_log()
    new_blockages = [t for t in blocked if t["id"] not in seen]

    if not new_blockages:
        print(f"NO_NEW_BLOCKAGES: {len(blocked)} blocked but all previously seen")
        return

    print(f"BLOCKAGES_FOUND: {len(new_blockages)} new blocked tasks")

    # Output structured data for the cron agent to act on
    report = {
        "new_blockages": new_blockages,
        "total_blocked": len(blocked),
        "db_path": db_path,
    }

    for task in new_blockages:
        log_blockage(task)
        print(f"  BLOCKED: {task['id']} — {task.get('title', 'no title')} (assignee: {task.get('assignee', 'unassigned')})")

    # Output the JSON report for the cron agent
    print("\n--- BLOCKAGE_REPORT_JSON ---")
    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
