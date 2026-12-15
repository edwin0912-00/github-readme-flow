# Author Intake Questionnaire (`github-readme-flow`)

Use this questionnaire in two ways:
1. **Interactive mode (Recommended):** Your coding agent auto-scans the repo first (15 seconds) and asks only the unanswered questions below with `(Recommended)` defaults.
2. **Manual brief mode:** Copy this file as `README_BRIEF.md` (outside the public export), fill in the blanks in 2 minutes, and hand it to your agent.

---

## 1. Project Type, Audience & Hook
- **Project type:**
  - [ ] `A` — CLI / npm / PyPI / SDK / Library
  - [ ] `B` — Desktop / Mobile App (Swift, C++/Qt, Electron, iOS)
  - [ ] `C` — Web App / Interactive Demo / Visual Art
  - [ ] `D` — Hardware / Bridge / IoT / Plugin
  - [ ] `E` — Catalog / Monorepo / Skill Pack
- **Primary reader:**
  - [ ] Open-source users (`git clone` / install in < 2 minutes)
  - [ ] CTO / Senior Engineer / Investor showcase (60-second architectural scan)
  - [ ] Source-available preview (read-only showcase, no public install promises)
- **One-sentence hook** (what it does + why it beats the obvious alternative):
  > _Example: "Rest a finger on a MacBook trackpad and start a virtual V8."_

## 2. Install & Distribution
- **How should a stranger run it?**
  - [ ] Package manager (`npm install`, `npx`, `pip`, `brew`)
  - [ ] Pre-built binary in GitHub Releases (`.dmg`, `.pkg`, `.app`, `.vst3`)
  - [ ] Clean `git clone` + build from source
  - [ ] Live web URL (set in GitHub `homepage` + top of README)
- **Non-stock prerequisites** (OS version, Apple Silicon, `brew` tools, API keys, host apps):
  > _List exact versions and commands._

## 3. Real Visual & Interactive Proof
- **What real proof goes above the fold (first 600 px)?**
  - [ ] 2–3 animated GIFs of the real app (`1–3 MB`, trimmed first frame)
  - [ ] Real hardware photo / live host-app capture (no synthetic mocks)
  - [ ] Crisp terminal transcript / VHS GIF (no redundant stdout PNGs)
  - [ ] Live demo URL + interactive GIFs
- **UI language check:** Is the app UI in English? If not (e.g. Ukrainian), should we add a clear badge up front or translate fixtures?

## 4. Sources, Attribution & License
- **License (`LICENSE` file in root):**
  - [ ] `MIT` *(Recommended for open-source tools/skills)*
  - [ ] `Apache-2.0` / `MPL-2.0` / `AGPL-3.0`
  - [ ] `All Rights Reserved` *(note: removes `npm install` / copy-and-reuse instructions)*
- **Third-party sources to credit in `THIRD_PARTY.md` / `CREDITS.md`:**
  - Upstream forks / donor code:
  - ML models / weights / datasets:
  - Audio samples / fonts / icon packs:

## 5. Privacy Redlines & Catalog Sync
- **Scrub from public tree before pushing:**
  - [x] Internal agent files (`AGENTS.md`, `DECISIONS.md`, `CANON_*`, `HANDOFF*`, `example-todos/`, `superpowers/`)
  - [x] Client/partner files & internal codenames
  - [x] Personal hardware models, LAN/Tailscale IPs, personal `launchd` plists
  - [ ] Grey-area scrapers / private provider plugins
- **GitHub Metadata:**
  - Exact repo name & H1 (spell-checked):
  - 3–6 GitHub `topics`:
  - Parent portfolio catalog to sync (if any):
