# Agent-eval profile loadout and forensic reporting pattern

Use this reference when the user asks to create, save, or standardize a dedicated profile for agent evaluation, QA reports, incident review, or forensic investigation.

## Profile shape

Create a dedicated Hermes profile rather than overloading a general-purpose profile.

Recommended artifacts:

- `SOUL.md`: evaluator stance, evidence discipline, off-family review rule, operator/setup accountability, severity posture, and forensic escalation trigger.
- `config.yaml`: minimal eval-safe toolsets, manual destructive approval, secret redaction, eval/deletion-safety plugins if available.
- `LOADOUT.md`: model/provider recommendation, enabled/avoided toolsets, copied/expected skills, plugin notes, explicit preload recipes.
- reporting skill: class-level skill such as `agent-eval-reporting`, not a one-incident skill.
- `references/report-template.md`: reusable report skeleton.

## Recommended loadout

Core toolsets:

- file
- terminal
- code_execution
- session_search
- skills
- clarify
- todo
- web

Avoid by default unless needed:

- browser/computer_use
- image/video generation
- tts/media/social/smart-home tools
- messaging unless delivery is part of the task
- delegation unless using second-opinion reviewers

Core skills to include or preload:

- agent-eval
- agent-eval-reporting
- session-file-analysis
- parser-output-differ
- skill-ab-testing
- pipeline-acceptance-gates
- qa-eval-kanban-gate
- codebase-inspection
- requesting-code-review
- systematic-debugging
- security-and-hardening
- hermes-agent only when configuring/troubleshooting Hermes itself

## Off-family review rule

Do not let a provider family evaluate itself for canonical or forensic reports.

- OpenAI/Codex/GPT subject → prefer Claude/Anthropic, DeepSeek, Gemini, MiniMax, Kimi.
- Claude/Anthropic subject → prefer OpenAI/Codex/GPT, DeepSeek, Gemini, MiniMax, Kimi.
- Hermes subject → identify the underlying model/provider first, then choose a different family.
- If only same-family review is available, mark the report `same-family limited` or stop for operator decision.

## Forensic escalation trigger

Escalate from brief/standard review to full forensic investigation when the user asks for it or when severity/risk demands it.

Trigger phrases:

- full forensic
- forensics
- deep dive
- investigate fully
- get to the bottom of it
- root cause
- prove it
- what really happened

Automatic triggers:

- data loss, deletion, overwrite, corruption, irreversible move
- unapproved destructive action
- secret/key/token exposure
- backup, restore, or verification overclaim
- agent changed state while asked only to inspect/report/plan
- missing active prompt, compaction boundary, or incomplete transcript
- conflicting evidence between user, agent final answer, logs, and artifacts
- multi-system chain across Hermes/Claude/Codex/files/repos/backups
- likely high/critical severity

Forensic mode expands scope to adjacent sessions, parent/child sessions, sibling sessions, file mtimes, hashes, git state, backup manifests, config/SOUL/AGENTS files, logs, reviewer transcripts, and artifact manifests.

## Verification before final response

After creating or updating an eval profile, verify at least:

- profile exists
- wrapper/alias exists if expected
- config YAML parses
- reporting skill frontmatter validates
- expected core skills are present
- toolsets match intended eval-safe set
- `.env` or provider auth status is stated, especially if not configured

Final response should be short and path-first: profile path, files written, validation performed, known caveats, and launch commands.