# Claude Desktop Conversation Capture via MITM Proxy

Capture Claude Desktop conversations in real-time by intercepting HTTPS API
traffic between the Electron app and Anthropic's servers.

## How It Works

Claude Desktop uses Chromium under the hood. By launching it with
`--ignore-certificate-errors` and a local MITM proxy, the proxy decrypts
API traffic and logs conversation data.

```
Claude Desktop ──HTTPS──► mitmproxy (decrypt + log) ──► api.anthropic.com
```

## Setup

1. Install mitmproxy: `brew install mitmproxy`
2. Trust the CA cert: `sudo security add-trusted-cert -d -p ssl -k /Library/Keychains/System.keychain ~/.mitmproxy/mitmproxy-ca-cert.pem`
3. Launch with capture script: `mitmdump -s capture_proxy.py --listen-port 8080`

## Launch Flags

```
/Applications/Claude.app/Contents/MacOS/Claude \
  --ignore-certificate-errors \
  --proxy-server=http://localhost:8080 \
  --user-data-dir=/tmp/claude-capture-profile
```

The `--user-data-dir` creates an isolated profile — prevents contamination
of the real Claude profile and is deleted on exit.

## Target Endpoints

- `POST https://api.anthropic.com/v1/messages` — chat completions with full message array
- `POST https://api.openai.com/v1/chat/completions` — ChatGPT (future)
- `POST https://chatgpt.com/backend-api/conversation` — ChatGPT web (future)

## mitmproxy Addon Pattern

```python
from mitmproxy import http

def request(flow: http.HTTPFlow):
    """Capture user messages from outgoing requests."""
    if "api.anthropic.com/v1/messages" in flow.request.pretty_url:
        body = json.loads(flow.request.content)
        messages = body.get("messages", [])
        # Extract last user message

def response(flow: http.HTTPFlow):
    """Capture assistant responses from incoming responses."""
    if "api.anthropic.com/v1/messages" in flow.request.pretty_url:
        body = json.loads(flow.response.content)
        # Extract assistant content, model, usage
```

Store captured conversations as `.jsonl` files grouped by conversation ID.

## Security

- Proxy listens on 127.0.0.1 only — not network-accessible
- `--ignore-certificate-errors` is per-session, not permanent
- Temp Chrome profile deleted on exit (unless --keep-profile)
- Only run during intentional capture sessions

## Extends to Other Apps

Same pattern works for any Electron-based LLM app:
- ChatGPT Desktop → intercept `api.openai.com`
- Codex → intercept Codex API endpoints
- Copilot → intercept GitHub API

## Limitations

- Cannot capture conversations from before proxy was set up
- Requires re-authentication each session (cookies expire)
- Streaming responses require careful extraction
- Some apps may pin certificates (harder to MITM)
