#!/usr/bin/env python3
"""Per-profile skill sync from GitHub skillmd library.

Reads each Hermes profile's skills.assigned list from config.yaml,
pulls skills from z9t/skillmd, and copies only the assigned skills
to ~/.hermes/skills-synced/<profile>/.

Usage:
  python3 sync-profile-skills.py              # sync all profiles
  python3 sync-profile-skills.py seek soop    # sync specific profiles
  python3 sync-profile-skills.py --dry-run    # preview only
"""

import os, shutil, subprocess, sys, yaml
from pathlib import Path

HERMES_BASE = Path(os.environ.get("HERMES_HOME", Path.home() / ".hermes"))
# If running under a profile, go up to the base
if HERMES_BASE.name != ".hermes" and (HERMES_BASE.parent / ".hermes").exists():
    HERMES_BASE = HERMES_BASE.parent / ".hermes"

PROFILES_DIR = HERMES_BASE / "profiles"
SYNC_BASE = HERMES_BASE / "skills-synced"
SKILLMD_CACHE = HERMES_BASE / "cache" / "skillmd-repo"
SKILLMD_REPO = "https://github.com/z9t/skillmd.git"

# Governance skills in AGENTS.md, not SKILL.md files
AGENTS_MD_SKILLS = {"script-first", "modular-first", "skill-review-cycle"}
# Skills using Jinja2 templates
J2_SKILLS = {"localiser", "localiser-light"}


def clone_or_pull():
    if (SKILLMD_CACHE / ".git").exists():
        subprocess.run(["git", "-C", str(SKILLMD_CACHE), "pull", "--ff-only"],
                       capture_output=True)
    else:
        SKILLMD_CACHE.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "--depth", "1", SKILLMD_REPO, str(SKILLMD_CACHE)],
                       capture_output=True)


def get_assigned_skills(profile_name):
    config_path = PROFILES_DIR / profile_name / "config.yaml"
    if not config_path.exists():
        return None
    with open(config_path) as f:
        config = yaml.safe_load(f) or {}
    return config.get("skills", {}).get("assigned")


def sync_profile(profile_name, skill_names, dry_run=False):
    profile_dir = SYNC_BASE / profile_name
    library_skills = SKILLMD_CACHE / "library" / "skills"

    if dry_run:
        print(f"\n  {profile_name}: {len(skill_names)} skills")
        for name in skill_names:
            src = library_skills / name
            exists = "OK" if (src / "SKILL.md").exists() or (src / "SKILL.md.j2").exists() else "MISSING"
            print(f"    [{exists}] {name}")
        return

    if profile_dir.exists():
        shutil.rmtree(profile_dir)
    profile_dir.mkdir(parents=True, exist_ok=True)

    synced = 0
    for name in skill_names:
        if name in AGENTS_MD_SKILLS:
            continue
        src = library_skills / name
        if not src.is_dir():
            continue

        if name in J2_SKILLS and (src / "SKILL.md.j2").exists():
            sk_file, dst_name = "SKILL.md.j2", "SKILL.md"
        elif (src / "SKILL.md").exists():
            sk_file, dst_name = "SKILL.md", "SKILL.md"
        else:
            continue

        dst = profile_dir / name
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src / sk_file, dst / dst_name)
        for sub in ["scripts", "templates", "references", "assets"]:
            if (src / sub).is_dir():
                if (dst / sub).exists():
                    shutil.rmtree(dst / sub)
                shutil.copytree(src / sub, dst / sub)
        synced += 1

    # Update external_dirs in config
    config_path = PROFILES_DIR / profile_name / "config.yaml"
    with open(config_path) as f:
        config = yaml.safe_load(f) or {}
    sync_dir_str = str(profile_dir)
    skills = config.setdefault("skills", {})
    external = skills.setdefault("external_dirs", [])
    if str(SYNC_BASE / "skillmd") in external:
        external.remove(str(SYNC_BASE / "skillmd"))
    if sync_dir_str not in external:
        external.append(sync_dir_str)
    with open(config_path, "w") as f:
        yaml.dump(config, f, default_flow_style=False, sort_keys=False)

    print(f"  {profile_name}: {synced}/{len(skill_names)} synced, config updated")


def main():
    dry_run = "--dry-run" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]

    print("SkillMD -> Hermes (per-profile)")
    print(f"  Cache: {SKILLMD_CACHE}")
    if dry_run:
        print(f"  Mode:  DRY RUN")

    clone_or_pull()

    profiles = args if args else [
        d.name for d in PROFILES_DIR.iterdir()
        if d.is_dir() and (d / "config.yaml").exists()
    ]
    for name in sorted(profiles):
        assigned = get_assigned_skills(name)
        if not assigned:
            continue
        sync_profile(name, assigned, dry_run)

    print("\nDone. Restart gateway or /reset to load.")


if __name__ == "__main__":
    main()
