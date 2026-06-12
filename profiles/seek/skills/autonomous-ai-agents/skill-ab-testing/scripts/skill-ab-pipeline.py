#!/usr/bin/env python3
"""
Skill A/B Test Pipeline — Data Collection Script

Run by cron as a data-collection pre-step. Gathers:
- Current test registry state
- Prior eval run summaries
- Available profiles and their models

The agent reads this context and drives the actual pipeline.
"""
import json
import os
import subprocess
from datetime import datetime
from pathlib import Path

# Path.home() can resolve to a profile-isolated home when run within
# a Hermes profile context (e.g. ~/.hermes/profiles/seek/home/).
# Use the global shared eval directory instead — override with
# HERMES_GLOBAL_HOME env var, default to /Users/max for this machine.
GLOBAL_HOME = Path(os.environ.get("HERMES_GLOBAL_HOME", str(Path.home())))
EVAL_DIR = GLOBAL_HOME / ".hermes" / "eval"
# If the default didn't find the real registry, try absolute fallback
if not (EVAL_DIR / "test-registry.json").exists():
    FALLBACK = Path("/Users/max/.hermes/eval")
    if (FALLBACK / "test-registry.json").exists():
        EVAL_DIR = FALLBACK
TEST_REGISTRY = EVAL_DIR / "test-registry.json"
EVAL_RESULTS = EVAL_DIR / "results"


def ensure_dirs():
    EVAL_DIR.mkdir(parents=True, exist_ok=True)
    EVAL_RESULTS.mkdir(parents=True, exist_ok=True)


def load_test_registry():
    if TEST_REGISTRY.exists():
        return json.loads(TEST_REGISTRY.read_text())
    return {"tests": []}


def list_profile_models():
    """Get which model each profile uses."""
    try:
        result = subprocess.run(
            ["hermes", "profile", "list"],
            capture_output=True, text=True, timeout=10
        )
        profiles = {}
        for line in result.stdout.strip().split("\n")[2:]:  # skip header
            parts = line.split()
            if len(parts) >= 2 and parts[0] not in ("─", "Profile"):
                name = parts[0].lstrip("◆")
                model = parts[1]
                profiles[name] = model
        return profiles
    except Exception:
        return {}


def list_prior_results():
    """List prior eval result files."""
    results = []
    if EVAL_RESULTS.exists():
        for f in sorted(EVAL_RESULTS.glob("*.json"), reverse=True):
            try:
                data = json.loads(f.read_text())
                results.append({
                    "test_id": data.get("test_id", f.stem),
                    "date": data.get("date", ""),
                    "verdict": data.get("verdict", ""),
                    "composite_scores": data.get("composite_scores", {}),
                })
            except Exception:
                pass
    return results[:10]  # last 10


def main():
    ensure_dirs()
    registry = load_test_registry()
    profiles = list_profile_models()
    prior = list_prior_results()

    output = {
        "timestamp": datetime.now().isoformat(),
        "registry": registry,
        "profile_models": profiles,
        "prior_results": prior,
        "pending_tests": [t for t in registry.get("tests", []) if t.get("status") == "pending"],
        "eval_dir": str(EVAL_DIR),
        "results_dir": str(EVAL_RESULTS),
    }

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
