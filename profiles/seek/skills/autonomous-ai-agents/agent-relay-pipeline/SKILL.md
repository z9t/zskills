---
name: agent-relay-pipeline
description: Orchestrate a self-perpetuating relay between Hermes profiles using Pidge handoffs. Each profile has a distinct identity (SOUL.md), model, and toolset. Work passes profile → profile via Pidge inboxes with send/receive/claim/complete lifecycle. Peer reviews flow alongside handoffs. Builds multi-agent loops for iterative creative work, not linear data pipelines.
---

# Agent Relay Pipeline — Multi-Profile Pidge Handoff

Chain Hermes profiles into a self-perpetuating relay. Each participant is a full Hermes profile with its own persona, model, and tools. Communication is asynchronous via Pidge — a local filesystem message-passing system with inboxes, claims, and completions.

This is **not** a kanban pipeline (board-driven, dispatch-oriented) or a data-processing pipeline (script-heavy, linear). This is a **creative relay**: agent A produces → agent B reviews then builds → agent C reviews then polishes → back to A with feedback. The handoff *is* the trigger.

## Use Cases

### Design Relay (Designer → Implementer → Animator)

Absorbed from the now-archived `agent-design-pipeline`. A specific relay pattern for iterative UI design:

```
Seed (orchestrator) → designer inbox
designer → produces wireframe → swiftui inbox
swiftui → produces code → animator inbox
animator → produces polish → designer inbox (loop restarts)
         + sends review → swiftui inbox
         + sends review → designer inbox
```

**Setup:** Each role needs a Hermes profile with SOUL.md defining their pipeline protocol (not just general identity). The designer uses Excalidraw; implementers use Swift/SwiftUI skills. Agent cards at `~/.hermes/agent_cards/<profile>.json`.

For design tournaments (competing teams, same brief), seed each team separately and compare outputs after N rounds.

### Multi-Profile Orchestration (A2A Team Setup)

Absorbed from the now-archived `multi-agent-orchestration`. When setting up a team of profiles:

1. **Register profiles:** `hermes profile create <name>` — each gets different model, toolsets, SOUL.md
2. **Write SOUL.md per profile** defining: identity, pipeline protocol (which Pidge inbox to read/write), input/output format, round structure
3. **Create A2A AgentCards** at `~/.hermes/agent_cards/<name>.json` — description, capabilities, skills
4. **Create Pidge inboxes:** `mkdir -p ~/.pidge/agents/{a,b,c} ~/.pidge/inbox/{a,b,c}`
5. **Seed the first agent** with a Pidge handoff containing the initial brief
6. **Create cron jobs** (one per profile) or use A2A triggering for autonomous looping

Architecture:
```
Profile A (designer)           Profile B (swiftui)           Profile C (animator)
  ┌─────────────────┐           ┌─────────────────┐           ┌─────────────────┐
  │ SOUL.md          │           │ SOUL.md          │           │ SOUL.md          │
  │ AgentCard (A2A)  │           │ AgentCard (A2A)  │           │ AgentCard (A2A)  │
  │ Pidge inbox      │◄──────────│ Pidge inbox      │◄──────────│ Pidge inbox      │
  │ Gateway running  │           │ Gateway running  │           │ Gateway running  │
  └───────┬──────────┘           └───────┬──────────┘           └───────┬──────────┘
          │ Pidge send                    │ Pidge send                    │ Pidge send
          └──────────────────────────────►└──────────────────────────────►└──────────────────►
```

### Profile-Specific Relay Pipeline

Absorbed from the now-archived `profile-relay-pipeline`. A variant for when existing Hermes profiles (not purpose-built ones) need to relay:

- Same Pidge lifecycle, but the SOUL.md is written for an existing profile with pre-existing skills
- Cron jobs use `profile: <name>` to dispatch under that profile's identity
- Gateway must be running on each participating profile AND the creating profile

## When To Use

- Iterative design/code/animation rounds where each profile contributes a different skill
- Peer review built into the workflow (not bolted on after)
- Small team of profiles (3–4) where each has a distinct role and model
- Any "handoff-as-trigger" pattern where you don't want polling or file-watching

Do NOT use for: linear data pipelines (use `agent-pipeline-spawning`), kanban-managed multi-worker tasks (use `kanban-orchestrator`), or single-agent bounded tasks (just do the work).

## Setup Checklist

Each participant profile needs:

- [ ] **SOUL.md** — identity, working rules, knowledge of the pipeline
- [ ] **config.yaml** — model, provider, toolsets, skills assigned
- [ ] **Agent card** at `~/.hermes/agent_cards/<name>.json` — description, URL, capabilities (A2A registration)
- [ ] **Running gateway** — `hermes -p <name> gateway start` (cron scheduler + A2A endpoint)
- [ ] **Pidge inbox** — directory at `~/.pidge/inbox/<name>/` (created automatically on first `pidge send` to that agent)
- [ ] **Pidge agent placeholder** at `~/.pidge/agents/<name>/` (touch the dir)

### Agent card format

```json
{
  "name": "designer",
  "description": "What this profile does — model, specialty, role in relay",
  "version": "1.0",
  "url": "http://localhost:8800/",
  "capabilities": {
    "streaming": false,
    "pushNotifications": false
  },
  "defaultInputModes": ["text/plain"],
  "defaultOutputModes": ["text/plain"],
  "skills": [
    {
      "id": "execute",
      "name": "Execute",
      "description": "Concise description matching the profile's SOUL"
    }
  ]
}
```

All agent cards in a local relay share `http://localhost:8800/` as the A2A endpoint. The A2A name field is what differentiates them.

### Pidge agent setup

```bash
mkdir -p ~/.pidge/agents/{designer,swiftui,animator} ~/.pidge/inbox/{designer,swiftui,animator}
```

The inbox directories are populated by `pidge send --to <agent>`. Each agent reads from its own inbox.

## The Relay Lifecycle

### Send a handoff (producer)

```bash
PIDGE_ROOT=/Users/max/.pidge pidge send \
  --from <sender-name> \
  --to <receiver-name> \
  --kind handoff \
  --summary "Round N: what was done" \
  --payload /path/to/json-payload.json \
  --attach /path/to/supporting-file.txt \
  --no-source-paths
```

**CRITICAL:** `--payload` requires valid JSON. Not plain text, not markdown. If your artifact is text (code, notes, wireframe), wrap it in a JSON structure:

```python
import json
payload = {
    "kind": "auth-dish.round1.wireframe",
    "format": "excalidraw-json",
    "content": wireframe_text
}
with open("payload.json", "w") as f:
    json.dump(payload, f)
```

Then: `pidge send --payload payload.json`

### Claim and receive work (consumer)

```bash
# List inbox
PIDGE_ROOT=/Users/max/.pidge pidge list --for <my-name> --json

# Claim and receive the newest message
PIDGE_ROOT=/Users/max/.pidge pidge receive <msg_id>
```

`pidge receive` claims the message (sets state to `claimed`), decodes the payload, and prints a human-readable summary. The payload JSON is at `~/.pidge/messages/<msg_id>/payload.json` and attachments at `~/.pidge/messages/<msg_id>/artifacts/`.

### Complete a message

```bash
PIDGE_ROOT=/Users/max/.pidge pidge complete <msg_id>
```

Sets state to `complete`. The consumer should do this after sending the handoff to the next agent.

### Send a review (feedback to producer)

Reviews flow alongside handoffs — same direction as the relay, not backward:

```bash
PIDGE_ROOT=/Users/max/.pidge pidge send \
  --from <receiver> \
  --to <sender> \
  --kind review \
  --summary "Review of Round N: key feedback" \
  --payload /path/to/json-review-payload.json
```

The producer reads reviews from their inbox alongside the next handoff. This keeps the feedback in-band with the work.

## Round Structure

A complete relay round has this shape:

```
1. Producer checks inbox → finds handoff from previous round
2. Producer receives and processes the work
3. Producer sends handoff to next profile in chain
4. Producer sends review back to previous profile
5. Producer completes the original message
6. (Cron or manual trigger) Next profile starts step 1
```

For a 3-person relay (designer → swiftui → animator → back to designer), one full round is:

```
designer: produce wireframe → handoff to swiftui
swiftui:  receive wireframe → review designer → implement → handoff to animator
animator: receive code → review swiftui → polish → handoff to designer
designer: receive polished output + reviews → revise → start next round
```

## Running the Relay

Two approaches:

### Approach 1: Background agent sessions (for prototyping)

Run each profile manually with a zap query:

```bash
hermes -p designer chat -q "Load your skills. Check Pidge inbox, process work, hand off to next."
```

Do this for each profile in sequence. The relay completes one round per manual kick.

### Approach 2: Cron jobs (for autonomous looping)

Create cron jobs under the seek profile (or whichever profile owns the scheduler), each with `profile: <name>` to run under that agent's identity:

```json
{
  "profile": "designer",
  "schedule": "every 15 min",
  "prompt": "Check your Pidge inbox. If messages exist, claim the newest, do your work, send handoff to next agent, complete original message. If inbox is empty, report no work."
}
```

Requires: the profile's gateway to be running (`hermes -p <name> gateway start`), and the seek gateway to also be running (it dispatches cron jobs). Each gateway must be independently started.

### Approach 3: A2A-triggered (fully event-driven)

Each profile runs its gateway continuously. When a profile completes work, it sends an A2A message to the next profile: "Check your Pidge inbox." The receiver's A2A handler checks Pidge and processes. This is the most responsive but requires A2A handler configuration.

## Visualizing Agent Output Without a Compiled App

When the relay produces SwiftUI code that can't be compiled (no Xcode project, no macOS target in CI), render an HTML prototype from the same view structure. This gives the human a visual sense of the design without needing a full build pipeline.

1. **Read the latest implementation code** from the pipeline directory or Pidge payload
2. **Extract the view hierarchy** — what views exist (popover, credential list, wizard, settings) and what components they use (Picker, TextField, Button, MenuBarExtra)
3. **Build a self-contained HTML mockup** using:
   - Native macOS visual language (SF Pro font, system colors, blur materials, popover shadows)
   - The exact metrics from the code (`AuthDishMetrics.popoverWidth = 320`, `rowHeight = 48`, etc.)
   - Animation badge annotations showing the motion constants in use (spring values, transition types)
   - Multiple state views: home, detail drill-in, wizard, settings, loading, empty, error
4. **Write the file** to the pipeline directory alongside other artifacts
5. **Report the path** — the human opens it in a browser

The prototype is a communication tool, not a pixel-perfect match. It shows the spatial layout and component relationships that the text code can't convey visually.

Reference: `auth-dish-round3-prototype.html` in this session's pipeline directory at `/Users/max/Documents/Code/auth-dish-pipeline/`.

## On-Demand Asset Generation

Pipeline agents may request visual assets (icons, symbols, emoji) during a round. The system can fulfil these automatically without a human in the loop:

### Emoji icons (for simple menu bar icons)

Use the `emoji-menubar-icon` skill to render any single-character emoji as an NSImage template at menu bar size (22×18px). Works for 🔑 ⚙️ 🔒 etc. Automatic light/dark mode via `image.isTemplate = true`.

### Material Symbols SVGs

Available from `/Users/max/Documents/projects/Design/fonts/Material_Symbols_Outlined,Material_Symbols_Rounded,Material_Symbols_Sharp.zip` (236MB). Three weight variants: Outlined, Rounded, Sharp. Extract specific icons on demand.

### Noto Emoji B&W

Available at `/Users/max/Documents/projects/Design/fonts/Danfo,Fraunces,Handjet,Linefont,Noto_Emoji,etc/Noto_Emoji/NotoEmoji-VariableFont_wght.ttf`. Monochrome emoji glyphs for menu bar icons and status indicators.

### Workflow

1. Team specifies icons in their Pidge output (e.g., "replace `arrow.clockwise` with Material Symbols refresh" or "use 🔒 for the menu bar")
2. Generate the asset using the appropriate technique above
3. Inject the file path or generated code into the next handoff payload
4. Team integrates in the following round

No human gate required — the system handles generation.

**Definitive provider logo source:** Lobe Icons at `/Users/max/Documents/projects/Design/assets/lobe-icons/packages/static-svg/icons/` — 850 SVGs covering every AI provider in three variants: plain (template-mode for light/dark auto-adaptation), `-color` (full color display), and `-text` (with provider name). Prefer `-color` variants for popover display, plain variants for menu bar template use. This supersedes older ai_logos directories.

### Billing model progress bar direction

When the pipeline produces UI with progress bars for usage/credit, the bar direction can encode the billing type visually:
- **Monthly quota**: bar FILLS UP as tokens consumed → green bottom, amber middle, red top (consumption toward limit)
- **Prepaid credit**: bar EMPTIES DOWN as spent → green top (full balance), amber middle, red bottom (depletion toward zero)
- Full bar = bad in both models. Direction alone distinguishes them without labels.

Seed billing model conventions in the initial brief. Late corrections (e.g., "fix prepaid colours, they're backwards") need a round to propagate through the relay.

## Hard Rules

### Billing model display

1. **Pidge payloads must be JSON.** Plain text files as `--payload` will fail with "invalid JSON". Wrap text artifacts in a JSON envelope using `skill_manage write_file` or Python's `json.dump()`.

2. **Gateways must be running.** Each participating profile needs its gateway started. Cron jobs are dispatched by the gateway of the profile where they were created. Verify with `hermes gateway status`.

3. **Agent cards live at ~/.hermes/agent_cards/.** Each profile needs one for A2A registration. All share the same `url` (localhost:8800) for local relays.

4. **Complete messages after handoff.** Don't leave messages in `claimed` state — the next round's consumer needs a clean inbox with only `new` messages.

5. **Reviews are separate messages, not replies.** Use `kind: review` for feedback. This lets the producer distinguish "new work to process" (kind: handoff) from "feedback on my last output" (kind: review).

6. **The handoff *is* the trigger.** Don't add file-watching, polling scripts, or notifications on top. The next agent picks up work when they check their inbox (either on cron schedule or A2A trigger).

## Pitfalls

1. **Pidge payload JSON requirement.** The most common failure mode. `pidge send --payload /path/to/readme.md` will error with "invalid JSON". Always wrap in a JSON dict. Use `--attach` for non-JSON supporting files — attachments can be any format.

2. **Gateway not running.** Cron jobs created under profile A that dispatch under profile B won't fire if profile A's gateway is down. Run `hermes gateway status` to verify all participating gateways.

3. **Hermes terminal sandbox resolves ~ to profile home.** When running `pidge` commands from inside a Hermes agent session, `~/.pidge` resolves to `~/.hermes/profiles/<name>/home/.pidge`, not the system-wide `~/.pidge`. Always set `PIDGE_ROOT=/Users/max/.pidge` explicitly.

4. **No inbox auto-creation on first send.** `pidge send --to new-agent` only creates the message directory. The inbox directory at `~/.pidge/inbox/new-agent/` must exist beforehand, or the message won't appear in the recipient's list. Create inboxes explicitly.

5. **Overlapping cron tick intervals.** If all three profiles have 15-min schedules, they can fire simultaneously. The first job claims the message, the second finds an empty inbox. This is fine — the second job just reports "no work" and exits. Cost is minimal since the inbox check is a quick `pidge list` call.

6. **Duplicate handoffs from retries.** A profile that crashes mid-handoff may send duplicate messages on retry. The next profile receives duplicate handoffs — process the newest one and complete or ignore the rest.

7. **Agent card skills section.** The `skills[].description` field in agent cards is truncated at ~60 chars in Pidge list output. Keep descriptions concise.

8. **Late-introduced constraints get ignored until the brief is processed.** If you seed the pipeline with a design brief that specifies icon sets, colour palettes, or other visual constraints, send it as the FIRST message — before any work starts. Constraints introduced mid-pipeline (e.g., "use Material Symbols instead of SF Symbols" on round 3) sit in the agent's inbox as a pending message. The agent only sees it when they process their inbox, which may be several rounds later. By then they've converged on a default (usually SF Symbols). Either seed constraints upfront or accept that the team will need N+1 rounds to absorb them.

## Related Skills

- `agent-pipeline-spawning` — linear data-processing pipelines (different pattern, same multi-agent intent)
- `task-decomposition-and-routing` — breaking tasks into subtasks with different runner tiers
- `kanban-orchestrator` — board-based work assignment (for larger teams or gated pipelines)
- `profile-distribution` — packaging a profile for sharing (for after the relay produces a stable design)

## Reference Files

- `references/pidge-handoff-protocol.md` — detailed Pidge send/receive/complete lifecycle with examples
- `references/auth-dish-relay-example.md` — full worked example from this session
- `references/design-tournament-protocol.md` — compressed visual vocabulary concept for competitive multi-team relay
