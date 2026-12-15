---
name: github-readme-flow
version: 0.3.0
description: >-
  Automated GitHub repository showcase workflow + interactive author questionnaire for building
  Ghostty/Zed/OrbStack/Apple-grade GitHub READMEs optimized for BOTH humans (60-90s visual scan) and
  AI coding agents (deterministic install, entrypoint map, explicit boundaries). Enforces project-type
  requirements (CLI/npm, Desktop App, Web, Hardware/Bridge, Catalog), real GIF/image proof, third-party
  sources & SPDX licensing, SemVer version tracking, and a fail-closed pre-publish audit gate.
---

# github-readme-flow (Automated Workflow + Author Questionnaire)

Portable, self-contained agent skill and CLI audit gate for turning any engineering repository into a clean, verifiable GitHub showcase.

Supporting files bundled with this skill:
- Formatting blueprint: [`references/gold-template.md`](references/gold-template.md)
- Author intake questionnaire: [`references/questionnaire.md`](references/questionnaire.md)
- Pre-publish mechanical gate: [`scripts/audit-repo.py`](scripts/audit-repo.py)
- SemVer release bumper: [`scripts/bump-version.py`](scripts/bump-version.py)
- Machine-readable release history: [`versions.json`](versions.json)

---

## Dual-Audience Standard: Human + AI Readability

Every README produced by this flow MUST satisfy **both** readers at the same time:

### 1. For Humans (60–90s Visual & Architectural Scan)
- **Centered Hero (`<div align="center">`):** Icon (`96–112 px`, optional), crisp H1, **1–2 sentence concrete hook** (what it does + why it beats alternatives), **3–4 flat-square badges max**, single-line anchor navigation bar.
- **Above-the-Fold Proof (first 600 px):** 2–3 side-by-side animated GIFs in an HTML `<table>` (or live demo URL + hero screenshot, or crisp terminal transcript for CLIs).
- **Scannable Depth:** Comparison table (`Typical Wrapper vs. This Project`), concise Mermaid flow diagram, and `<details><summary><b>...</b></summary>` drawers for dense benchmarks, galleries, or full CLI flag tables.
- **Zero Compliance-Bot Prose:** Write like an engineer showing real craft — never like a lawyer writing defensive CYA disclaimers.

### 2. For AI Coding Agents / LLMs (Zero-Ambiguity Execution)
- **Deterministic Install & Run Block:** Starts from zero (`npm install` / `npx` / `brew` / `pip` / `git clone && cd ...`), pins runtime versions (`Node >= 22`, `Python 3.12+`, `macOS 15+`), lists non-stock tools, and shows expected output.
- **Codebase Entrypoint Map (`Component | Path | Role`):** 5–10 row table linking directly to real files so an AI agent immediately locates CLI entrypoints, core logic, fixtures, and tests.
- **Explicit Boundaries & Side Effects:** Concise bullets for OS/hardware limits, ports, permissions, and env vars.

---

## Project-Type Requirements Matrix

Detect the repository's type in Phase 0 and enforce **its specific requirements**:

| Project Type | Install & Quick Start | Visual / Proof Requirements | Sources, Credits & License |
|---|---|---|---|
| **A. CLI / npm / PyPI / SDK** | `npm i` / `npx` / `pip` / `brew` + `git clone` dev path; minimal 5-line input→output example; CLI/API table. | Short terminal GIF (VHS/asciinema, 1–2 MB) **OR** clean fenced transcript. **Never** a PNG duplicating stdout pasted below. | Standard SPDX `LICENSE` (`MIT` / `Apache-2.0`) matching manifest; credit upstream libs. |
| **B. Desktop / Mobile App** | Release binary (`.dmg`/`.pkg`/`.app`) **OR** verified from-source build chain with every dep listed; OS/arch requirements. | 2–3 real app GIFs (`1–3 MB`, trimmed 1st frame) + real workspace shot. **Never** Chromium mocks of native apps. | `LICENSE` + `THIRD_PARTY.md` / `CREDITS.md` for bundled runtimes, ML models, fonts, samples. |
| **C. Web / Interactive / Art** | Live demo URL in GitHub `homepage` AND top of README + 2-command local run. | 2–3 interaction GIFs; if audio is a feature, include an inline video/MP4 or bundled CC0 sample. | `LICENSE` compatible with `embed.js` / reuse snippets; credit shaders, stems, fonts. |
| **D. Hardware / Bridge / Plugin** | Exact install command (`bb plugin install`, `openclaw plugins install`) + real user config snippet. | **Real photo/video of hardware or live host app** (no `mock-read` stubs or fake IP mocks). Mermaid wiring + Permissions table + `Field Notes`. | `LICENSE` + protocol/donor credits + security surface note. |
| **E. Catalog / Monorepo / Skills** | Exact copy/install command per item (naming real paths) + link to each sub-repo. | Preview strip covering **every** featured item (never reuse a screenshot from another repo). Concrete 1-line descriptions. | Explicit `LICENSE` matching copy/install instructions. |

---

## Automated Workflow (6 Phases)

### Phase 0 — Auto-Scan & Gap-Driven Author Questionnaire
1. **15-Second Auto-Scan:** Inspect `git ls-files`, build manifests, `LICENSE`, `docs/media/`, CI, and GitHub metadata (`gh api repos/<owner>/<repo>`). Detect **Project Type (A–E)** and build a **Gap List**.
2. **Targeted Author Questionnaire:** Ask only what the code cannot answer using [`references/questionnaire.md`](references/questionnaire.md) (with a `(Recommended)` default on every question):
   - Project type, target reader, and 1-sentence hook.
   - Install/distribution path (`npm`, GitHub Releases, `git clone`, live URL).
   - Real visual proof to capture or include.
   - License (`MIT` / `Apache-2.0` / `MPL-2.0` / `AGPL-3.0` / `All Rights Reserved`) + third-party credits.
   - Privacy redlines (internal agent docs, client traces, personal IPs/hardware, UI language).

### Phase 1 — Clean-Clone Truth Audit & Scrub
1. Work in a clean clone (never dirty an active development worktree).
2. **Zero Bait-and-Switch:** Every feature, UI screen, CLI command, and file path described in README must exist in `git ls-files`. Never pitch unbuilt `"Proposed design. Imagine..."` vaporware.
3. **Scrub Internal Debris:** Remove `DECISIONS.md`, `CANON_*.md`, `HANDOFF*.md`, `example-todos/SKILL.md`, internal plans, client leaks, and personal plists.
4. **Verify Sources & License:** Ensure root `LICENSE` is standard SPDX (never `NOASSERTION`) and matches install instructions. Create `THIRD_PARTY.md` / `CREDITS.md` where needed.
5. **Verify Real Build & Tests:** Run the exact Quick Start and test commands on this commit.

### Phase 2 — Real Visual Proof & Visual QA
1. Capture real proof per the Project-Type Matrix.
2. **GIF Spec:** FFmpeg `lanczos` scale + `palettegen=max_colors=128..192` + `paletteuse=dither=bayer`, **1.0–3.0 MB**, trim blank first frames.
3. Commit assets in `docs/media/` (no external hotlinks); use inline `![alt](...)` / `<img src="..." />`; inspect every frame visually before committing.

### Phase 3 — High-Craft GitHub Formatting
Apply [`references/gold-template.md`](references/gold-template.md):
- Centered Hero + 3–4 flat-square badges + anchor nav bar.
- Above-the-fold proof (`<table>` GIFs, `<picture>`, or terminal transcript).
- Architectural comparison table + Mermaid flow + **Entrypoint Map**.
- Deterministic Quick Start + Honest Limits / Field Notes + `<details>` drawers + Credits & License.

### Phase 4 — Mechanical Pre-Publish Gate (Fail-Closed)
Run the bundled audit script on the target repository:
```bash
python3 scripts/audit-repo.py /path/to/repo --strict
```
Any ERROR blocks publishing: broken relative links, hardcoded home paths/LAN IPs, internal debris in tree, install-vs-no-license contradiction, compliance-bot CYA phrasing, or version drift.

### Phase 5 — Publish, Metadata & Catalog Sync
1. Push to approved remote (`main`).
2. Set GitHub `description`, **3–6 accurate `topics`**, and `homepage` (`gh repo edit ...`).
3. Sync parent portfolio catalog if applicable and verify live rendering on desktop and mobile.

---

## SemVer Update Policy (For Maintaining This Flow)

Track every update to this flow using [`scripts/bump-version.py`](scripts/bump-version.py) so `versions.json`, `SKILL.md`, `package.json`, and `CHANGELOG.md` stay atomically synced:
- `patch` (`0.0.1` → `0.0.2`, `0.3.0` → `0.3.1`): wording fixes, new anti-patterns, extra regex checks.
- `minor` (`0.2.0` → `0.3.0`): new phases, project-type rules, CLI flags, or questionnaire blocks.
- `major` (`1.0.0` → `2.0.0`): breaking schema, workflow contract, or exit-code changes.
