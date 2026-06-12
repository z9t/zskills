---
name: rag-inference-server-setup
description: "Use when installing, configuring, or troubleshooting local/open-source RAG and inference servers: provider backends, embedding/VLM configuration, native extension builds, OpenAI-compatible APIs, readiness probes, rate limits, and server startup failures."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [rag, inference-server, embeddings, vlm, openai-compatible, native-builds, mlops]
    related_skills: [serving-llms-vllm, llama-cpp, huggingface-hub]
---

# RAG and Inference Server Setup

## Overview

Use this umbrella for local or open-source RAG/inference servers that expose an API and depend on provider backends, embeddings, vector storage, VLMs, native extensions, or readiness probes. The recurring class is **turning a repo into a working server and making startup failures actionable**.

OpenViking-specific details are a labeled subclass here, not a standalone skill.

## When to Use

- Installing an open-source RAG or inference server from source.
- Configuring embedding, VLM, OpenAI-compatible, Ollama, Anthropic, Gemini, MiniMax, OpenRouter, or other provider backends.
- Debugging readiness/health endpoint failures.
- Building native Python/Rust extensions needed by a server.
- Resolving API key/config validator mismatches.
- Separating server liveness from component readiness.

Do not use this for pure model download/quantization unless no server component is involved; use model-serving or quantization skills instead.

## Setup Workflow

1. **Read the server docs and config schema.** Identify required components: storage, vector DB, embeddings, VLM/LLM, host/port, and native bindings.
2. **Install in an isolated Python environment.** Prefer editable install when working from a repo.
3. **Build native extensions with the toolchain expected by Python packaging.** If direct `cargo build`/`make` misses Python linker flags, try `maturin`, `pip wheel`, or the project's documented build backend.
4. **Create a minimal local config.** Start with local storage/vector DB and one known provider.
5. **Keep secrets explicit and safe.** Some validators require `api_key` in config even if the underlying LLM library can read environment variables. Do not print keys.
6. **Start the server in tracked background mode if it will keep running.** Capture logs and port.
7. **Probe liveness and readiness separately.** Liveness means process/API up; readiness may call embeddings or provider APIs and can fail due to rate limits.
8. **Throttle probes that hit providers.** Repeated readiness checks can self-perpetuate rate limits.
9. **Document working config snippets as templates with placeholders, never real keys.**

## Provider Configuration Pattern

Embedding config usually needs provider, model, endpoint/base URL, dimension, and API key:

```json
"embedding": {
  "dense": {
    "provider": "<provider>",
    "model": "<model>",
    "api_key": "REPLACE_WITH_YOUR_KEY",
    "api_base": "<endpoint>",
    "dimension": 1024
  }
}
```

VLM/LLM config may use LiteLLM or OpenAI-compatible routing:

```json
"vlm": {
  "provider": "<provider>",
  "model": "<model>",
  "api_key": "REPLACE_WITH_YOUR_KEY",
  "api_base": "<endpoint>"
}
```

## Native Extension Build Pattern

When Python imports fail because a native extension was not built or cannot link:

- Confirm Python version and architecture match the extension.
- Use the Python packaging build path (`maturin`, `pip install -e`, `pip wheel`) rather than a raw language build when Python symbols are unresolved.
- Install the built wheel into the active environment.
- Re-run the server import/startup path, not just the build command.

## Labeled Subclass: OpenViking

OpenViking is Volcengine's RAG server with vector search, embedding, VLM components, and an OpenAI-compatible API.

Install:

```bash
git clone https://github.com/volcengine/OpenViking.git
cd OpenViking
pip install -e ".[server]"
```

`ragfs-python` on macOS should be built with `maturin`, not raw `cargo build`, if Python framework linker errors appear:

```bash
cd crates/ragfs-python
maturin build --release
pip install ../target/wheels/ragfs_python-*.whl
```

Config file: `~/.openviking/ov.conf`. Server command:

```bash
openviking-server --config ~/.openviking/ov.conf --host 127.0.0.1 --port 1933
```

Health probes:

```bash
curl http://127.0.0.1:1933/health
curl http://127.0.0.1:1933/ready
```

See `references/openviking.md` for MiniMax endpoint quirks, RAGFS build notes, and template shape.

## Common Pitfalls

1. **Readiness endpoint hits paid/rate-limited providers.** Do not spam `/ready`; wait for rate limits to clear.
2. **Config validator differs from provider library.** A section may require `api_key` even if LiteLLM or another library supports env vars.
3. **Native binding failure blocks lifespan startup.** Fix import/linking before chasing API routes.
4. **Wrong endpoint for key type.** Some providers have multiple base domains and reject certain key prefixes on one domain.
5. **Liveness reported as readiness.** Always distinguish process up from all components ready.
6. **Real keys in templates.** Use placeholders and document expected env/config names.

## Verification Checklist

- [ ] Dependency installation completed in the active environment.
- [ ] Native extensions import successfully.
- [ ] Minimal config exists with placeholders or safe local values.
- [ ] Server starts and binds to expected host/port.
- [ ] `/health` or equivalent liveness passes.
- [ ] `/ready` or equivalent component readiness is probed carefully and interpreted with provider-rate-limit context.
- [ ] Provider-specific errors include response body/status where safe.
- [ ] Working config snippets are saved as templates without secrets.
