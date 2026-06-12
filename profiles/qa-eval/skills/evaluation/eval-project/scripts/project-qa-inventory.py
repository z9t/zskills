#!/usr/bin/env python3
"""Inventory local projects for QA planning.

Given project directories, emits JSON with repo boundary, dirty count, language/file
counts, discovered test/config files, package/pyproject scripts, and README QA hints.
Read-only; skips common dependency/build/cache directories.
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
try:
    import tomllib  # Python 3.11+
except ModuleNotFoundError:  # pragma: no cover - compatibility for older system python
    tomllib = None
from typing import Any

SKIP_DIRS = {
    ".git",
    "node_modules",
    "venv",
    ".venv",
    "__pycache__",
    "dist",
    "build",
    ".next",
    ".cache",
    ".pytest_cache",
    "coverage",
    ".mypy_cache",
    ".ruff_cache",
    "target",
    ".DS_Store",
}
CONFIG_FILES = [
    "package.json",
    "pyproject.toml",
    "requirements.txt",
    "Makefile",
    "justfile",
    "pytest.ini",
    "tsconfig.json",
    "Cargo.toml",
    "go.mod",
    ".github/workflows/tests.yml",
]
DOC_FILES = ["README.md", "DEVELOPMENT.md", "START-HERE.md", "ROADMAP.md", "HANDOFF.md"]
QA_TERMS = ["npm test", "pytest", "swift test", "smoke", "validate", "check", "doctor", "milestone", "roadmap"]


def run(cmd: str, cwd: str, timeout: int = 8) -> str:
    try:
        result = subprocess.run(cmd, cwd=cwd, shell=True, text=True, capture_output=True, timeout=timeout)
        return (result.stdout + result.stderr).strip()
    except Exception as exc:  # pragma: no cover - best-effort inventory
        return repr(exc)


def is_test_path(rel: str) -> bool:
    parts = rel.lower().split(os.sep)
    name = parts[-1]
    return (
        parts[0] in {"test", "tests"}
        or "test" in parts
        or "tests" in parts
        or name.startswith(("test_", "test."))
        or name.endswith((".test.js", ".test.ts", ".spec.js", ".spec.ts"))
    )


def inspect_project(path: str) -> dict[str, Any]:
    item: dict[str, Any] = {"path": path, "name": os.path.basename(path), "exists": os.path.isdir(path)}
    if not item["exists"]:
        return item

    item["has_own_git"] = os.path.isdir(os.path.join(path, ".git"))
    item["git_toplevel"] = run("git rev-parse --show-toplevel 2>/dev/null", path).splitlines()[:1]
    item["git_dirty_count"] = len(run("git status --porcelain 2>/dev/null", path).splitlines())
    item["last_commit"] = run('git log -1 --format="%h %ad %s" --date=short 2>/dev/null', path)[:240]

    ext_counts: dict[str, int] = {}
    test_files: list[str] = []
    file_count = 0
    for root, dirnames, filenames in os.walk(path):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        for filename in filenames:
            rel = os.path.relpath(os.path.join(root, filename), path)
            if any(part in SKIP_DIRS for part in rel.split(os.sep)):
                continue
            file_count += 1
            ext = pathlib.Path(filename).suffix.lower() or "[noext]"
            ext_counts[ext] = ext_counts.get(ext, 0) + 1
            if is_test_path(rel):
                test_files.append(rel)

    item["file_count"] = file_count
    item["top_ext"] = sorted(ext_counts.items(), key=lambda pair: -pair[1])[:10]
    item["test_count"] = len(test_files)
    item["test_files"] = [p for p in test_files if not p.endswith((".png", ".jpg", ".json", ".amb", ".svg"))][:50]
    item["configs"] = [cf for cf in CONFIG_FILES if os.path.exists(os.path.join(path, cf))]

    package_json = os.path.join(path, "package.json")
    if os.path.exists(package_json):
        try:
            data = json.load(open(package_json, encoding="utf-8"))
            item["package"] = {
                "name": data.get("name"),
                "version": data.get("version"),
                "scripts": data.get("scripts"),
                "bin": data.get("bin"),
                "dependencies": sorted((data.get("dependencies") or {}).keys()),
                "devDependencies": sorted((data.get("devDependencies") or {}).keys()),
            }
        except Exception as exc:
            item["package_error"] = str(exc)

    pyproject = os.path.join(path, "pyproject.toml")
    if os.path.exists(pyproject):
        if tomllib is None:
            item["pyproject_error"] = "tomllib unavailable; use Python 3.11+ for pyproject parsing"
        else:
            try:
                data = tomllib.load(open(pyproject, "rb"))
                project = data.get("project", {})
                item["pyproject"] = {
                    "name": project.get("name"),
                    "version": project.get("version"),
                    "scripts": project.get("scripts"),
                    "pytest": data.get("tool", {}).get("pytest", {}).get("ini_options"),
                }
            except Exception as exc:
                item["pyproject_error"] = str(exc)

    docs: dict[str, Any] = {}
    for doc in DOC_FILES:
        fp = os.path.join(path, doc)
        if not os.path.exists(fp):
            continue
        lines = open(fp, encoding="utf-8", errors="replace").read().splitlines()
        docs[doc] = {
            "title": next((line for line in lines if line.startswith("#")), "")[:160],
            "qa_hints": [line.strip() for line in lines if any(term in line.lower() for term in QA_TERMS)][:20],
        }
    if docs:
        item["docs"] = docs
    return item


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: project-qa-inventory.py PROJECT_DIR [PROJECT_DIR ...]", file=sys.stderr)
        return 2
    print(json.dumps([inspect_project(path) for path in sys.argv[1:]], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
