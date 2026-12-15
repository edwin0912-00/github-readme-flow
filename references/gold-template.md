# Gold GitHub README Formatting Reference (`github-readme-flow`)

Based on Ghostty, Zed, OrbStack, Raycast, and flagship engineering showcases.
Optimized simultaneously for **Human 60-second scanning** and **AI coding agent execution**.

---

## 1. Hero Block + Navigation Bar (Centered, Restrained)

```markdown
<div align="center">

<img src="docs/media/app-icon.png" alt="ProjectName" width="112" height="112" />

# ProjectName

**One crisp sentence naming what it does and why it exists.**

Core Engine · Key Capability 1 · Key Capability 2 · Key Capability 3

![Platform](https://img.shields.io/badge/macOS-15%2B%20Apple%20Silicon-000000?style=flat-square&logo=apple)
![Stack](https://img.shields.io/badge/Engine-Swift%20%2B%20Metal-F05138?style=flat-square&logo=swift&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-120%20Passing-2EA043?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

[Quick Start](#quick-start) · [How It Works](#how-it-works) · [Benchmarks](#benchmarks) · [Architecture](#architecture) · [Limits](#limits)

</div>
```

**Rules:** Max 3–4 `flat-square` badges. No rainbow walls. If a live demo exists, add `[Live Demo](https://...)` first in the nav bar AND set GitHub `homepage`.

---

## 2. Above-the-Fold Motion Proof (First 600 px)

### Option A — 3-Column Animated GIF Showcase (Desktop / Visual / Web Apps)
```markdown
<table>
  <tr>
    <td width="33%" align="center">
      <img src="docs/media/demo-1.gif" alt="Feature 1" width="100%" /><br />
      <sub><b>Feature 1</b><br />One concrete line explaining what moves.</sub>
    </td>
    <td width="34%" align="center">
      <img src="docs/media/demo-2.gif" alt="Feature 2" width="100%" /><br />
      <sub><b>Feature 2</b><br />Measured result or hard edge case solved.</sub>
    </td>
    <td width="33%" align="center">
      <img src="docs/media/demo-3.gif" alt="Feature 3" width="100%" /><br />
      <sub><b>Feature 3</b><br />Real output from the native engine.</sub>
    </td>
  </tr>
</table>
```

### Option B — Theme-Aware Hero Image (Light / Dark GitHub Swap)
```markdown
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/media/hero-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="docs/media/hero-light.png" />
    <img src="docs/media/hero-dark.png" alt="Workspace" width="880" />
  </picture>
  <br />
  <sub><b>Workspace overview</b> — live timeline, inspector, and batch queue.</sub>
</p>
```

### Option C — CLI / Library Instant Proof (Zero Useless Terminal PNGs)
````markdown
```bash
$ python3 scripts/audit-repo.py .
[PASS] /path/to/repo (E: Catalog / Skill Pack)
  files=12 readme=5840ch license=yes
```
````

---

## 3. Architectural Moat (OrbStack Comparison Table)

```markdown
## Why Native Engine

| Capability | Typical Wrapper | ProjectName |
| --- | --- | --- |
| **Preview vs. Export** | Separate pipelines (drift) | **Single compositor** (`Sources/Engine/Compositor.swift`) |
| **Latency** | Full-file re-encode | **`< 33 ms`** off-MainActor scrub |
| **Dependencies** | External runtime required | **Self-contained** single binary |
```

---

## 4. Human + AI Readability: Deterministic Install & Entrypoint Map

### Quick Start (Copy-Pasteable From Zero)
````markdown
## Quick Start

**Requirements:** macOS 15+ (Apple Silicon), Node.js `>= 22`, `brew install ripgrep`.

```bash
# Option 1 — Install via npm (for CLI / SDK projects)
npm install -g <package-name>
<package-name> --help

# Option 2 — Run from a clean clone
git clone https://github.com/<owner>/<repo>.git
cd <repo>
npm ci
npm test
```
````

### Codebase Entrypoint Map (For Senior Engineers & AI Coding Agents)
```markdown
## Architecture & Entrypoint Map

| Component | Path | Role |
| --- | --- | --- |
| **CLI Entrypoint** | [`bin/cli.mjs`](bin/cli.mjs) | Argument parsing, exit codes, JSON output |
| **Core Engine** | [`src/engine.ts`](src/engine.ts) | Primary transform & invariant checks |
| **Test Suite** | [`test/engine.test.mjs`](test/engine.test.mjs) | Run via `npm test` (offline, zero network) |
```

---

## 5. Collapsible Dense Proofs (`<details>` Drawers)

```markdown
<details>
<summary><b>Measured Benchmarks &amp; Kill Criteria (GO / NO-GO)</b></summary>
<br />

| Candidate | Hardware & Input | Measured Result | Verdict | Script |
| --- | --- | --- | --- | --- |
| **Approach A** | M2 Max · 1080p 30s | **12.1 dB SDR**, 1.8 s | **GO** | [`bench/run.mjs`](bench/run.mjs) |
| **Approach B** | M2 Max · 1080p 30s | OOM at frame 26 | **NO-GO** | [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md) |

</details>
```

---

## 6. Limits, Field Notes, Sources & License

```markdown
## Limits & Field Notes

- **OS / Scope:** macOS 15+ Apple Silicon only.
- **Permissions / Network:** Binds `127.0.0.1:8787` locally; requires Screen Recording permission.
- **Field Note:** Explain one real non-obvious gotcha you actually solved in production.

## Credits, Sources & License

- Built on [UpstreamLib](https://github.com/...) (MIT). Full attributions: [`THIRD_PARTY.md`](THIRD_PARTY.md).
- Licensed under the [MIT License](LICENSE).
```
