#!/usr/bin/env python3
"""Write mid-flight QA addendum files into project eval/ folders from a JSON spec.

Input JSON shape:
{
  "projects": [
    {"path": "/abs/project", "status": "...", "add": ["..."], "workforce": ["..."]}
  ],
  "universal_gates": ["..."],
  "outfile": "eval/midflight-qa-addendum.md"
}
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def render_project(project: dict[str, Any], universal_gates: list[str]) -> str:
    path = Path(project["path"])
    name = path.name
    status = project.get("status", "")
    adds = project.get("add", [])
    workforce = project.get("workforce", [])
    commands = project.get("commands", [])

    lines = [
        f"# Mid-flight QA addendum: {name}",
        "",
        "Purpose: patch the current SOOP plan while work is already in flight. This does not replace the staged plans; it adds missing gates that should be enforced before closing any stage.",
        "",
        "## Current status",
        status or "- Not specified.",
        "",
        "## Universal gates to add to this project",
    ]
    lines += [f"- {g}" for g in universal_gates]
    lines += ["", "## Project-specific additions"]
    lines += [f"- {a}" for a in adds] or ["- None."]
    lines += ["", "## Canonical commands / checks to record"]
    lines += [f"- `{c}`" for c in commands] or ["- Define a single local `qa.sh` / `check.sh` entrypoint before Stage 00 closes."]
    lines += ["", "## Workforce / reviewer needs"]
    lines += [f"- {w}" for w in workforce] or ["- Existing Architect → Builder → qa-eval → knall loop is sufficient."]
    lines += [
        "",
        "## Closeout rule",
        "No stage is complete until a clean-shell qa-eval rerun records command, exit code, stdout/stderr summary, and changed files. If a finding is waived, the waiver must name the owner, scope, expiry, and compensating check.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", type=Path, help="JSON spec file")
    args = ap.parse_args()
    spec = json.loads(args.spec.read_text())
    universal = spec.get("universal_gates", [])
    outfile = spec.get("outfile", "eval/midflight-qa-addendum.md")
    written = []
    for project in spec.get("projects", []):
        root = Path(project["path"])
        dest = root / outfile
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render_project(project, universal), encoding="utf-8")
        written.append(str(dest))
    print(json.dumps({"written": written}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
