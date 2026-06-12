---
name: mlops-model-workflows
description: "Use when working with ML/AI model operations: Hugging Face Hub, local inference, vLLM serving, llama.cpp/GGUF, evaluation harnesses, W&B tracking, AudioCraft, and Segment Anything."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [mlops, huggingface, inference, serving, evaluation, wandb, models]
    related_skills: []
---

# MLOps Model Workflows

## Overview

Use this umbrella for model discovery, download/upload, local inference, production serving, benchmark evaluation, experiment tracking, and selected model-family workflows. It consolidates Hugging Face Hub, llama.cpp/GGUF, vLLM, lm-eval-harness, Weights & Biases, AudioCraft, and Segment Anything patterns.

## When to Use

- User asks to find/download/upload models or datasets on Hugging Face.
- User asks to run local GGUF/llama.cpp inference or quantization.
- User asks to serve LLMs with OpenAI-compatible APIs or optimize throughput.
- User asks to benchmark/evaluate models.
- User asks to track experiments, artifacts, sweeps, or model registry state.
- User asks to use AudioCraft/MusicGen/AudioGen or Segment Anything.

## Environment Discovery

```bash
python --version
nvidia-smi 2>/dev/null || true
uv --version 2>/dev/null || true
```

Match commands to actual hardware, Python version, CUDA, and disk space. Do not assume GPU availability.

## Hugging Face Hub

```bash
hf auth whoami
hf search models "llama" --limit 10
hf download owner/model --local-dir models/owner-model
hf upload owner/repo path/to/file
```

Respect gated model licenses and token permissions.

## llama.cpp / GGUF

Use for efficient CPU/Mac/local inference and quantized models.

```bash
./llama-cli -m model.gguf -p "Prompt" -n 256
```

Verify tokenizer/template compatibility and context length. For quantization, keep the original model and record quantization method.

## vLLM Serving

Use for high-throughput GPU serving and OpenAI-compatible endpoints.

```bash
python -m vllm.entrypoints.openai.api_server --model owner/model --host 0.0.0.0 --port 8000
curl http://localhost:8000/v1/models
```

Tune tensor parallelism, dtype, max model length, and quantization based on GPU memory.

## Evaluation Harness

Use `lm-evaluation-harness` for standardized benchmarks.

```bash
lm_eval --model hf --model_args pretrained=owner/model --tasks mmlu --batch_size auto --output_path results.json
```

Pin versions and report task names, few-shot counts, seeds, and exact model revisions.

## Weights & Biases

Use W&B for experiment tracking, sweeps, artifacts, and model registry.

```bash
wandb login
wandb project ls
```

Never log secrets or private datasets unless explicitly approved and configured.

## Model-Family Recipes

- **AudioCraft:** MusicGen/AudioGen text-to-music/audio; watch VRAM and sample rate.
- **Segment Anything:** point/box/mask prompting for zero-shot segmentation; choose checkpoints by quality/latency.

## Common Pitfalls

1. **Ignoring hardware limits.** Check GPU/CPU/RAM/disk first.
2. **Unpinned revisions.** Record model commit/hash where reproducibility matters.
3. **Benchmark apples-to-oranges.** Keep prompts, few-shot settings, and decoding consistent.
4. **Leaking tokens.** Avoid printing auth tokens and W&B secrets.
5. **Serving without health checks.** Hit `/v1/models` or a sample completion before declaring readiness.

## Verification Checklist

- [ ] Hardware and Python/CUDA environment checked.
- [ ] Model/license/token requirements satisfied.
- [ ] Commands include exact model identifiers and revisions where needed.
- [ ] Inference/serving/evaluation was exercised with real output.
- [ ] Results include caveats, versions, and reproducibility metadata.
