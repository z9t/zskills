---
name: notebooklm-integration
description: Set up and use Google NotebookLM via CLI (nlm) and MCP server. Auth flow, credential sharing between environments, notebook creation, source management.
version: 1.0.0
author: Seek
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [notebooklm, google, knowledge-base, mcp, docs]
    related_skills: [native-mcp]
---

# NotebookLM Integration

Set up Google NotebookLM for programmatic access via the `nlm` CLI and `notebooklm-mcp` server.

## Installation

```bash
pip install notebooklm-mcp-cli
```

Installs both `nlm` (CLI) and `notebooklm-mcp` (MCP server).

## Auth

### First-time auth (browser-based)

```bash
nlm login
```

Opens Google Chrome to sign in. This saves credentials to `~/.notebooklm-mcp-cli/profiles/default/cookies.json`.

### Auth from sandboxed environments

If you're running in a Hermes sandbox (separate $HOME), the sandbox has its own `~/.notebooklm-mcp-cli/` directory. Copy credentials from the real home:

```python
import shutil
source = "/Users/max/.notebooklm-mcp-cli"
target = "/Users/max/.hermes/profiles/seek/home/.notebooklm-mcp-cli"
if os.path.exists(target):
    shutil.rmtree(target)
shutil.copytree(source, target)
```

Verify with: `nlm login --check`

### Check auth status

```bash
nlm login --check
# Expected output: ✓ Authentication valid! Account: whatsmikedoing@gmail.com
```

## MCP Server Setup

### Auth from sandbox environments FIRST

Before setting up the MCP server, credentials must exist in the sandbox. If already authed in your real terminal:

```python
import shutil, os
source = "/Users/max/.notebooklm-mcp-cli"
target = "/Users/max/.hermes/profiles/seek/home/.notebooklm-mcp-cli"
if os.path.exists(target):
    shutil.rmtree(target)
shutil.copytree(source, target)
```

Verify: `nlm login --check` → should show account and notebook count.

### Direct MCP config (recommended)

The MCP binary is `notebooklm-mcp`, NOT `nlm mcp`. It needs the **full absolute path** because background Hermes processes have a filtered PATH.

```bash
# Find the binary first
which notebooklm-mcp
# e.g. /opt/homebrew/Caskroom/miniforge/base/envs/ai/bin/notebooklm-mcp

# Add MCP server — do NOT use --args with empty arrays (creates mangled YAML)
echo "y" | hermes mcp add notebooklm --command /opt/homebrew/Caskroom/miniforge/base/envs/ai/bin/notebooklm-mcp
```

**Key points:**
- Use the **absolute path** to notebooklm-mcp.
- Omit the `--args` flag entirely when there are no arguments (using `--args '[]'` creates mangled `- '[]'` YAML).
- The connection test may fail silently (timeout). Pipe `echo "y"` to save the config anyway.
- After saving, test with `hermes mcp test notebooklm`.

### Server transport

- **stdio** (default): `notebooklm-mcp` — spawns as subprocess, communicates over stdin/stdout.
- **HTTP** (for testing/debugging): `notebooklm-mcp --transport http --port 8100` — serves MCP over HTTP at `http://127.0.0.1:8100/mcp`. Useful for curl tests.

### After auth + config

Once auth is valid and MCP server is configured (/reset to reload tools), Hermes exposes 39 tools for NotebookLM:
- `notebook_create`, `notebook_list`, `notebook_get`, `notebook_delete`
- `source_add` (supports URL, text, Google Drive, local file)
- `notebook_query`, `cross_notebook_query`
- `studio_create` (audio, video, infographic, slides)
- `download_artifact`, `export_artifact`

## CLI Usage

### Create a notebook

```bash
nlm notebook create "Notebook Name"
# ID returned for use in subsequent commands
```

### Add sources

```bash
# Local file
nlm source add "<notebook-id>" --file "/path/to/file.md"

# URL
nlm source add "<notebook-id>" --url "https://example.com/doc"
```

### Add multiple files

Iterate over files in a directory and add each one:

```bash
for f in /path/to/dir/*.md; do
    nlm source add "<notebook-id>" --file "$f"
done
```

### Check notebooks

```bash
nlm notebook list
nlm notebook get "<notebook-id>"  # Shows sources, source_count
```

## Troubleshooting: source add failures

When `nlm source add` or the MCP source add tool returns "Could not add source" for all methods (text, file, URL), despite auth being valid:

1. **Restart the MCP server on z9t-hub** — the server can enter a state where source additions are rejected. It's at port 8028 behind the proxy at :18028
2. **Refresh auth** via MCP tool: `mcp_notebooklm_refresh_auth` or `nlm login --check` then refresh
3. **Update the nlm CLI**: `pip install --upgrade notebooklm-mcp-cli`
4. Try again — the restart alone usually resolves it

If a specific notebook rejects sources while others work, the issue is per-notebook (possibly a quota or limit). Create a new notebook and add sources there instead.

## Limits

- **50 sources per notebook** — combine multiple small docs into one before uploading
- **File size**: individual files over ~50MB may fail to upload
- **Source types**: markdown, PDF, text, URLs, Google Drive files

## Grouping docs for NotebookLM

When you have more than 50 source files for a single topic, group them by category and concatenate into fewer combined files:

```python
groups = {
    "01-topic-group": ["file1.md", "file2.md", ...],
    "02-another-group": ["file3.md", "file4.md", ...],
}
for name, files in groups.items():
    combined = []
    for f in files:
        with open(f) as fh:
            combined.append(fh.read())
    with open(f"combined/{name}.md", "w") as fh:
        fh.write("\\n---\\n".join(combined))
```

This keeps you under the 50-source limit while keeping content organized.

## One notebook per category (paper collections)

For large document collections (e.g., AI research papers organized by category), create one notebook per folder rather than trying to fit everything into one:

```bash
# Create notebooks
nlm notebook create "AI Papers: Category Name"

# Upload all files from that category folder
for f in /path/to/category/*.pdf; do
    nlm source add "<notebook-id>" --file "$f"
done
```

Skip files over ~50MB which may fail to upload. Keep notebook titles consistent so they group together in the NotebookLM UI (e.g., "AI Papers: Evaluation Benchmarks", "AI Papers: Agent Frameworks").

## Related

- Hermes docs at `/Users/max/know/hermes-ref/combined/` — 13 combined files across CLI, architecture, guides, plugins, providers
- AI papers at `/Users/max/know/max_knowall/AI_Research/Papers/` — organized by category for per-category notebooks
