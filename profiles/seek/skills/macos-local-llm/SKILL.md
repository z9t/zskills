---
name: macos-local-llm
description: Install and run Ollama on macOS for local LLM inference — concept grouping, classification, lightweight tasks. Use when setting up a new Mac with local LLM capability, particularly Dr Tim's M2 Mac mini (macdaddy).
triggers: ollama, local llm, llama, concept grouping, small model, local inference
---

# macOS Local LLM — Ollama Setup

## When to Use
- Setting up local LLM on an M-series Mac without sudo
- Running lightweight models for concept grouping, classification, or topic extraction
- User has 24GB RAM (M2) — can run models up to ~13B parameters comfortably

## Installation (no sudo required)
Ollama is already installed on macdaddy via the .app bundle. If not present:
```bash
# Download the app
curl -fsSL https://ollama.com/download/Ollama-darwin.zip -o /tmp/ollama.zip
unzip /tmp/ollama.zip -d /Applications
```

## Start Ollama Server
The binary is inside the app bundle, not in PATH:
```bash
OLLAMA=/Applications/Ollama.app/Contents/Resources/ollama
nohup $OLLAMA serve > /tmp/ollama.log 2>&1 &
```

## Pull a Small Model
```bash
$OLLAMA pull llama3.2:3b   # 2.0GB — good for concept grouping, fast on M2
# Alternatives: phi3:mini (2.3GB), qwen2.5:3b (1.9GB), gemma2:2b (1.6GB)
```

## Test Concept Grouping
```bash
echo "solar battery powerwall energy costs monitoring alerts" | $OLLAMA run llama3.2:3b \
  'Group these into 3-5 conceptual categories. One word per category. No explanation.'
```

## Model Selection by Task
| Task | Model | Size | Reasoning |
|------|-------|------|-----------|
| Concept grouping | llama3.2:3b | 2.0GB | Fast, good at categorisation |
| Text classification | phi3:mini | 2.3GB | Strong at structured output |
| Summarisation | qwen2.5:3b | 1.9GB | Good instruction following |
| General chat | llama3.2:3b | 2.0GB | Balanced |

## Pitfalls
- The install script (`ollama.com/install.sh`) requires sudo for PATH setup — skip it, use the app bundle binary directly
- The binary is at `/Applications/Ollama.app/Contents/Resources/ollama` — not in `/usr/local/bin/`
- Server must be running before pulling models or running inference
- First model pull downloads 2GB — allow 2-5 minutes on dad's network
- M2 with 24GB can run up to ~13B models (llama3.2:3b uses ~3GB at runtime)
- Do NOT use this for production workloads — these are small CPU-bound models
