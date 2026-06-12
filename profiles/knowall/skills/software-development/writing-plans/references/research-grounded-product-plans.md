# Research-Grounded Product Plan Workflow

Use when the user asks for a document plan after reviewing a project folder plus a paper/library folder. The output should be an implementable product/architecture plan, not just a literature review.

## Workflow

1. Inspect the target folder first.
   - Identify whether it is implemented code, research notes, scaffolding, or a mixed repo.
   - Read root docs and current plans before inventing architecture.
   - Check git status, but tolerate non-git folders and state that clearly.

2. Inventory papers by relevance before deep reading.
   - List PDFs and rank filenames/titles by task keywords: agent, multiagent, context, tool, evaluation, guard, browser, planning, reasoning, graph, etc.
   - Extract first pages/abstracts for many papers, then deep-read only the strongest matches.
   - For local PDFs, `pdftotext -f 1 -l 5 paper.pdf out.txt` is a fast low-dependency triage path when available; use full extraction only when needed.

3. Synthesize implications, not summaries.
   - Convert each paper insight into a product/architecture implication.
   - Prefer concrete design rules: message schemas, command surface, safety boundaries, evaluation metrics, roadmap priority.
   - Keep citations by paper title or short filename so the plan remains traceable.

4. Write the plan into the project folder unless the user asked for chat-only output.
   - Use a clear name such as `AGENT-BUS-DOCUMENT-PLAN.md`, `PRODUCT-PLAN.md`, or `docs/plans/YYYY-MM-DD-topic.md` depending on existing conventions.
   - Include: current-folder understanding, paper-derived insights, product definition, architecture, implementation tasks, roadmap, risks, acceptance criteria, immediate next step.

5. Verify the document after writing.
   - Re-read at least the header/top section.
   - Run a simple structural check for required sections and file size/line count.
   - Mark the task complete only after verification passes.

## Good Plan Shape

- Starts with the standard implementation-plan header: Goal, Architecture, Tech Stack.
- Separates `what exists now` from `what should be built`.
- Uses the papers to justify decisions but does not drown the plan in abstracts.
- Preserves safety constraints from agent/tool-use research: no auto-execution, bounded output, provenance/hashes, redaction, explicit trust/risk fields where applicable.
- Makes the MVP small enough to build immediately, then puts research-heavy ideas into post-MVP milestones.

## Pitfalls

- Do not summarize every paper equally; rank relevance and extract design implications.
- Do not turn a local utility into a full multi-agent framework just because the papers discuss multi-agent systems.
- Do not skip document verification; a written plan that cannot be found or lacks acceptance criteria is not complete.
- Do not claim the folder is a repo when `git status` says it is not.