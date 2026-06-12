# A/B Testing Research Evidence

Compiled 2026-05-25. Full source in NotebookLM notebook `skills-ab` (alias: `skills-ab`).

## Academic Support

- **Agent-as-a-Judge (arXiv:2410.10934)**: Evaluate trajectories not just outcomes. The reasoning path matters more than the final answer for agent evaluation.
- **Pass^k (arXiv:2507.21504)**: Run each test k times. Consistency across runs signals reliability. Minimum 3 runs per variant.
- **Bootstrap resampling (arXiv:2605.11209)**: Cost-efficient evaluation — resample from small test sets instead of running full benchmarks.
- **Multi-agent evaluation (arXiv:2601.11903)**: Debate mechanisms between evaluator agents improve judgment quality.

## Hermes Infrastructure

- `skill-ab-testing` skill with cross-family pipeline
- `batch_runner.py`, `lm-evaluation-harness`, W&B tracking
- Profiles: `agent-eval` (reviews), `qa-eval` (gates)

## Workflow

1. Champion/challenger: existing vs modified on same test cases
2. Pass@k: run each variant k times for consistency
3. Multi-agent panel: 2+ evaluators from different model families
4. Bootstrap resampling: statistical significance on small sets
5. Trajectory scoring: evaluate session transcript, not just output
