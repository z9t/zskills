---
name: mlops-model-workflows
description: "Class-level ML/MLOps workflows: hubs, evaluation, serving, local inference, audio/image models, W&B, and model surgery."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [mlops, huggingface, vllm, llama-cpp, evaluation, wandb, audiocraft, segment-anything]
---

# MLOps and Model Workflows

Use this umbrella for machine-learning operations and model tooling: Hugging Face Hub, lm-eval-harness, W&B, llama.cpp, vLLM serving, AudioCraft/MusicGen, Segment Anything, and model-surgery experiments.

## Shared workflow

1. Identify model/dataset/task, hardware, and acceptance metric.
2. Check credentials and installed commands before long runs.
3. Use small smoke tests before full downloads, evaluations, or servers.
4. Save exact commands, model IDs, revision/quantization, and outputs.
5. Verify with real metrics, generated files, or server health checks.

## Hub and artifacts

Use `hf`/Hugging Face APIs for search/download/upload. Pin revisions for reproducibility and avoid huge downloads unless needed.

## Evaluation

Use lm-eval-harness for benchmark runs. Start with a tiny sample or single task, then scale. Record task names, model args, batch size, hardware, and score table.

## Experiment tracking

Use W&B for runs, sweeps, model registry, and dashboards. Verify login and project/entity before writing.

## Inference and serving

- llama.cpp: local GGUF inference; choose quantization and context length deliberately.
- vLLM: high-throughput OpenAI-compatible serving; verify `/v1/models` and a sample completion/chat call.

## Audio and vision models

- AudioCraft/MusicGen: generate music/audio from prompts; verify output files.
- Segment Anything: run zero-shot segmentation from boxes/points/masks; save masks and overlays.

## Model surgery / safety experiments

For abliteration/OBLITERATUS-like workflows, treat as research experiments: isolate data, record diffs/activations, run before/after evals, and do not deploy outputs without explicit user intent.
