# Changelog

All notable changes to **github-readme-flow** are tracked here and in machine-readable [`versions.json`](versions.json).

Versioning follows [Semantic Versioning](https://semver.org/):
- **Patch (`0.0.x` / `x.y.Z`)** — small refinements, new anti-patterns, extra regex checks.
- **Minor (`0.x.0` / `x.Y.0`)** — new phases, project-type templates, mechanical gates, or questionnaire blocks.
- **Major (`X.0.0`)** — breaking changes to workflow contract, schema, or exit codes.

## [0.3.0] — 2026-12-15 (`minor`)

Standalone shareable project with zero-dependency audit gate, SemVer bump CLI, CI, and multi-agent installer.

### Changes
- Extracted `github-readme-flow` into an independent, MIT-licensed repository ready for external users.
- Added `scripts/audit-repo.py` mechanical pre-publish gate (links, leaks, license, CYA slop, Human+AI readability).
- Added `scripts/bump-version.py` and `versions.json` for structured SemVer tracking with explicit implications.
- Added `install.sh` for one-command installation into Claude Code, Codex, Antigravity, and shared `~/.agents/skills`.
- Added automated `unittest` suite and GitHub Actions CI workflow.

### Implications
- External users can clone, install, and run the mechanical README audit gate locally with Python 3 stdlib only (zero pip/npm deps).
- Every future rule or template change must bump `versions.json`, `SKILL.md`, `package.json`, and `CHANGELOG.md` atomically via `scripts/bump-version.py`.
- Repositories audited by v0.3.0 can enforce README quality in CI using `python3 scripts/audit-repo.py .`.

## [0.2.0] — 2026-12-15 (`minor`)

Added Dual-Audience Human+AI Readability standard, Project-Type Requirements Matrix (A–E), and `references/gold-template.md`.

### Changes
- Added Dual-Audience standard optimizing every README for both 60–90s human scanning and zero-ambiguity AI agent execution.
- Added Project-Type Requirements Matrix (CLI/SDK, Desktop/Mobile, Web, Hardware/Bridge, Catalog) covering install, visuals, sources, and licensing.
- Upgraded Phase 0 to run an automatic 15-second repo scan + Gap List before asking targeted author questions.
- Added `references/gold-template.md` with Ghostty/Zed/OrbStack/Apple formatting patterns.

### Implications
- Agents must include a deterministic Quick Start and Codebase Entrypoint Map in every README.
- Install/reuse instructions are now mechanically paired with a valid SPDX `LICENSE` file.
- Project-specific proof rules ban synthetic mocks on hardware/desktop apps and redundant stdout PNGs on CLIs.

## [0.1.0] — 2026-12-15 (`minor`)

Added Phase 0 interactive intake interview and 7-point pre-publish bullshit gate.

### Changes
- Introduced Phase 0 structured project intake questionnaire before touching `README.md`.
- Added 7-point mechanical pre-publish gate covering broken links, internal debris leaks, bait-and-switch checks, and GitHub metadata.
- Banned compliance-bot CYA phrasing and unverified test/benchmark numbers.

### Implications
- Agents can no longer guess license, audience, or privacy boundaries silently.
- Internal agent artifacts (`DECISIONS.md`, `CANON_*`, `HANDOFF*`, `example-todos`) are fail-closed blocked from public repos.

## [0.0.1] — 2026-12-01 (`patch`)

Initial flagship README pattern based on Ghostty, Zed, OrbStack, and Apple showcase conventions.

### Changes
- Defined centered hero, 3–4 flat-square badges, anchor nav bar, above-the-fold GIF strip, comparison table, and `<details>` drawers.
- Added GIF optimization spec (1–3 MB `lanczos` + `palettegen`) and visual frame inspection requirement.

### Implications
- Established baseline visual and structural standard for flagship engineering showcases.
