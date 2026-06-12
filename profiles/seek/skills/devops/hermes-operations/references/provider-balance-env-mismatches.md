# Provider Balance Script — Environment Variable Mismatches

`check_balances.py` lives at `~/.hermes/scripts/check_balances.py`. It checks
balances across DeepSeek, OpenRouter, xAI (Grok), and Moonshot (Kimi).

## Known Env Var Mismatches (seek profile)

The script's key resolution function (`resolve_key`) looks for these env vars:

| Script checks for | Profile stores as | Status |
|---|---|---|
| `OPENROUTER_API_KEY` | `OPENROUTER_CHAT` (in seek `.env`) | ❌ Mismatch |
| `MOONSHOT_API_KEY` | `KIMI_API_KEY` (in root `.env`) | ❌ Mismatch |
| `DEEPSEEK_API_KEY` | `DEEPSEEK_API_KEY` | ✅ Matches |
| `XAI_API_KEY` | `XAI_API_KEY` | ✅ Matches |

## Why This Matters

The script returns false negatives (401 / "No key configured") for providers
that are actually configured under different variable names. This causes:

1. **False alarms** in cron-delivered balance reports — exit code 1 (error).
2. **Missing data** — OpenRouter credits are never checked.
3. **No actual risk** — these are cosmetic; seek uses DeepSeek as its primary.

## Fix Options

**Option A — Patch `resolve_key` in `check_balances.py`:**
Add fallback key names for each provider. OpenRouter: `OPENROUTER_CHAT`
and `OPENROUTER_EMBED_ONLY`. Moonshot: `KIMI_API_KEY`.

**Option B — Add missing vars to seek `.env`:**
Duplicate `OPENROUTER_API_KEY` and `MOONSHOT_API_KEY` values.

**Option C — Source profile `.env` before running:**
```bash
source ~/.hermes/profiles/seek/.env && python3 ~/.hermes/scripts/check_balances.py
```

## Key Naming Convention (Seek Profile)

- `OPENROUTER_CHAT` — full-featured OpenRouter key for chat/LLM calls
- `OPENROUTER_EMBED_ONLY` — restricted OpenRouter key for embedding costs
- `KIMI_API_KEY` — Moonshot/Kimi API key (not `MOONSHOT_API_KEY`)
- `DEEPSEEK_API_KEY` — standard DeepSeek API key
- `XAI_API_KEY` — standard xAI/Grok API key

## Notes

The script is Python stdlib only (no deps). It also has a macOS Keychain
fallback via `security find-generic-password`. If both env var and keychain
fail, the provider is reported as "No key configured."
