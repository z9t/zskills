# iPad / local visual-evidence MVP Kanban board

Use this reference when the user asks the orchestrator to route a prompt-file plan involving a local visual-evidence hub, iPad/physical-camera capture, local URL brokering, Pushcut/Shortcuts, or menu-bar mirror providers — especially when they explicitly say not to implement it yourself.

## Orchestrator stance

- Treat the prompt file as the source of truth. Read it before designing cards.
- Discover the actual configured profiles first; do not assume names like `browser-qa` if the available profile is `browserqa`.
- Create dependency-linked Kanban cards only. Do not write scripts, modify app code, run implementation commands, or smoke-test providers yourself unless the user explicitly changes the instruction.
- Report back with card IDs, assignees, and the task graph. Include which cards are immediately runnable and which are gated.

## Typical graph shape

1. **Spec / artifact-contract extraction**
   - Assignee: architecture/planning-capable profile.
   - Output: concrete acceptance contract for artifacts, scripts, target JSON, and command surface.
   - No parents.

2. **DNSDish local/iPad-visible URL broker lane**
   - Assignee: local networking / backend profile.
   - Parents: spec extraction, unless the prompt already has exact API/JSON details.
   - Output: target export JSON contract, local URL broker behavior, documented iPad-visible access path.

3. **a-eyes visual evidence hub lane**
   - Assignee: app/backend profile.
   - Parents: spec extraction.
   - Output: receiver/orchestrator script behavior and artifact ingestion contract.

4. **Pushcut/iPad physical-camera provider lane**
   - Assignee: iOS/automation/local-device profile if present; otherwise a general local-mac profile with explicit caveat.
   - Parents: spec extraction and DNSDish target contract if the provider needs URLs.
   - Output: Pushcut/Shortcut capture-provider path, with hardware/manual permission gates clearly marked.

5. **Swift menu-bar mirror provider lane**
   - Assignee: macOS/Swift-capable profile if present.
   - Parents: spec extraction and DNSDish target contract if it mirrors brokered URLs.
   - Output: menu-bar mirror command surface and provider contract.

6. **Integration / ASAP MVP command surface**
   - Assignee: implementation/integration profile.
   - Parents: DNSDish + a-eyes + provider lanes required for the chosen MVP path.
   - Output: minimal command surface tying receiver/orchestrator, target export JSON, and at least one capture provider together.

7. **Independent acceptance QA gate**
   - Assignee: qa-eval/browserqa profile depending on surface.
   - Parents: integration card and any provider cards used by the MVP.
   - Output: evidence-backed verification against the artifact contract. It should distinguish physical iPad proof from fallback/provider simulation.

8. **Final synthesis / release decision**
   - Assignee: orchestrator/synthesis profile.
   - Parents: QA gate plus any unresolved fallback-provider cards.
   - Output: MVP readiness, remaining blockers, and exact next commands for the user.

## Dirty working tree cautions

- Add an explicit instruction to every implementation card: inspect git status before modifying, preserve unrelated user changes, and avoid broad formatting or cleanup.
- If multiple repos are involved, name each repo path in the card body and tell workers to keep artifacts inside the relevant project unless the prompt specifies a shared directory.
- Put the prompt-file path in every card body so workers can re-read source requirements rather than relying on the orchestrator summary.

## Acceptance-gate wording

Cards should require concrete artifacts, not vague summaries:

- absolute paths to created/changed files;
- command(s) actually run by the worker;
- machine-readable JSON shape for DNSDish target export;
- screenshots/captures or logged metadata for visual evidence;
- explicit provider status: `physical-iPad`, `Continuity fallback`, `simulated`, or `not proven`;
- known permission/hardware gates and how the user can unblock them.

## Reporting back

The final user update should be compact and operational:

- `card_id` — title — assignee — parents;
- a small dependency graph, e.g. `spec -> {dnsdish, a-eyes, pushcut, swift} -> integration -> qa -> synthesis`;
- which workers can start now;
- which cards are blocked by hardware, permissions, or parent outputs.
