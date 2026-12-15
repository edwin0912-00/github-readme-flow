import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT_SCRIPT = ROOT / "scripts" / "audit-repo.py"
BUMP_SCRIPT = ROOT / "scripts" / "bump-version.py"


class TestGitHubReadmeFlow(unittest.TestCase):
    def test_self_audit_passes_strict(self):
        proc = subprocess.run(
            [sys.executable, str(AUDIT_SCRIPT), str(ROOT), "--json", "--strict"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, f"Self-audit failed:\n{proc.stdout}\n{proc.stderr}")
        report = json.loads(proc.stdout)
        self.assertTrue(report["passed"])
        self.assertEqual(report["errors"], [])
        self.assertEqual(report["warnings"], [])

    def test_audit_catches_broken_links_leaks_debris_and_cya(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "DECISIONS.md").write_text("internal decision\n", encoding="utf-8")
            (repo / "README.md").write_text(
                "# BadRepo\n\n"
                "See [missing doc](docs/MISSING.md) and `/Users/alice/secret/file`.\n"
                "Run `npm install badrepo`.\n"
                "Not verified on this checkout.\n"
                "Publication grants no additional license to reuse this work.\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(AUDIT_SCRIPT), str(repo), "--json"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 1)
            report = json.loads(proc.stdout)
            gates = {e["gate"] for e in report["errors"]}
            self.assertIn("broken_relative_links", gates)
            self.assertIn("readme_secret_or_path_leak", gates)
            self.assertIn("internal_debris_in_tree", gates)
            self.assertIn("license_install_contradiction", gates)
            self.assertIn("compliance_bot_slop", gates)

    def test_bump_version_updates_all_manifests_atomically(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy_dir = Path(tmp) / "repo"
            shutil.copytree(ROOT, copy_dir, ignore=shutil.ignore_patterns(".git", "__pycache__"))

            # Patch bump: 0.3.0 -> 0.3.1
            proc = subprocess.run(
                [
                    sys.executable,
                    str(copy_dir / "scripts" / "bump-version.py"),
                    "patch",
                    "--root",
                    str(copy_dir),
                    "--summary",
                    "Test patch release",
                    "--change",
                    "Added test rule",
                    "--implication",
                    "CI verifies test rule.",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            vdata = json.loads((copy_dir / "versions.json").read_text(encoding="utf-8"))
            pkg = json.loads((copy_dir / "package.json").read_text(encoding="utf-8"))
            skill = (copy_dir / "SKILL.md").read_text(encoding="utf-8")
            changelog = (copy_dir / "CHANGELOG.md").read_text(encoding="utf-8")

            self.assertEqual(vdata["current"], "0.3.1")
            self.assertEqual(pkg["version"], "0.3.1")
            self.assertIn("version: 0.3.1", skill)
            self.assertIn("## [0.3.1]", changelog)
            self.assertEqual(vdata["releases"][0]["implications"], ["CI verifies test rule."])

            # Minor bump: 0.3.1 -> 0.4.0
            proc2 = subprocess.run(
                [
                    sys.executable,
                    str(copy_dir / "scripts" / "bump-version.py"),
                    "minor",
                    "--root",
                    str(copy_dir),
                    "--summary",
                    "Test minor release",
                    "--change",
                    "Added new phase",
                    "--implication",
                    "Agents run new phase.",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc2.returncode, 0, proc2.stderr)
            vdata2 = json.loads((copy_dir / "versions.json").read_text(encoding="utf-8"))
            self.assertEqual(vdata2["current"], "0.4.0")

    def test_versions_json_matches_skill_and_package(self):
        vdata = json.loads((ROOT / "versions.json").read_text(encoding="utf-8"))
        pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        cur = vdata["current"]
        self.assertEqual(pkg["version"], cur)
        self.assertIn(f"version: {cur}", skill)
        self.assertIn(f"## [{cur}]", changelog)


if __name__ == "__main__":
    unittest.main()
