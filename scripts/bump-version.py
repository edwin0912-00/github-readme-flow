#!/usr/bin/env python3
"""
Atomic SemVer bumper for github-readme-flow (zero external dependencies).

Updates versions.json, SKILL.md, package.json, and CHANGELOG.md in one pass.

Usage:
  python3 scripts/bump-version.py patch \
    --summary "Add broken anchor check" \
    --change "Added heading anchor validation to audit-repo.py" \
    --implication "CI now fails on dead internal #anchor links."
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path


def bump_semver(current: str, level: str) -> str:
    major, minor, patch = (int(x) for x in current.split("."))
    if level == "patch":
        return f"{major}.{minor}.{patch + 1}"
    if level == "minor":
        return f"{major}.{minor + 1}.0"
    if level == "major":
        return f"{major + 1}.0.0"
    raise ValueError(f"Unsupported bump level: {level}")


def apply_bump(
    root: Path,
    level: str,
    summary: str,
    changes: list[str],
    implications: list[str],
    date_str: str | None = None,
) -> str:
    versions_path = root / "versions.json"
    vdata = json.loads(versions_path.read_text(encoding="utf-8"))
    old_ver = vdata["current"]
    new_ver = bump_semver(old_ver, level)
    today = date_str or dt.date.today().isoformat()

    entry = {
        "version": new_ver,
        "date": today,
        "bump": level,
        "breaking": level == "major",
        "summary": summary,
        "changes": changes,
        "implications": implications,
    }
    vdata["current"] = new_ver
    vdata["releases"].insert(0, entry)
    versions_path.write_text(json.dumps(vdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Sync package.json
    pkg_path = root / "package.json"
    if pkg_path.is_file():
        pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
        pkg["version"] = new_ver
        pkg_path.write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Sync SKILL.md frontmatter
    skill_path = root / "SKILL.md"
    if skill_path.is_file():
        skill_text = skill_path.read_text(encoding="utf-8")
        updated = re.sub(
            r"^(version:\s*)[0-9]+\.[0-9]+\.[0-9]+",
            rf"\g<1>{new_ver}",
            skill_text,
            count=1,
            flags=re.M,
        )
        skill_path.write_text(updated, encoding="utf-8")

    # Prepend release entry to CHANGELOG.md
    changelog_path = root / "CHANGELOG.md"
    if changelog_path.is_file():
        cl = changelog_path.read_text(encoding="utf-8")
        lines = [
            f"## [{new_ver}] — {today} (`{level}`)",
            "",
            summary,
            "",
            "### Changes",
            *[f"- {c}" for c in changes],
            "",
            "### Implications",
            *[f"- {imp}" for imp in implications],
            "",
        ]
        block = "\n".join(lines) + "\n"
        marker = "\n## ["
        idx = cl.find(marker)
        if idx != -1:
            cl = cl[: idx + 1] + block + cl[idx + 1 :]
        else:
            cl = cl.rstrip() + "\n\n" + block
        changelog_path.write_text(cl, encoding="utf-8")

    return new_ver


def main() -> int:
    parser = argparse.ArgumentParser(description="Bump SemVer across versions.json, SKILL.md, package.json, and CHANGELOG.md.")
    parser.add_argument("level", choices=["patch", "minor", "major"], help="SemVer bump level")
    parser.add_argument("--summary", required=True, help="One-line summary of the release")
    parser.add_argument("--change", action="append", required=True, help="Change bullet (repeatable)")
    parser.add_argument("--implication", action="append", required=True, help="Practical implication bullet (repeatable)")
    parser.add_argument("--root", default=".", help="Project root (default: .)")
    args = parser.parse_args()

    new_ver = apply_bump(Path(args.root), args.level, args.summary, args.change, args.implication)
    print(f"Bumped github-readme-flow -> {new_ver}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
