#!/usr/bin/env python3
"""Extract candidate task-routing fixtures from the dēmos milestone docs.

This is intentionally conservative: it preserves source snippets and light
metadata, but does not decide which fixtures are golden.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path


MILESTONE_RE = re.compile(r"^#\s+(M\d+):\s+(.+)$", re.MULTILINE)
FIELD_RE = re.compile(r"^-\s+([^:]+):\s+(.+)$")
PROMPT_MARKERS = (
    " user input_text ",
    " event_msg user_message ",
    " msg user_message ",
    "last-prompt ",
    "M36 steer:",
    "M38 steer:",
)


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def clean_snippet(line: str) -> str:
    line = line.strip()
    line = re.sub(r"^\-\s+", "", line)
    for marker in PROMPT_MARKERS:
        if marker in line:
            return line.split(marker, 1)[1].strip()
    return line


def candidate_type(title: str, prompt_snippets: list[str], evidence_snippets: list[str]) -> list[str]:
    hay = "\n".join([title, *prompt_snippets, *evidence_snippets]).lower()
    labels: list[str] = []
    if any(term in hay for term in ("visible desk", "working dashboard", "mdp", "minimum deliverable", "scope reset")):
        labels.append("scope_reset")
    if any(term in hay for term in ("proof", "qa gate", "reviewer pass", "dogfood", "screenshot evidence", "jsonl/screenshot")):
        labels.append("proof_gate")
    if any(term in hay for term in ("routing", "dispatch", "worker", "supervisor", "delegation")):
        labels.append("routing")
    if any(term in hay for term in ("canonical roster", "fleet bootstrap", "worker truthfulness", "z/mm/m2/r", "r1", "r2", "retired")):
        labels.append("fleet_truth")
    if any(term in hay for term in ("script", "skill", "repeated", "automation", "distill")):
        labels.append("distillation")
    return labels or ["candidate"]


def extract_milestone(path: Path) -> dict[str, object] | None:
    text = read(path)
    match = MILESTONE_RE.search(text)
    if not match:
        return None

    milestone, title = match.groups()
    fields: dict[str, str] = {}
    prompt_snippets: list[str] = []
    evidence_snippets: list[str] = []

    for idx, line in enumerate(text.splitlines(), start=1):
        field_match = FIELD_RE.match(line)
        if field_match:
            fields[field_match.group(1).strip().lower().replace(" ", "_")] = field_match.group(2).strip()

        if any(marker in line for marker in PROMPT_MARKERS):
            prompt_snippets.append(f"{path}:{idx}: {clean_snippet(line)}")
        elif "per steering" in line or "per spec" in line or "visible desk" in line.lower() or "minimum deliverable" in line.lower():
            evidence_snippets.append(f"{path}:{idx}: {clean_snippet(line)}")

    return {
        "fixture_id": f"demos-{milestone.lower()}",
        "project": "demos",
        "milestone": milestone,
        "title": title,
        "source_path": str(path),
        "source_hash": sha256_text(text),
        "phase": fields.get("phase", ""),
        "release_status": fields.get("release_status", ""),
        "tag": fields.get("tag", ""),
        "commit": fields.get("commit", ""),
        "candidate_fixture_types": candidate_type(title, prompt_snippets, evidence_snippets),
        "prompt_snippets": prompt_snippets[:8],
        "evidence_snippets": evidence_snippets[:8],
        "review_status": "candidate",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--demos-root", default=os.environ.get("DEMOS_ROOT", str(Path.home() / "Documents/Codex/Demos")))
    parser.add_argument("--out", required=True)
    parser.add_argument("--start", type=int, default=32)
    parser.add_argument("--end", type=int, default=72)
    args = parser.parse_args()

    demos_root = Path(args.demos_root)
    milestones_dir = demos_root / "Milestones"
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    for number in range(args.start, args.end + 1):
        row = extract_milestone(milestones_dir / f"M{number:02d}.md")
        if row:
            rows.append(row)

    with out.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")

    counts: dict[str, int] = {}
    for row in rows:
        for label in row["candidate_fixture_types"]:
            counts[label] = counts.get(label, 0) + 1

    print(json.dumps({"rows": len(rows), "out": str(out), "candidate_type_counts": counts}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
