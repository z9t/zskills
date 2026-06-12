# qmd Installation on macOS Without Homebrew

qmd is `@tobilu/qmd` — Quick Markdown Search with hybrid BM25 + vector + LLM reranking.

## Install via nvm + npm (no homebrew needed)

```bash
# Install nvm
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"

# Install Node.js
nvm install 22

# Install qmd
npm install -g @tobilu/qmd
```

## Collection Setup

```bash
qmd collection add <name> ./path/to/markdown
qmd status          # verify index
qmd embed           # generate vector embeddings (skip with --no-rerank on CPU)
qmd search "query" -c <name>  # BM25 search (fast, works without embeddings)
```

## Key Commands

- `qmd search <query>` — full-text BM25 (no LLM needed)
- `qmd query <query>` — hybrid with auto expansion + reranking
- `qmd vsearch <query>` — vector similarity only
- `qmd mcp` — start MCP server (stdio) for agent integration
- `qmd collection add/list/remove` — manage indexed folders

## No Embeddings Fallback

On CPU-only machines (e.g. Raspberry Pi, older Macs), skip `qmd embed`.
Use `qmd search` (BM25) or `qmd query --no-rerank`. Both work without GPU.

## Index Location

`~/.cache/qmd/index.sqlite` — migrated if needed.
