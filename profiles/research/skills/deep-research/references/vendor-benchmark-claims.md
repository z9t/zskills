# Vendor benchmark claims: Terminal-Bench / coding-agent example

Use this reference when researching vendor claims like “our agent beats Claude/Codex/GPT.” Treat the claim as a benchmark-forensics problem, not a simple search result.

## Key pattern

Vendor claims often compare **agent harness + model** systems, not raw foundation models. Ask:

- What benchmark and exact version is being cited?
- What date/snapshot was the claim true on?
- Is the vendor comparing its agent using Claude/GPT against another vendor’s agent using Claude/GPT?
- Is the claim about base model quality, or about agent scaffolding: prompts, tool loop, environment handling, process monitoring, retries, and validation?
- Is there a newer leaderboard where the ranking changed?

## Terminal-Bench case notes

Terminal-Bench evaluates AI agents in Dockerized terminal environments. A task normally includes a natural-language instruction, Docker environment, tests/verifier, reference/oracle solution, and time limit. Agents must operate the terminal and pass post-run tests; the benchmark rewards real execution, debugging, process management, and final-state correctness.

Authoritative sources to check:

- Official docs: https://www.tbench.ai/docs
- 1.0 leaderboard: https://www.tbench.ai/leaderboard/terminal-bench/1.0
- 2.0 leaderboard: https://www.tbench.ai/leaderboard/terminal-bench/2.0
- Paper: https://arxiv.org/html/2601.11868v1
- Integrity update: https://www.tbench.ai/news/leaderboard-integrity-update
- Submission artifacts: https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard

Factory/Droid example:

- Factory’s 2025 post claimed Droid was #1 on Terminal-Bench 1.0 / terminal-bench-core==0.1.1.
- The cited comparison was Droid + Claude/GPT versus Claude Code / Codex CLI, meaning the claim was primarily about **agent architecture extracting more from the model**, not about owning a better base model.
- Factory attributed performance to hierarchical prompting, model-specific agent adaptations, minimalist tools, environment awareness, long-running process support, and speed/iteration.
- The official leaderboard later changed; Droid was no longer #1 on the observed 1.0 and 2.0 snapshots. Always report that leaderboard claims are time/version dependent.

## Reporting template

Keep the answer short and caveated:

1. Identify the benchmark and exact version.
2. State the vendor’s cited numbers and source.
3. Cross-check against the current official leaderboard.
4. Explain whether it is a model comparison or an agent-system comparison.
5. List the claimed architectural reasons for the performance gap.
6. Call out caveats: changed rankings, benchmark integrity issues, missing submissions, or marketing pages that do not match the official leaderboard.

## Pitfalls

- Do not say “beats Claude/GPT” without clarifying whether the comparison is against Claude Code/Codex CLI as agents or the underlying models.
- Do not treat a vendor docs page as current if the official leaderboard is versioned and live.
- Do not infer that an absent agent is worse; it may simply not have been submitted.
- Do not collapse benchmark versions: Terminal-Bench 1.0 and 2.0 can produce different rankings.