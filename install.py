#!/usr/bin/env python3
"""Link the skills in this checkout into supported agents' user directories."""

import argparse
import os
import sys
from pathlib import Path


def install(target, dry_run):
    repo = Path(__file__).resolve().parent
    skills = sorted(
        path.parent for path in (repo / "skills").glob("*/SKILL.md") if path.is_file()
    )
    if not skills:
        raise ValueError(f"No skills found in {repo / 'skills'}")

    home = Path.home()
    claude_config = Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude").expanduser()
    roots = {
        "codex": home / ".agents" / "skills",
        "claude": claude_config / "skills",
    }
    selected = roots.values() if target == "both" else (roots[target],)
    destinations = {os.path.realpath(root): root for root in selected}

    pending = []
    conflicts = []
    for root in destinations.values():
        existing_parent = next(path for path in (root, *root.parents) if os.path.lexists(path))
        if not existing_parent.is_dir():
            conflicts.append(existing_parent)
            continue
        for skill in skills:
            link = root / skill.name
            if link.is_symlink() and Path(os.path.realpath(link)) == skill:
                print(f"Already linked {link}")
            elif os.path.lexists(link):
                conflicts.append(link)
            else:
                pending.append((link, skill))

    if conflicts:
        paths = "\n".join(f"  {path}" for path in conflicts)
        raise ValueError(f"Existing paths prevent installation:\n{paths}")

    for link, skill in pending:
        if dry_run:
            print(f"Would link {link} -> {skill}")
        else:
            link.parent.mkdir(parents=True, exist_ok=True)
            link.symlink_to(skill, target_is_directory=True)
            print(f"Linked {link} -> {skill}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("codex", "claude", "both"), default="codex")
    parser.add_argument("--dry-run", action="store_true", help="show links without creating them")
    args = parser.parse_args()
    try:
        install(args.target, args.dry_run)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
