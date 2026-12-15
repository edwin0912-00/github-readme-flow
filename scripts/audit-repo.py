#!/usr/bin/env python3
"""
github-readme-flow pre-publish audit gate (zero external dependencies).

Usage:
  python3 scripts/audit-repo.py [path/to/repo] [--json] [--strict]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

INTERNAL_DEBRIS_PATTERNS = [
    (re.compile(r"(^|/)DECISIONS\.md$"), "internal_decisions_log"),
    (re.compile(r"(^|/)CANON_[A-Z0-9_]+\.md$"), "internal_canon_doc"),
    (re.compile(r"(^|/)HANDOFF[^/]*\.md$"), "internal_handoff_doc"),
    (re.compile(r"(^|/)example-todos/SKILL\.md$"), "unrenamed_template_skill"),
    (re.compile(r"(^|/)superpowers/(plans|specs)/"), "internal_planning_dir"),
    (re.compile(r"\.plist$"), "launchd_or_plist_check"),
]

LEAK_PATTERNS = [
    (re.compile(r"/Users/[A-Za-z0-9._-]+/"), "hardcoded_macos_home_path"),
    (re.compile(r"/home/[A-Za-z0-9._-]+/"), "hardcoded_linux_home_path"),
    (re.compile(r"tail[0-9a-f]{4,}\.ts\.net"), "tailscale_hostname"),
    (re.compile(r"\b192\.168\.\d{1,3}\.\d{1,3}\b"), "lan_ip_address"),
]

CYA_SLOP_PATTERNS = [
    (re.compile(r"not verified on this checkout", re.I), "cya_not_verified_on_checkout"),
    (re.compile(r"no log of that test is in the repository", re.I), "cya_missing_test_log"),
    (re.compile(r"without running an image generator", re.I), "cya_absurd_disclaimer"),
    (re.compile(r"with 0 active voices", re.I), "cya_zero_active_voices"),
    (re.compile(r"first frame is an empty prompt", re.I), "cya_untrimmed_gif_apology"),
    (re.compile(r"Proposed design\.\s+Imagine", re.I), "vaporware_proposed_design"),
    (re.compile(r"No physical device was connected", re.I), "synthetic_hardware_capture"),
]

INSTALL_CUE_RE = re.compile(
    r"\b(npm install|npx |pip install|brew install|git clone|bb plugin install|openclaw plugins install)\b"
)
NO_LICENSE_CUE_RE = re.compile(
    r"grants no additional (license|right) to reuse", re.I
)


def list_repo_files(root: Path) -> list[str]:
    """Return tracked files via git ls-files if inside a git repo, else walk directory."""
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "ls-files"],
            capture_output=True,
            text=True,
            check=True,
        )
        files = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
        if files:
            return files
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass

    out: list[str] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            d for d in dirnames if d not in {".git", "node_modules", ".venv", "__pycache__", "dist", "build"}
        ]
        for fn in filenames:
            rel = Path(dirpath, fn).relative_to(root).as_posix()
            out.append(rel)
    return sorted(out)


def detect_project_type(files: list[str], readme: str) -> str:
    fset = set(files)
    if "SKILL.md" in fset or any(f.startswith("skills/") for f in files) or any(f.startswith("plugins/") for f in files):
        return "E: Catalog / Skill Pack"
    if "Package.swift" in fset or "CMakeLists.txt" in fset or any(f.endswith(".xcodeproj") for f in files):
        return "B: Desktop / Native App"
    if any(f.endswith((".ino", ".m")) for f in files) or "bluetooth" in readme.lower() or "homekit" in readme.lower():
        return "D: Hardware / Bridge / IoT"
    if "index.html" in fset or any(f.endswith((".tsx", ".jsx", ".vue", ".svelte")) for f in files):
        return "C: Web App / Interactive"
    if "package.json" in fset or "pyproject.toml" in fset or any(f.startswith("bin/") for f in files):
        return "A: CLI / SDK / Library"
    return "A: General Software"


def strip_code_fences(md: str) -> str:
    return re.sub(r"```[\s\S]*?```", "", md)


def audit_repo(root: Path) -> dict:
    root = root.resolve()
    files = list_repo_files(root)
    file_set = set(files)
    dir_set = set()
    for path in files:
        parts = path.split("/")
        for i in range(1, len(parts)):
            dir_set.add("/".join(parts[:i]))
    valid_paths = file_set | dir_set

    readme_path = root / "README.md"
    if not readme_path.is_file():
        return {
            "repo": str(root),
            "passed": False,
            "project_type": "Unknown",
            "errors": [{"gate": "readme_exists", "message": "README.md is missing from repository root."}],
            "warnings": [],
            "metrics": {"file_count": len(files)},
        }

    readme = readme_path.read_text(encoding="utf-8", errors="replace")
    prose = strip_code_fences(readme)
    project_type = detect_project_type(files, readme)

    errors: list[dict] = []
    warnings: list[dict] = []

    # Gate 1: Zero broken relative links (in Markdown & HTML outside fenced code blocks)
    md_links = re.findall(r'!?\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)', prose)
    html_links = re.findall(r'(?:src|href)=["\']([^"\']+)["\']', prose)
    broken_links = []
    for link in md_links + html_links:
        if link.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        clean = link.split("#")[0].split("?")[0].lstrip("./").rstrip("/")
        if not clean:
            continue
        if clean not in valid_paths:
            broken_links.append(link)
    if broken_links:
        errors.append({
            "gate": "broken_relative_links",
            "message": f"Broken relative paths in README.md: {sorted(set(broken_links))}",
        })

    # Gate 2: Zero local leaks or internal agent debris
    for pat, label in LEAK_PATTERNS:
        hits = pat.findall(prose)
        if hits:
            errors.append({
                "gate": "readme_secret_or_path_leak",
                "message": f"Found {label} in README.md ({hits[:3]})",
            })

    debris_hits = []
    for f in files:
        for pat, label in INTERNAL_DEBRIS_PATTERNS:
            if pat.search(f):
                debris_hits.append(f"{f} ({label})")
    if debris_hits:
        errors.append({
            "gate": "internal_debris_in_tree",
            "message": f"Internal/agent debris tracked in repo: {debris_hits[:10]}",
        })

    # Gate 3: License parity
    has_license = any(re.match(r"^LICENSE(\.[A-Za-z0-9]+)?$", f, re.I) for f in files)
    has_install = bool(INSTALL_CUE_RE.search(readme))
    has_no_license_clause = bool(NO_LICENSE_CUE_RE.search(readme))
    if has_install and has_no_license_clause:
        errors.append({
            "gate": "license_install_contradiction",
            "message": "README provides install/reuse commands while forbidding reuse rights.",
        })
    if has_install and not has_license:
        warnings.append({
            "gate": "missing_license_file",
            "message": "README has install commands but no root LICENSE file exists.",
        })

    # Gate 4: Zero compliance-bot CYA slop
    for pat, label in CYA_SLOP_PATTERNS:
        if pat.search(prose):
            errors.append({
                "gate": "compliance_bot_slop",
                "message": f"Detected CYA/synthetic-proof disclaimer ({label}) in README.md.",
            })

    # Gate 5: Human + AI Readability checks
    if not re.search(r"##\s+(Quick Start|Install|Getting Started|Try it)", readme, re.I):
        warnings.append({
            "gate": "ai_readability_quickstart",
            "message": "Missing a clear '## Quick Start' or '## Install' section.",
        })
    if not re.search(r"(\|.*Path.*\||##\s+(Architecture|Entrypoint|Repository Layout))", readme, re.I):
        warnings.append({
            "gate": "ai_readability_entrypoint_map",
            "message": "Missing an Architecture / Entrypoint Map table for humans and AI agents.",
        })
    has_visual_or_transcript = bool(
        re.search(r"!\[[^\]]*\]\([^)]+\)|<img\s|```(?:bash|sh|text|console|mermaid)", readme)
    )
    if not has_visual_or_transcript:
        warnings.append({
            "gate": "missing_proof",
            "message": "No images, GIFs, Mermaid diagrams, or runnable terminal examples found in README.md.",
        })

    # Gate 6: Version sync check (if versions.json exists)
    versions_file = root / "versions.json"
    if versions_file.is_file():
        try:
            vdata = json.loads(versions_file.read_text(encoding="utf-8"))
            cur = vdata.get("current")
            pkg_file = root / "package.json"
            if pkg_file.is_file():
                pkg_ver = json.loads(pkg_file.read_text(encoding="utf-8")).get("version")
                if pkg_ver != cur:
                    errors.append({
                        "gate": "version_mismatch",
                        "message": f"versions.json ({cur}) != package.json ({pkg_ver})",
                    })
            skill_file = root / "SKILL.md"
            if skill_file.is_file():
                m = re.search(r"^version:\s*([0-9]+\.[0-9]+\.[0-9]+)", skill_file.read_text(encoding="utf-8"), re.M)
                if m and m.group(1) != cur:
                    errors.append({
                        "gate": "version_mismatch",
                        "message": f"versions.json ({cur}) != SKILL.md ({m.group(1)})",
                    })
        except json.JSONDecodeError as exc:
            errors.append({"gate": "invalid_versions_json", "message": f"versions.json parse error: {exc}"})

    return {
        "repo": str(root),
        "passed": len(errors) == 0,
        "project_type": project_type,
        "errors": errors,
        "warnings": warnings,
        "metrics": {
            "file_count": len(files),
            "readme_chars": len(readme),
            "has_license": has_license,
            "broken_links": len(broken_links),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Pre-publish GitHub README & hygiene audit gate.")
    parser.add_argument("path", nargs="?", default=".", help="Path to repository root (default: .)")
    parser.add_argument("--json", action="store_true", help="Emit JSON report")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures")
    args = parser.parse_args()

    result = audit_repo(Path(args.path))
    failed = (not result["passed"]) or (args.strict and len(result["warnings"]) > 0)

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        status = "PASS" if not failed else "FAIL"
        print(f"[{status}] {result['repo']} ({result['project_type']})")
        print(
            f"  files={result['metrics']['file_count']} "
            f"readme={result['metrics'].get('readme_chars', 0)}ch "
            f"license={'yes' if result['metrics'].get('has_license') else 'no'}"
        )
        for err in result["errors"]:
            print(f"  ERROR [{err['gate']}]: {err['message']}")
        for warn in result["warnings"]:
            print(f"  WARN  [{warn['gate']}]: {warn['message']}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
