# Existing Project Integration Planning Reference

Use this when a user asks for a plan that integrates, absorbs, revives, or repositions an existing project.

## Lesson

Do not plan as if an adjacent/archive project is only conceptual until you have verified its current maturity. A partial read can produce the wrong implementation posture: rebuilding features that already exist instead of adapting a working subsystem.

## Minimum inspection before writing or revising the plan

- Read current README/project vision/runbook docs.
- Inventory source and tests.
- Inspect recent commits for completed phases or revision markers.
- Read the core modules that map to the requested capability.
- Read tests for behavioral coverage and product constraints.
- Run the safest relevant tests if the user has not prohibited execution and the plan mode allows read-only validation.
- Check working tree state before treating results as authoritative.

## Planning posture rule

If the existing project is mature and tested, plan to adapt/absorb it as a subsystem. Do not propose greenfield reimplementation unless there is an explicit reason such as licensing, security, architecture mismatch, or the existing code failing validation.

## Good plan artifacts

- Main implementation plan: the intended path.
- Feasibility addendum: evidence from inspection and corrections to the implementation posture.
- Migration checklist: which modules/tests are ported as-is, adapted, replaced, or deliberately dropped.

## Credential/router integration pitfall

When integrating a router/product subsystem with a credential-custody product, keep the seams separate:

- Router/service layer owns request understanding, provider/model selection, failover, and usage accounting.
- Credential authority owns secret backend resolution, no-secret output, and root/session token custody.
- Backend providers should implement a shared contract so Bitwarden, Proton Pass, and future comparable providers can be swapped or combined without changing routing logic.
