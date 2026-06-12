# qmd Local Knowledge Base Setup

qmd (`@tobilu/qmd`) is a local search engine that indexes markdown files using
BM25, vector search (GGUF local models), and LLM reranking. It runs as a CLI
tool and exposes an MCP server for Hermes integration.

## Installation

```bash
# Install globally (use --prefix to avoid sudo)
npm config set prefix ~/.npm-global
npm install -g @tobilu/qmd

# Add to PATH
export PATH="$HOME/.npm-global/bin:$PATH"
```

First run auto-downloads 3 GGUF models (~2GB total):
- `embeddinggemma-300M-Q8_0` (~300MB)
- `qwen3-reranker-0.6b-q8_0` (~640MB)
- `qmd-query-expansion-1.7B` (~1.1GB)

## MCP Server Integration (Hermes)

Add to `~/.hermes/config.yaml` under `mcp_servers`:

```yaml
mcp_servers:
  qmd:
    command: qmd
    args:
      - mcp
    timeout: 30
    connect_timeout: 45
```

Or via the CLI:

```bash
echo "y" | hermes mcp add qmd --command qmd --args 'mcp'
```

This registers 4 tools: `mcp_qmd_search`, `mcp_qmd_vsearch`, `mcp_qmd_query`,
`mcp_qmd_get`, `mcp_qmd_status`.

**Note:** On first MCP connection, models are cold (~19s). Once warm, queries
are fast (~2-3s).

## Collections

Add directories to index:

```bash
qmd collection add ~/notes --name notes
qmd collection add ~/Code --name code
qmd collection add ~/Documents/Code --name docs-code
```

Add context descriptions for better retrieval:

```bash
qmd context add qmd://notes "Personal notes, ideas, and research"
qmd context add qmd://code "Coding projects and scripts"
```

Generate vector embeddings:

```bash
qmd embed
```

Re-run after adding new documents. Existing embeddings are cached (only new
docs get processed). ~31k chunks from ~11k files takes ~30 min on Apple Silicon.

## Search Modes

| Command | Speed | Quality |
|---|---|---|
| `qmd search "query"` | ~0.2s | BM25 keyword (no models) |
| `qmd vsearch "query"` | ~3s | Semantic vector (1 model) |
| `qmd query "query"` | ~2-3s warm | Hybrid + reranking (all 3 models) |
| `qmd get <docid>` | instant | Full document content |

Scope to a collection: `qmd search "query" --collection notes`

## Remote Sync Pattern (z9t-hub know folder)

When the knowledge base lives on a remote machine, use rsync + a Hermes cron job:

```bash
# Manual sync (exclude large data dirs)
rsync -avz --delete \
  --exclude='hdd_data_mine' --exclude='__pycache__' \
  z9t-hub:~/know/ /Users/max/.local/share/z9t-know/

# Add as qmd collection
qmd collection add /Users/max/.local/share/z9t-know --name z9t-know

# Re-embed
qmd embed
```

**Cron pattern** (every 2 hours via Hermes cronjob tool):

```yaml
schedule: every 2 hours
prompt: |
  SSH to z9t-hub, rsync ~/know/ to /Users/max/.local/share/z9t-know/
  (exclude hdd_data_mine), then run qmd collection add and qmd embed.
toolsets: [terminal, file]
```

## Status Check

```bash
qmd status
```

Shows: index size, documents count, vector count, pending embeddings, model
info, collection list with file counts.

## CPU-Only Deployment (QMD_FORCE_CPU=1)

Set `QMD_FORCE_CPU=1` or pass `--no-gpu` to bypass CUDA/Vulkan/Metal probing
entirely and run all inference via node-llama-cpp on CPU. This works
technically but performance depends heavily on the CPU generation.

### Measured Performance on z9t-hub (i7-4870HQ, 4C/8T @ 2.50GHz, 16GB RAM, no GPU)

| Operation | Latency | Notes |
|---|---|---|
| `qmd search` (BM25 only) | ~10ms | No model needed. Instant. |
| `qmd embed` (first run) | Model load 5-10min, partial progress in 600s | embeddinggemma-300M on CPU, sequential only |
| `qmd query` (hybrid, cold) | ~5 min total | 276s query expansion + 10.5s query embedding |
| Model download (embeddinggemma-300M) | 6s (~22MB/s) | 319MB from HuggingFace |
| Model download (qmd-query-expansion-1.7B) | 58s (~22MB/s) | 1.28GB from HuggingFace |
| Embed throughput (CPU, sequential) | ~10-20 chunks/min | Parallel contexts disabled on CPU |

**Verdict:** QMD_FORCE_CPU=1 works but 5+ minute query latency is impractical
for agent use on pre-Apple-Silicon or pre-AVX-512 hardware. Only consider
hybrid search on CPU if you keep a long-lived MCP daemon running
(`qmd mcp --http --daemon`) so models stay warm across requests.

### Quick Health Check on a Target Machine

```bash
# Check GPU
nvidia-smi || echo "No CUDA GPU"

# Check CPU and available RAM
nproc
free -h

# Check qmd health
QMD_FORCE_CPU=1 qmd doctor

# Verify BM25 search works (ALWAYS fast)
qmd search "test query" -c <collection> -n 3

# Test hybrid query with timing (will be slow on CPU)
time QMD_FORCE_CPU=1 qmd query "test query" -c <collection> -n 3 --no-rerank
```

## Embedding Feasibility Assessment

Before committing to vector search on a machine, evaluate:

1. **GPU available** — `nvidia-smi` (CUDA) or Metal/Vulkan. No GPU = BM25 default.
2. **CPU generation** — Haswell/Broadwell (2014) era struggles. Apple Silicon
   (M1+) or modern x86 (Zen 3+, Alder Lake+) are viable for CPU hybrid.
3. **RAM available** — ~2GB for models + 4-8GB working mem. Need 6GB+ free.
4. **Document type** — Technical docs (API refs, configs, error codes) work
   great with BM25. Prose-heavy or conversational docs benefit more from vectors.
5. **Dataset size** — Under ~500 small docs (<10MB), BM25 is usually sufficient.
   Over ~1000 docs, vector search adds measurable value.
6. **Acceptable latency** — <1s = BM25 only. 5-30s = hybrid on CPU feasible
   with daemon mode.

### Rule of thumb

> For 413 technical markdown docs (6.8MB total) on a 2014-era CPU with no GPU,
> BM25-only is the right choice. The terminology is specific enough that
> keyword search matches well (77-92% scores), and 5-minute query latency
> would cripple any agent workflow.

## Index Portability (Build on GPU, Serve on CPU)

The qmd index is a single SQLite file at `~/.cache/qmd/index.sqlite`. It is
**portable between machines** — build embeddings on a GPU machine, then serve
the same index on a CPU-only node.

### Deployment Pattern

```bash
# 1. On GPU machine: build the full index
rsync -avz user@cpu-node:~/know/ ~/remote-know/
qmd collection add ~/remote-know --name fleet-docs
qmd update
qmd embed                                            # Fast on GPU (<1 min)
qmd status                                           # Vectors: all embedded ✓

# 2. Copy index to CPU machine
rsync -avz ~/.cache/qmd/index.sqlite \
  user@cpu-node:~/.cache/qmd/index.sqlite

# 3. On CPU machine: configure same collection
qmd collection add /same/path/to/docs --name fleet-docs

# 4. Vector lookup works from stored embeddings (no inference needed)
qmd vsearch "query" -c fleet-docs                    # Uses pre-computed vectors

# 5. Or serve MCP from the GPU machine permanently
qmd mcp --http --daemon --port 8181                  # Keep warm on fast hardware
```

**Caveats:**
- Embeddings are model-specific. Changing the embedding model requires
  `qmd embed -f` to re-embed everything.
- FTS5 (BM25) index is always portable and needs zero model inference.
- If filesystem paths differ, you must add the collection with the correct
  local path. The vector store references documents by content hash, not path,
  so vectors survive path migration.

## Pitfalls

- **Home directory is too large to index.** node_modules, .git, .cache, config
  files, SSH keys all create noise. Be selective — point at specific project
  or knowledge directories.
- **Model download is ~2GB.** Ensure enough disk space before first `qmd embed`.
- **GPU OOM on Linux without GPU.** On z9t-hub (no GPU), the embedding model
  fails with `vk::CommandBuffer::end: ErrorOutOfDeviceMemory`. BM25 keyword
  search still works; vector search needs a GPU-enabled machine.
- **Session expiry on long embeddings.** Large collections can hit model session
  timeout (~30 min). Chunks that fail due to expiry are retried; run `qmd embed`
  again to pick up stragglers.
- **MCP server may connect but show no tools.** If `hermes mcp test` fails but
  the server is running, check that args aren't mangled (e.g. `'[\"mcp\"]'` instead
  of `- mcp` in the YAML).
- **Embedding models are not thread-safe.** Only one `qmd embed` at a time.
- **Stale background processes accumulate.** If `qmd embed` or `qmd mcp` is
  killed or errors out, background node processes may persist. Each holds the
  GGUF model in memory (~500MB each). Check and kill before retrying:
  ```bash
  ps aux | grep 'qmd.*embed\|qmd.*mcp' | grep -v grep
  kill -9 $(ps aux | grep 'qmd.js embed\|qmd.js mcp' | grep -v grep | awk '{print $2}')
  ```
- **Model loading on CPU is silent and slow.** The process may produce no stdout
  for 5-10 minutes while loading the GGUF file. It is not hung — check `top`:
  RES memory growing steadily indicates active model loading.
- **Multiple concurrent embed processes compete for RAM.** With 16GB total and
  each using ~500MB, 4+ concurrent processes exhaust RAM. Always kill stale
  processes before starting a new embed. A single `kill -9` pass may not catch
  all — repeat until `ps aux | grep qmd.js | grep embed` shows zero.
- **Paths may differ between $HOME/.local/bin and $PATH.** On a fresh npm global
  install, the `qmd` binary lands at `$HOME/.local/bin/qmd` but that directory
  may not be in the non-interactive SSH session PATH. Use the full path or
  `export PATH=$HOME/.local/bin:$PATH` in the command string.
