# qmd — Local Knowledge Base Search for Hermes

qmd is a local hybrid search engine (BM25 + vector + reranker) that indexes
markdown documents and makes them searchable via MCP tools in Hermes.

## Install

```bash
npm install -g @tobilu/qmd
```

If you get EACCES on global install, redirect the npm prefix:
```bash
npm config set prefix ~/.npm-global
# Add to shell config:
echo 'export PATH="$HOME/.npm-global/bin:$PATH"' >> ~/.zshrc
```

## Register as MCP Server in Hermes

```bash
hermes mcp add qmd --command qmd --args 'mcp'
# Answer Y to enable 4 tools: query, get, multi_get, status
```

This adds to `config.yaml`. After `/reset`, the tools `mcp_qmd_query`,
`mcp_qmd_get`, `mcp_qmd_multi_get`, `mcp_qmd_status` are available.

## Add Collections

```bash
qmd collection add ~/notes --name notes
qmd collection add ~/code --name code
# List:
qmd collection list
```

qmd indexes `**/*.md` by default, skipping .git, node_modules, binaries.

## Context Descriptions (Improves Search Quality)

```bash
qmd context add qmd://notes "Personal notes, ideas, and journal entries"
qmd context add qmd://code "Coding projects, scripts, and libraries"
```

## Generate Embeddings

```bash
qmd embed
```

First run auto-downloads 3 GGUF models (~2GB): embeddinggemma-300M,
qwen3-reranker-0.6B, qmd-query-expansion-1.7B. Subsequent runs are
incremental.

## Models are cached at

```
~/.cache/qmd/models/
```

## Search Patterns

| Command | Speed | Quality |
|---|---|---|
| `qmd search "query"` | ~0.2s | BM25 keyword only |
| `qmd vsearch "query"` | ~3s | Semantic vector |
| `qmd query "query"` | ~2-19s | Hybrid + reranking (best) |
| `qmd query --collection code "query"` | scoped | Filter to one collection |

## Pitfalls

- **MCP connection fails on first add.** Models download on first
  `qmd query` call — the MCP server can't start until models are
  present. Run `qmd status` first; models download on demand.
  Re-run `hermes mcp test qmd` after models are downloaded.
- **`hermes mcp add` mangles JSON array args.** If you pass
  `--args '["mcp"]'`, it stores `'["mcp"]'` as a single string.
  Pass `--args 'mcp'` instead (bare string, no array wrapper).
- **Disk space.** 3 GGUF models are ~2GB. Factor this in.
- **`hermes` not in PATH for background processes.** Terminal
  background processes and cron jobs use a minimal PATH. Always
  use `PATH="$HOME/.npm-global/bin:$PATH"` when calling qmd
  from scripts or non-interactive contexts.
