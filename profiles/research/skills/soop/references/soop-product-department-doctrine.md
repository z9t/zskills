# SOOP Product + Department Doctrine

Session-derived doctrine for SOOP as a low-friction, local-first assistant and modular agentic operations system.

## Core product principle

SOOP should be extremely capable behind the curtain while remaining extremely low-friction at the front door. Do not infer that a simple interface means a simple backend.

Target feel:
- familiar to older and non-technical users
- usable through existing habits: Reminders, email, simple menu bar actions, and plain pages
- minimal visible choices unless the user asks for admin/developer depth
- friendly assistant for everyday personal tasks first, with business departments as optional add-ons

Plain phrasing:

> SOOP is an enterprise-capable/local-first agentic operations system with a grandmother-friendly front door.

## Front-door surfaces

Preferred user-facing surfaces:
- Apple Reminders: user adds a task; SOOP ingests it and checks it off only after completion gates pass
- Email forwarding/sending: user forwards or emails natural-language requests
- SOOPBar menu bar icon: Mac-first lightweight control/status/approval surface
- Optional simple web/client pages: e.g. `<businessname>.soop.work`

Avoid forcing users into dashboard-first behavior, ticket taxonomies, or multi-field forms for routine work.

## Capability layers

Base SOOP:
- personal assistant behaviors: medication reminders, gardener/home tasks, follow-ups, simple email/reminder help
- Mac local companion
- Reminders/email ingestion
- SOOPBar
- basic boops/scripts
- local/small model where enough

Optional add-ons:
- Dev
- Design
- Marketing
- Sales
- Knowledge
- Evaluation
- Ops
- later: finance/legal/support/etc. if useful

## Local-first execution doctrine

Push work down the stack where possible:
1. deterministic boops/scripts/tools
2. local Mac app permissions and local automation
3. small/bespoke local LLMs for routine classification, routing, rewrite, and reminder/email help
4. specialist agents for department modules
5. frontier models only for high-judgment, specialist, or paid/business-tier work

Do not let SOOP become merely a Claude/GPT wrapper with a cute icon.

## Department model

SOOP terms:
- `soop` = supervisor/sup
- `sooper` = top-level or department-level coordinator/router
- `*_soop` = department supervisor/coordinator
- `boop` = deterministic script/skill/tool unit
- `booper` = tool-family operator or mini-router around boops
- retired/dropped/no-longer-active functionality should exist, but the name `doop` is not final and should not be canonized

Canonical department candidates:
- `ops_soop`
- `know_soop`
- `eval_soop`
- `marketing_soop`
- `design_soop`
- `dev_soop`
- `sales_soop`

`eval_soop` should remain a horizontal authority, not a small QA checklist buried inside each department. Departments can run self-checks, but Eval owns independent quality gates.

## Intake and routing pattern

Preferred flow:

```text
user adds Reminder / forwards Email / submits simple page
  -> Mac SOOP companion ingests
  -> sooper triages
  -> department soop routes
  -> specialist worker / boop / skill runs
  -> evidence packet produced
  -> eval_soop gates quality
  -> know_soop captures useful knowledge
  -> SOOP marks source complete / replies / updates status
```

Keep internal machinery hidden from normal users. Expose only simple states by default:
- received
- working
- need your answer
- done

Admin/developer views may expose packets, traces, department routing, eval gates, and boops.

## Email/domain routing idea

Main/general intake can route through `soop.work`, e.g. a business/client-specific address or page.

Department routing can later use department domains/subdomains, such as:
- `dev.soop.work`
- `design.soop.work`
- `marketing.soop.work`
- `eval.soop.work`
- `know.soop.work`
- `ops.soop.work`
- `sales.soop.work`

The department address/page is a routing affordance, not a requirement for the user to understand the department system.

## Pitfalls

- Do not treat voice-to-text correction as a product doctrine change without checking the user’s intent.
- Do not overexpose SOOP internals to non-technical users.
- Do not make users choose departments unless they want to.
- Do not bury Eval/QA inside every department; keep Eval independently empowered.
- Do not canonize `doop` as final naming; only preserve the underlying retired/archive functionality.
- Do not use frontier models for work that deterministic boops, local tools, or local models can handle reliably.
