# Writing Utility Scripts for Hermes

Patterns and pitfalls for utility scripts that run under Hermes (interactively
or via cron).

## Path Resolution Pitfall

**Do NOT use `Path.home()` or `os.path.expanduser("~")`.** Inside Hermes
terminal the home resolves to the container/sandbox directory
(`~/.hermes/profiles/<name>/home/`), not the host user home. Scripts that
write files to `~` will land in the container, invisible to the host.

**Use explicit absolute paths instead:**

```python
# WRONG — resolves to container home
DB_PATH = Path.home() / ".hermes" / "scripts" / "data.json"

# RIGHT — explicit host path
DB_PATH = Path("/Users/max/.hermes/scripts/data.json")
```

If you must be portable, resolve from the profile's `.env` file directly
at known host paths:

```python
for env_path in [
    Path("/Users/max/.hermes/.env"),
    Path("/Users/max/.hermes/profiles/seek/.env"),
]:
    if env_path.exists():
        ...
```

The `HERMES_HOME` env var (if set) points to the host `.hermes` directory
and is a safer fallback than `~`.

## API Key Resolution

Standard pattern for resolving API keys across multiple sources:

```python
def resolve_key(env_var):
    """Resolve an API key: env var → .env files → macOS keychain."""
    # 1. Environment variable
    key = os.environ.get(env_var, "")
    if key and len(key) > 10:
        return key

    # 2. Try .env files at known host paths
    for env_path in [
        Path("/Users/max/.hermes/.env"),
        Path("/Users/max/.hermes/profiles/seek/.env"),
    ]:
        try:
            if env_path.exists():
                for line in env_path.read_text().splitlines():
                    if line.startswith(env_var + "="):
                        val = line.split("=", 1)[1].strip()
                        if len(val) > 10:
                            return val
        except (PermissionError, OSError):
            continue

    # 3. macOS keychain (fallback)
    try:
        r = subprocess.run(
            ["security", "find-generic-password", "-s", service_name, "-w"],
            capture_output=True, text=True, timeout=5
        )
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    except Exception:
        pass

    return ""
```

`len(key) > 10` guards against picking up empty or placeholder values.

## Script Placement

Put scripts in `~/.hermes/scripts/`. This is the convention and they're
accessible from both interactive sessions and cron jobs.

## Cron Job Integration

Scripts destined for cron should:

1. **Support `--json`** for structured output that an agent can parse
2. **Support `--quiet`** for healthy-state silence (only output on issues)
3. **Exit non-zero on problems** so cron can detect failures
4. **Be self-contained** — no stdin, no interactive prompts

Example cron job prompt:

```
Run `python3 /Users/max/.hermes/scripts/check_balances.py` and report the
results. If any provider has low balance (<10%), highlight it prominently.
If all balances are healthy, just give a brief summary.
```

Wire up with:

```
cronjob(action='create', name='Daily API check',
        schedule='0 9 * * *', prompt='...', deliver='origin')
```

## Existing Scripts

| Script | Purpose |
|--------|---------|
| `check_balances.py` | Check API balances across DeepSeek/OpenRouter/xAI/Moonshot |
| `discover_models.py` | Scan OpenRouter for free models, maintain manifest |
| `process_inbox.py` | Ingest paper references from inbox folder (supports `--sync-db`) |
| `corpus.py` | Paper library CLI: search, rebuild, serve (FTS5) |
| `daily-papers.py` | Daily arXiv paper downloader |
| `chat_topic_scanner.py` | Extract research topics from chat logs, search arXiv |
| `import-books-folder.py` | Import books from filesystem into library.json |
| `daily-enrich-and-sync.py` | Enrich book metadata from OL/GB/Anna's/IA/Gutenberg |

## Provider API Quirks

### DeepSeek Balance Endpoint

`GET https://api.deepseek.com/user/balance` returns:

```json
{
  "is_available": true,
  "balance_infos": [
    {
      "currency": "USD",
      "total_balance": "20.33",
      "granted_balance": "0.00",
      "topped_up_balance": "20.33"
    }
  ]
}
```

Key: `total_balance` is the **remaining balance in dollars** (not cents).
No `consumed_balance` field exists — calculate it as `topped_up + granted - total`.
The API may return multiple currencies — aggregate across all `balance_infos` entries.

### OpenRouter Models Endpoint

`GET https://openrouter.ai/api/v1/models` is **public** — no auth header needed.
Free models have `pricing.prompt == "0"` AND `pricing.completion == "0"` (string
comparison, not numeric — use `float()` with try/except).
