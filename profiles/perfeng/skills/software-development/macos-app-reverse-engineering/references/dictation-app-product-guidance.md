# Dictation app reverse-engineering to product guidance

Use this reference when a macOS dictation/menu-bar app analysis turns into guidance for building a similar app.

## Good deliverable shape

After static + runtime findings, split follow-on guidance into separate artifacts rather than one overloaded report:

1. Full findings report: what the inspected app appears to do, evidence level by evidence level.
2. Recommendations report: what to build first, what to defer, and why.
3. Practical tips/data guide: concrete Swift models, state machines, permission states, diagnostics fields, privacy labels, and test probes.

Keep the reports grounded in observed evidence and label extrapolation clearly. Do not present reverse-engineered guesses as product requirements.

## Architecture recommendation pattern for macOS dictation/menu-bar apps

For a new app inspired by an inspected dictation utility, recommend a minimal first round:

- `MenuBarExtra` shell first; avoid a full-window app until the capture/insert loop works.
- A single observable view model with explicit surface states such as ready, onboarding, empty, and error.
- Apple local Speech framework first for the MVP; defer Whisper/cloud providers until the local conduit is proven.
- Copy/paste insertion first; direct event injection and Accessibility-heavy flows are later steps.
- Always-visible privacy/permission state for microphone, speech recognition, accessibility, and automation/pasteboard behavior.
- Diagnostics that record latency, transcription confidence/source, permission failures, and insertion failures without retaining sensitive transcript text by default.

## Evidence-to-guidance discipline

When translating analysis into recommendations:

- Static capability: frameworks/imports/strings/entitlements show what the binary can do, not what it did during the trace.
- Runtime idle trace: useful for idle sockets/resources, but not proof of all normal behavior.
- Exercised trace: strongest evidence for actual user-triggered flows.
- UI/product guidance: clearly mark as design recommendation, not a claim about the analyzed app.

## Privacy and trust defaults

Dictation apps sit at a sensitive junction: microphone input, transcript text, pasteboard, keyboard events, and sometimes network providers. Recommend:

- local-first transcription for Round 1
- explicit provider labels when cloud or LLM rewriting is enabled
- transcript retention off or short-lived by default
- no silent pasteboard retention; restore pasteboard where feasible
- a diagnostics export path that redacts transcript content unless the user explicitly opts in

## Report wording preference

Frame sensitive capabilities as normal pipeline components when the user asks to understand operation. Add a separate suspicious-findings section only if evidence warrants it. This prevents the report from sounding like malware triage when the task is product/architecture learning.
