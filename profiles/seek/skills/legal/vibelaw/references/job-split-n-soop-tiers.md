# job-split-n-soop — Model Tiers

Full model assignment per tier for each worker profile.

## Tier: h (High — all GPT-5.5)

| Profile | Model |
|---|---|
| builder | openai/gpt-5.5 |
| architect | openai/gpt-5.5 |
| minim | openai/gpt-5.5 |
| research | openai/gpt-5.5 |
| knowall | openai/gpt-5.5 |
| designer | openai/gpt-5.5 |
| animator | openai/gpt-5.5 |
| soop | openai/gpt-5.5 |
| qa-eval | openai/gpt-5.5 |
| default | openai/gpt-5.5 |

## Tier: m (Mixed)

| Profile | Model |
|---|---|
| builder | openai/gpt-5.5 |
| architect | openai/gpt-5.5 |
| soop | openai/gpt-5.5 |
| minim | deepseek/deepseek-chat |
| research | deepseek/deepseek-chat |
| knowall | deepseek/deepseek-chat |
| designer | deepseek/deepseek-chat |
| qa-eval | deepseek/deepseek-chat |
| default | deepseek/deepseek-chat |

## Tier: l (Low — all cheapest)

| Profile | Model |
|---|---|
| builder | minimax/MiniMax-M2.7 |
| architect | minimax/MiniMax-M2.7 |
| minim | minimax/MiniMax-M2.7 |
| soop | deepseek/deepseek-chat |
| qa-eval | minimax/MiniMax-M2.7 |
| default | minimax/MiniMax-M2.7 |

## Tier: f (Free — OpenRouter free + local)

| Profile | Model |
|---|---|
| builder | openrouter/qwen/qwen-3-32b:free |
| architect | openrouter/qwen/qwen-3-32b:free |
| soop | openrouter/google/gemma-3-27b-it:free |
| qa-eval | openrouter/google/gemma-3-27b-it:free |
| default | openrouter/google/gemma-3-27b-it:free |

## Notes

- Tier controls worker model assignments only. Decomposition always uses
  GPT-5.5 (reasoning-heavy, not cost-sensitive).
- SOOP oversight model is per-tier — matches the importance of oversight
  to the budget.
- QA-Eval model is per-tier — higher tiers get more thorough review.
- `default` profile assignment used when a specific profile isn't in the
  tier mapping.
