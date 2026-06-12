# Yahoo Full Archive Download Pattern

How to download a complete Yahoo email archive (all folders, all messages) via IMAP using Python's imaplib. Proven with a 10-year archive (2015-2026, 13,854+ messages across 12 folders).

## Credentials

Yahoo requires an app-specific password. Generate at Yahoo Account Security → App Passwords.

```python
HOST = "imap.mail.yahoo.com"
PORT = 993
USER = "username@yahoo.com"
PASS = "app-specific-password"
```

## Download Phases

### Phase 1: Header-only scan (all folders, all messages)

Get folder list, then fetch headers (FROM, SUBJECT, DATE) for every message. This gives you a lightweight inventory (~12MB for 14k messages) without downloading bodies.

```python
import imaplib, json, time

conn = imaplib.IMAP4_SSL(HOST, PORT)
conn.login(USER, PASS)

# Get all folders
status, mailboxes = conn.list()
folders = [mb.decode().split(' "/" ')[-1].strip('"') for mb in mailboxes]

batch = []
for folder in folders:
    conn.select(f'"{folder}"', readonly=True)
    status, msgs = conn.search(None, "ALL")
    msg_ids = msgs[0].split()
    
    for i in range(0, len(msg_ids), 100):
        batch_ids = msg_ids[i:i+100]
        status, data = conn.fetch(
            ",".join(id.decode() for id in batch_ids),
            "(BODY[HEADER.FIELDS (FROM SUBJECT DATE)])"
        )
        for item in data:
            if isinstance(item, tuple) and item[1]:
                batch.append({
                    "folder": folder,
                    "headers": item[1].decode("utf-8", errors="replace")[:2000]
                })
        time.sleep(0.5)  # Yahoo rate limit
    
    # Save incrementally every 5000
    if len(batch) >= 5000:
        with open(f"emails-{folder}-batch.json", "w") as f:
            json.dump(batch, f)
        batch = []

# Yahoo inbox limit: only returns 10,000 per session. If more exist,
# reconnect and use FETCH with sequence numbers 10001:20000, etc.
```

### Phase 2: Full-body extraction (Sent folder)

The Sent folder contains outgoing messages — the richest context. Download full bodies:

```python
conn.select('"Sent"', readonly=True)
status, msgs = conn.search(None, "ALL")
sent_ids = msgs[0].split()

sent_batch = []
for i in range(0, min(len(sent_ids), 2000), 50):
    batch_ids = sent_ids[i:i+50]
    status, data = conn.fetch(
        ",".join(id.decode() for id in batch_ids),
        "(BODY[TEXT] BODY[HEADER.FIELDS (FROM SUBJECT DATE TO)])"
    )
    for item in data:
        if isinstance(item, tuple) and item[1]:
            sent_batch.append({
                "raw": item[1].decode("utf-8", errors="replace")[:5000]
            })
    time.sleep(0.3)
```

### Phase 3: Inbox overflow (messages beyond 10,000)

Yahoo's IMAP SEARCH only returns 10,000 results. To get older messages, use FETCH with explicit sequence numbers:

```python
conn.select('"Inbox"', readonly=True)
# Messages 10001-20000
status, data = conn.fetch("10001:20000", "(BODY[HEADER.FIELDS (FROM SUBJECT DATE)])")
```

## Rate Limiting

- Sleep 0.3-0.5 seconds between batch fetches
- Yahoo's 10,000 message SEARCH limit is per-session — reconnect for more
- If you get disconnected, wait 30s before reconnecting

## Storage

Save to durable storage (not /tmp). For large archives, use an external drive:

```python
DEST = "/Volumes/T5/Dad/yahoo-emails"
os.makedirs(DEST, exist_ok=True)
```

## Results (May 2026)

- 13,854 messages across 12 folders (Inbox: 10,000+, Sent: 2,215, Bulk: 251, Drafts: 100, Notes: 20, Trash: 2)
- Date range: 2015-2026 (10+ years)
- Total archive size: ~12MB (headers only), ~25MB (with Sent bodies)
