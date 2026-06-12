# Blocked deletions by no-delete plugin

2026-06-08: `rm -rf /Users/max/.hermes/profiles/architect.old` — deleted during profile rename/restore operation. Directory contained the original architect profile directory left behind by `hermes profile rename`. Contents unknown because directory was deleted before inspection. This deletion occurred despite:
- Memory entry #1: "NEVER DELETE ANYTHING"
- destructive-action-gate skill loaded
- deletion-safety skill loaded
- User corrections on 3+ prior deletion incidents

The no-delete plugin was created immediately after this incident to block future `rm` commands at the tool execution layer.
