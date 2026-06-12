# Measurement benchmarks for efficiency claims

Use this when a feature's value proposition is efficiency, token savings, compression, latency, or cost reduction.

## Pattern

1. Write the failing smoke test first:
   - command exists in `--help`
   - machine-readable output parses (`--json | python -m json.tool`)
   - report output contains the core metric names
   - generated report file exists when `--output` is used
2. Define a baseline and optimized workflow explicitly.
   - Example for token savings: `naive paste = manifest + full payload + readable artifacts`; optimized = `inspect metadata + decoded summary`.
3. Use a stable dependency-free estimator first.
   - Example: `estimated_tokens = ceil(chars / 4)` for relative token comparisons.
   - Label it as approximate and not provider billing.
4. Do not print raw sensitive payload/artifact content in reports.
   - Count bytes/chars/tokens internally; output only aggregate metrics and redacted metadata.
5. Produce both:
   - JSON for regression/automation
   - Markdown for demos/sales/release notes
6. Include a saved demo report in docs when it helps sell the project.

## Useful report fields

```json
{
  "schema": "project.metric_benchmark.v1",
  "estimator": "chars/4 rough comparative estimator",
  "baseline": {"name": "naive paste", "chars": 15007, "estimated_tokens": 3752},
  "optimized": {"name": "tool workflow", "chars": 438, "estimated_tokens": 110},
  "savings_tokens": 3642,
  "savings_percent": 97.07,
  "pitch": "Reduced this handoff from ~3752 tokens to ~110 tokens while preserving hashes and provenance."
}
```

## Verification checklist

- JSON report parses.
- Markdown report includes a headline and savings line.
- Output does not leak obvious secrets from payloads/artifacts.
- Unsafe manifest/path references are rejected before reading.
- README claims match actual CLI behavior (stdout vs `--output`/redirection).
