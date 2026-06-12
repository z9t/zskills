#!/usr/bin/env python3
"""Search Hermes sessions by keyword. Usage: hermes-session-search <query>"""
import sqlite3, sys, datetime
from pathlib import Path

db_path = Path("/Users/max/.hermes/profiles/seek/state.db")
query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""

conn = sqlite3.connect(str(db_path))
conn.row_factory = sqlite3.Row
cur = conn.cursor()

if query:
    cur.execute("""
        SELECT DISTINCT s.id as sid, s.started_at, s.title, s.message_count,
               substr(m.content, 1, 120) as preview
        FROM sessions s
        JOIN messages m ON s.id = m.session_id
        WHERE m.rowid IN (SELECT rowid FROM messages_fts WHERE messages_fts MATCH ?)
        ORDER BY s.started_at DESC
        LIMIT 30
    """, (query,))
else:
    cur.execute("""
        SELECT id as sid, started_at, title, message_count FROM sessions
        ORDER BY started_at DESC LIMIT 20
    """)

rows = cur.fetchall()
if not rows:
    print(f"No sessions matching: {query}")
    sys.exit(0)

for r in rows:
    ts = ""
    if r["started_at"]:
        ts = datetime.datetime.fromtimestamp(r["started_at"]).strftime("%b %d %H:%M")
    title = (r["title"] or "—")[:60]
    sid = r["sid"][:25]
    print(f"{ts:16s} {sid:30s} {title}")
