# Remote Config Writing via Local→SCP

Writing structured config files (JSON, YAML) to remote machines via SSH heredocs
is error-prone. Shell escaping, variable interpolation, and quote nesting
conspire to silently corrupt configs even when they look right in the command
string. This reference describes the reliable alternative.

## The Pattern

Write the config locally using a tool that guarantees correct formatting, then
SCP it to the remote:

```
Local machine                     Remote machine
     │                                │
     │  write_file(/tmp/config.yaml)  │
     │  or                            │
     │  Python json.dump() / yaml     │
     │                                │
     │  scp /tmp/config.yaml remote:  │
     │  ──────────────────────────→   │
     │                                │
     │  ssh remote 'cp /tmp/config    │
     │    ~/.hermes/profiles/... '    │
     │  ──────────────────────────→   │
     │                                │
```

## Python is Better Than Shell for Config Generation

When the config includes dynamic values (API keys, hostnames, model names),
write it with Python:

```python
import json

config = {
    "server": {"host": "127.0.0.1", "port": 1933},
    "vlm": {
        "provider": "minimax",
        "api_key": api_key,  # variable interpolation, safe
        "model": "MiniMax-M2.7",
    },
}

with open('/tmp/config.json', 'w') as f:
    json.dump(config, f, indent=2)

# Then scp + cp on remote
```

This avoids:
- Shell variable expansion (`$HOME`, `$PATH`, `${var}`)
- JSON quote escaping inside shell strings
- Accidental special-character interpretation (`\n`, `\t`, `*`)
- YAML indentation being eaten by heredoc trimming

## When You MUST Use a Heredoc

If you can't write locally first (agent sandbox limitations), use:

```bash
ssh host 'cat > /tmp/config.yaml << \'ENDOFFILE\'
content here
ENDOFFILE
'
```

Important rules:
1. Quote the END token: `\'ENDOFFILE\'` — this prevents variable expansion
2. Put the heredoc body AFTER the `<<` marker, with no leading whitespace
3. Close the END token at column 0 (no indentation)
4. Test with a simple case first: `echo "hello" | ssh host 'cat > /tmp/test'`
5. For inline JSON, always generate with Python rather than typing the JSON
   string directly in bash

## Verification

After writing a config file to a remote, always verify:

```bash
ssh host 'wc -c /path/to/config.yaml'
ssh host 'head -5 /path/to/config.yaml'
```

Check file size is non-zero and the first few lines look structurally correct.
If the config was truncated or left as an empty file, the ssh heredoc probably
failed silently.
