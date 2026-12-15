<div align="center">

# github-readme-flow

**Turn any engineering repository into a Ghostty/Zed/OrbStack-grade GitHub showcase — readable by humans in 60 seconds and executable by AI coding agents on the first try.**

Automated Repo Auto-Scan · Targeted Author Questionnaire · Project-Type Proof Matrix (A–E) · Zero-Dependency Pre-Publish Audit Gate · SemVer Release Tracking

![Version](https://img.shields.io/badge/Version-0.3.0-000000?style=flat-square)
![Runtime](https://img.shields.io/badge/Python-3.10%2B%20stdlib%20only-3776AB?style=flat-square&logo=python&logoColor=white)
![Agents](https://img.shields.io/badge/Works%20With-Claude%20%7C%20Codex%20%7C%20Antigravity%20%7C%20Cursor-2EA043?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

[Quick Start](#quick-start) · [How It Works](#how-it-works) · [Project-Type Matrix](#project-type-matrix) · [Architecture](#architecture--entrypoint-map) · [Versioning](#semver-versioning--implications) · [Limits](#limits)

</div>

---

```text
$ python3 scripts/audit-repo.py . --strict
[PASS] /path/to/github-readme-flow (E: Catalog / Skill Pack)
  files=12 readme=6120ch license=yes
```

Most AI-written READMEs fail in predictable ways: broken relative links, `npm install` commands paired with `"no license to reuse"`, synthetic mock screenshots of hardware apps, leaked internal agent files (`DECISIONS.md`, `HANDOFF.md`), and defensive compliance-bot disclaimers.

**`github-readme-flow`** pairs a structured **author intake questionnaire** with a **6-phase automated workflow** and a **zero-dependency Python audit gate** (`scripts/audit-repo.py`) that catches those defects before `git push`.

| Dimension | Typical AI README Sweep | `github-readme-flow` |
| --- | --- | --- |
| **Context Gathering** | Guesses license, audience, and privacy redlines | **15s auto-scan + Gap List** → asks only what code cannot answer |
| **Human Readability** | Wall of text or compliance-lawyer disclaimers | **60–90s scan:** centered Hero, 3–4 badges, GIF strip, `<details>` |
| **AI Agent Readability** | Missing `git clone`, vague deps, hidden entrypoints | **Deterministic Quick Start** + **Entrypoint Map** (`Component \| Path \| Role`) |
| **Project Fit** | One generic template for every repo | **5-type Matrix (A–E):** CLI/npm, Desktop, Web, Hardware, Catalog |
| **Verification** | Manual eyeballing | **Fail-closed CLI gate** (`scripts/audit-repo.py`) + GitHub Actions CI |

---

## Quick Start

**Requirements:** `git`, `bash`, and Python `3.10+` (standard library only — zero `pip` or `npm` dependencies).

### 1. Install the skill for your coding agent
```bash
git clone https://github.com/edwin0912-00/github-readme-flow.git
cd github-readme-flow
./install.sh
```
`install.sh` copies `SKILL.md`, `versions.json`, `references/`, and `scripts/` into `~/.agents/skills/github-readme-flow` and any detected `~/.claude/skills` or `~/.codex/skills` directories (or pass `./install.sh --target /custom/path`).

### 2. Audit any repository right now
```bash
python3 scripts/audit-repo.py /path/to/your-repo
python3 scripts/audit-repo.py /path/to/your-repo --json --strict
```

### 3. Run the flow inside your coding agent
Prompt Claude Code, Codex, Antigravity, or Cursor inside any repository:
> *"Use `github-readme-flow` to scan this repository, ask me the intake questions, and prepare a flagship GitHub README + hygiene check."*

### 4. Verify this repository locally
```bash
python3 -m unittest discover -s tests -v
python3 scripts/audit-repo.py . --strict
```

---

## How It Works

```mermaid
flowchart LR
    SCAN["Phase 0.1<br/>15s Auto-Scan &amp; Gap List"] --> ASK["Phase 0.2<br/>Author Questionnaire<br/>(Only Missing Context)"]
    ASK --> AUDIT["Phase 1<br/>Clean-Clone Truth Audit<br/>&amp; Debris Scrub"]
    AUDIT --> PROOF["Phase 2<br/>Real Visual / CLI Proof<br/>&amp; Frame QA"]
    PROOF --> FORMAT["Phase 3<br/>Gold GitHub Formatting<br/>(Human + AI Readability)"]
    FORMAT --> GATE["Phase 4<br/>scripts/audit-repo.py<br/>Fail-Closed Gate"]
    GATE --> PUB["Phase 5<br/>Push, Topics, Homepage<br/>&amp; Catalog Sync"]
```

---

## Project-Type Matrix

Different repositories require different proof, installation paths, and attribution. The workflow auto-detects the type and enforces its rules:

| Type | Install Requirement | Visual / Proof Requirement | Sources & License |
| --- | --- | --- | --- |
| **A. CLI / npm / PyPI / SDK** | `npm i` / `npx` / `pip` / `brew` + `git clone` dev path + 5-line input→output | Terminal GIF (VHS) or fenced transcript (never a PNG duplicating stdout) | SPDX `LICENSE` matching manifest + upstream library credits |
| **B. Desktop / Mobile App** | Release binary (`.dmg`/`.pkg`) or verified full build chain + OS/arch | 2–3 real native app GIFs (`1–3 MB`) + real workspace shot (no Chromium mocks) | `LICENSE` + `THIRD_PARTY.md` for runtimes, ML models, fonts, samples |
| **C. Web / Interactive / Art** | Live demo URL in `homepage` + top of README + 2-command local run | 2–3 interaction GIFs + playable video/audio if sound is a feature | `LICENSE` compatible with embed/reuse snippets + asset credits |
| **D. Hardware / Bridge / Plugin** | Exact host install command + real user config snippet | Real photo/video of physical device or live host app + Mermaid + `Field Notes` | `LICENSE` + protocol/donor credits + permissions/ports table |
| **E. Catalog / Monorepo / Skills** | Copy/install command with real paths + links to sub-repos | Preview strip covering every featured item (never another repo's screenshot) | Root `LICENSE` matching copy/install instructions |

<details>
<summary><b>Preview the 5-part Author Intake Questionnaire</b> (full template in <code>references/questionnaire.md</code>)</summary>
<br />

1. **Project Type, Audience & Hook** — confirm auto-detected type (`A–E`), primary reader (open-source user / CTO showcase / preview), and 1-sentence value hook.
2. **Install & Distribution** — package manager (`npm`/`pip`/`brew`), GitHub Releases binary, `git clone`, or live web URL + non-stock prerequisites.
3. **Real Visual & Interactive Proof** — existing media vs. real captures needed + UI language check.
4. **Sources, Attribution & License** — SPDX license choice (`MIT`, `Apache-2.0`, `MPL-2.0`, `AGPL-3.0`, or `All Rights Reserved`) + third-party models/samples/forks to credit.
5. **Privacy Redlines & Metadata** — scrub internal agent docs (`DECISIONS.md`, `CANON_*`, `HANDOFF*`, `example-todos/`), client traces, personal IPs/hardware, plus confirm 3–6 GitHub `topics`.

</details>

---

## Architecture & Entrypoint Map

| Component | Path | Role |
| --- | --- | --- |
| **Agent Skill** | [`SKILL.md`](SKILL.md) | 6-phase workflow, Dual-Audience Human+AI rules, Project-Type Matrix |
| **Gold Formatting Blueprint** | [`references/gold-template.md`](references/gold-template.md) | Copy-paste GitHub Markdown/HTML blocks (Hero, GIF table, `<picture>`, `<details>`) |
| **Author Questionnaire** | [`references/questionnaire.md`](references/questionnaire.md) | Structured 5-part intake form for interactive or manual brief mode |
| **Pre-Publish Audit Gate** | [`scripts/audit-repo.py`](scripts/audit-repo.py) | Zero-dependency Python CLI checking links, leaks, debris, license, CYA slop, readability |
| **SemVer Bump CLI** | [`scripts/bump-version.py`](scripts/bump-version.py) | Atomically bumps `versions.json`, `SKILL.md`, `package.json`, and `CHANGELOG.md` |
| **Release Manifest** | [`versions.json`](versions.json) | Machine-readable version history with `bump` level, `changes`, and `implications` |
| **Installer** | [`install.sh`](install.sh) | Installs the skill into `~/.agents/skills`, `~/.claude/skills`, and `~/.codex/skills` |
| **Test Suite** | [`tests/test_flow.py`](tests/test_flow.py) | `unittest` coverage for audit gate, negative cases, SemVer bumper, and version sync |

---

## SemVer Versioning & Implications

Every change to the flow is tracked in both machine-readable [`versions.json`](versions.json) and human-readable [`CHANGELOG.md`](CHANGELOG.md) with explicit **`implications`** (what changes for agents and repositories):

| Level | Pattern | When to use |
| --- | --- | --- |
| **`patch`** | `0.0.1` → `0.0.2`, `0.3.0` → `0.3.1` | Wording refinements, new anti-patterns, extra regex checks in `audit-repo.py` |
| **`minor`** | `0.2.0` → `0.3.0` | New workflow phases, project-type rules, CLI flags, or questionnaire blocks |
| **`major`** | `1.0.0` → `2.0.0` | Breaking changes to workflow contract, `versions.json` schema, or gate exit codes |

Bump a release atomically:
```bash
python3 scripts/bump-version.py patch \
  --summary "Check dead internal #anchors" \
  --change "Added Markdown heading anchor validation in audit-repo.py" \
  --implication "CI now fails if an anchor nav link points to a missing heading."
```

---

## Limits

- `scripts/audit-repo.py` checks static structure, relative paths, leaks, debris, license parity, and known CYA patterns — it does not visually inspect images or execute the target repository's own build/test suite (those run in Phases 1–2 of the agent workflow).
- GitHub metadata checks (`topics`, `homepage`, `description`) require the GitHub CLI (`gh`) during Phase 5.

## License

Licensed under the [MIT License](LICENSE).
