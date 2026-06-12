# Bulk Yahoo IMAP Archive Download

When Himalaya CLI isn't available or you need bulk header-only downloads for context analysis, use Python's `imaplib` directly.

## Yahoo-specific settings

```
IMAP: imap.mail.yahoo.com:993 (SSL)
SMTP: smtp.mail.yahoo.com:587 (STARTTLS)
```

Yahoo requires an app-specific password, not the account password. Generate at Yahoo Account Security → App Passwords.

## Bulk download pattern

```python
import imaplib, json

conn = imaplib.IMAP4_SSL("imap.mail.yahoo.com", 993)
conn.login("user@yahoo.com", "app_password")

# List all folders
status, mailboxes = conn.list()

for mailbox in mailboxes:
    name = mailbox.decode().split(' "/" ')[-1].strip('"')
    conn.select(f'"{name}"', readonly=True)
    status, msgs = conn.search(None, "ALL")
    ids = msgs[0].split()
    
    # Download in batches of 100
    for i in range(0, len(ids), 100):
        batch = ids[i:i+100]
        status, data = conn.fetch(
            ",".join(id.decode() for id in batch),
            "(BODY[HEADER.FIELDS (FROM SUBJECT DATE)])"
        )
        # Save batch to JSON

conn.logout()
```

## Rate limits

- Yahoo IMAP limits to ~10,000 messages per session for listing
- To get more: reconnect and search by date ranges
- Space requests 0.5s apart to avoid throttling
- For full bodies: use `BODY[TEXT]` instead of `BODY[HEADER.FIELDS...]` but expect much larger downloads

## Pitfalls

- Yahoo's folder list includes special folders (Bulk, Trash, Draft) — filter if only want real mail
- Folder names with special characters need quoting: `conn.select('"Sent Messages"', readonly=True)`
- Session drops after ~10 minutes of inactivity — reconnect if doing large downloads
- App passwords are 16 chars — if shorter, you have the account password not the app password
