# Sentinel Mexico · Official Agent Skills Cluster

[![Version](https://img.shields.io/badge/version-2.20.0-blue?style=for-the-badge)](package.json)
[![AgentSkills](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge&logo=sparkles&logoColor=white)](https://agentskills.io)
[![NodeJS](https://img.shields.io/badge/Node.js-v20+-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Bash](https://img.shields.io/badge/Shell-Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)](LICENSE)

> 🌐 **Language / Idioma / Langue / Язык / 语言:** [English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [中文](README.zh.md)

The official **Sentinel Mexico** Agent Skills Cluster engineered under the open [agentskills.io](https://agentskills.io) specification. This repository provides deterministic, Code-as-Skill agent capabilities for frontend craftsmanship, SEO/AEO/GEO content architecture, token budget governance, SemVer release automation, multi-target version synchronization, i18n parity, and institutional documentation across 30+ AI coding runtimes.

---

## Overview

Modern AI coding agents waste context tokens and introduce drift when forced to reason manually over repetitive parsing, release math, localization diffs, or UI quality gates. This cluster solves that by pairing concise `SKILL.md` contracts (<500 lines) with zero-dependency Python 3 engines (`scripts/`) and on-demand reference manuals (`references/`).

Every skill in the catalog follows progressive disclosure, deterministic JSON verdicts, and strict schema validation via [`catalog.json`](catalog.json) and [`catalog.schema.json`](catalog.schema.json), enabling teams inside and outside Sentinel Mexico to deploy standardized workflows into Antigravity, Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, and Windsurf.

---

## Key Features

- **Code-as-Skill Determinism:** Heavy inspections, AST/regex scans, SemVer calculations, and JSON-LD validations run in standard-library Python 3 scripts rather than multi-turn LLM reasoning loops.
- **Machine-Readable Registry:** All skills and categories are tracked in [`catalog.json`](catalog.json), validated against [`catalog.schema.json`](catalog.schema.json), and indexed in [`skills/README.md`](skills/README.md).
- **24-Hour Update Check Gate:** Governance skills include deterministic `check_update.py` runners with local caching and silent offline fallbacks.
- **Cross-Platform Deployment:** [`scripts/install-skill.sh`](scripts/install-skill.sh) deploys skills via symlink or copy across 40+ provider targets with automatic `.agents/skills/` deduplication.
- **Canonical Skills Catalog (17 Active Skills):**

| Skill | Category | Version | Purpose |
| :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](skills/api-mcp-cli-architect/README.md) ([SKILL](skills/api-mcp-cli-architect/SKILL.md)) | `arquitectura` | `1.2.0` | Polyglot hexagonal transport scaffolder (`--lang python\|ts\|js\|go\|rust`), 21-rule security auditor, `/llms.txt`/`.md` doc reach (`--reach-doc`), and missing MCP client discovery (`--check-mcp-reach`). |
| [`artisan-web-design`](skills/artisan-web-design/README.md) ([SKILL](skills/artisan-web-design/SKILL.md)) | `diseno` | `1.2.0` | Anti-AI-slop web design with optional archetypes (`--archetype custom`, `--brand-override`), UI library/font freedom, OKLCH/modern web APIs, 16:9 HTML slide decks, and Zip-Bomb/Zip-Slip hardened `.pptx` converter. |
| [`backend-core-governor`](skills/backend-core-governor/README.md) ([SKILL](skills/backend-core-governor/SKILL.md)) | `arquitectura` | `1.1.0` | Polyglot backend core governor (Python, TS/JS, Go, Rust, C#, Java, Kotlin, Dart, Swift, Elixir, C/C++, Zig) with selectable `--arch-style`, `.env.example` parity, anti-mock purge, and `.agent/backend-ledger.json`. |
| [`cluster-sync-governor`](skills/cluster-sync-governor/README.md) ([SKILL](skills/cluster-sync-governor/SKILL.md)) | `gobernanza` | `1.1.0` | Cluster catalog reconciliation (`--reconcile-catalog --auto-fix`), bilingual EN/ES README auditor (`--verify-bilingual-docs`), and semantic trigger-collision auditor (`--audit-triggers`). |
| [`db-migration-governor`](skills/db-migration-governor/README.md) ([SKILL](skills/db-migration-governor/SKILL.md)) | `arquitectura` | `1.1.0` | Multi-engine SQL & NoSQL schema governor (`--dialect`) with selectable `--id-strategy`, `--delete-policy`, and `--tenancy-policy` via `.agent/project-blueprint.json`, zero-downtime DDL firewall, and executable `UP`/`ROLLBACK` plans. |
| [`git-push-governor`](skills/git-push-governor/README.md) ([SKILL](skills/git-push-governor/SKILL.md)) | `gobernanza` | `2.1.0` | Interactive Git push coordinator and case-insensitive idempotent dual-changelog synchronizer (`CHANGELOG.md`/`CHANGELOG-dev.md`) linked to `.agent/semver-ledger.json`. |
| [`i18n-governor`](skills/i18n-governor/README.md) ([SKILL](skills/i18n-governor/SKILL.md)) | `localizacion` | `2.1.0` | Universal i18n governor supporting any `--source-locale`, `.agent/project-blueprint.json` `custom_brand_terms` whitelisting, 51-language + BCP-47 catalog, `/locale/` normalization, and 100% parity auditing. |
| [`project-architect-governor`](skills/project-architect-governor/README.md) ([SKILL](skills/project-architect-governor/SKILL.md)) | `arquitectura` | `2.1.0` | Multi-device project architect and `grill-me` interviewer governed by `.agent/project-blueprint.json` with selectable `brand_profile`, polyglot `tech_stack`, optional `enabled_capabilities`, and case-insensitive root docs. |
| [`readme-generator`](skills/readme-generator/README.md) ([SKILL](skills/readme-generator/SKILL.md)) | `documentacion` | `2.1.0` | Polyglot README generator resolving author, brand, and license dynamically from `.agent/project-blueprint.json` and `LICENSE`, with `for-the-badge` Shields.io, 5-change cadence, and `--verify`. |
| [`sec-perf-governor`](skills/sec-perf-governor/README.md) ([SKILL](skills/sec-perf-governor/SKILL.md)) | `seguridad` | `1.1.0` | Polyglot security & performance governor (28 extensions) with context-aware runtime profiles (`--runtime-context`), additive ledger (`.agent/sec-perf-ledger.json`), tri-state verdicts, UX invariant, and approval gate. |
| [`semver-governor`](skills/semver-governor/README.md) ([SKILL](skills/semver-governor/SKILL.md)) | `gobernanza` | `2.1.0` | Polyglot SemVer 2.0.0 engine (`pyproject.toml`, `Cargo.toml`, `pubspec.yaml`, `composer.json`, `version.txt`, `.agent/semver-ledger.json`) without forcing `package.json`, `git diff` impact analysis, and rollback. |
| [`seo-aeo-geo-content-architect`](skills/seo-aeo-geo-content-architect/README.md) ([SKILL](skills/seo-aeo-geo-content-architect/SKILL.md)) | `contenido` | `1.1.0` | SEO, AEO, and GEO content architect with selectable AI visibility (`--visibility-policy`), `--tone-profile`, RAG chunking checks, GEO-bench density rules, JSON-LD `@graph` validator, and `robots.txt`/`llms.txt` governance. |
| [`spec-lock-governor`](skills/spec-lock-governor/README.md) ([SKILL](skills/spec-lock-governor/SKILL.md)) | `gobernanza` | `1.1.0` | Feature-freeze, AST/polyglot contract invariant locker, ADRs (`--record-adr`), cross-session handoff compiler (`.agent/CONTEXT_HANDOFF.md`), and control-plane shield. |
| [`theme-style-governor`](skills/theme-style-governor/README.md) ([SKILL](skills/theme-style-governor/SKILL.md)) | `diseno` | `2.2.0` | Universal visual architecture (`styles/` or `themes/`) with selectable `--theme-policy` (`dual-os\|dark-only\|light-only\|multi-theme`), WCAG AA contrast, zero-hardcoding & responsive scanners, and 60fps Zero-CLS motion (`--scan-motion`). |
| [`token-economy-governor`](skills/token-economy-governor/README.md) ([SKILL](skills/token-economy-governor/SKILL.md)) | `gobernanza` | `1.4.0` | Bidirectional token governor for incremental DSM topology maps, persistent AST CodeLedger & `--read-symbol`, SHA-256 quarantined script delegation, `--handoff`/`--resume`, and `--turn-summary`. |
| [`version-sync`](skills/version-sync/README.md) ([SKILL](skills/version-sync/SKILL.md)) | `automatizacion` | `2.1.0` | Universal polyglot version synchronizer connected to `.agent/semver-ledger.json`, `pubspec.yaml`, `pyproject.toml`, `Cargo.toml`, `composer.json`, and `version.txt` while shielding historical changelogs and lockfiles. |
| [`vibe-verify-governor`](skills/vibe-verify-governor/README.md) ([SKILL](skills/vibe-verify-governor/SKILL.md)) | `calidad` | `1.4.0` | `shell=False` runtime verification gate, anti-slop firewall, strict `ub-mode` (`--ub-gate`, `CRAP < 10`, `--mutate-check`), polyglot TDD (Python, TS/JS, Go, Rust), `--smoke-build`, flexible E2E (Playwright, Cypress, `--e2e-cmd`), and circuit breaker. |

---

## Architecture & Security

```mermaid
flowchart TD
    Agent["AI Coding Agent (Antigravity / Claude Code / Cursor)"] --> TokenGov["token-economy-governor (DSM Topology & CodeLedger)"]
    TokenGov --> ArchGov["project-architect-governor (.agent/project-blueprint.json)"]
    ArchGov --> SpecLock["spec-lock-governor (Contract Freeze & Anti-Regression)"]
    SpecLock --> Domain["Domain Builders (artisan-web-design / theme-style-governor / backend-core / db-migration / api-mcp-cli / seo-aeo-geo / i18n)"]
    Domain --> Verify["vibe-verify-governor (shell=False Gate & Circuit Breaker)"]
    Domain --> SecPerf["sec-perf-governor (Additive Security & Perf Audit)"]
    Verify --> Semver["semver-governor (.agent/semver-ledger.json)"]
    SecPerf --> Semver
    Semver --> Sync["version-sync (--verify / --sync)"]
    Semver --> Readme["readme-generator (5-Change Cadence & --verify)"]
    Sync --> Push["git-push-governor (Atomic Commit & Push)"]
    Readme --> Push
    ClusterSync["cluster-sync-governor (--reconcile-catalog & --audit-triggers)"] -. "17-Skill Parity & Trigger Shield" .-> Catalog["catalog.json & skills/*/SKILL.md"]
    Validate["scripts/validate-skills.sh"] -. "Schema & Line Gate" .-> Catalog
```

- **Zero External Dependencies:** All skill scripts execute purely on Python 3 standard library and POSIX Bash, eliminating third-party supply-chain risk during runtime execution.
- **No Credential Hardcoding & File Shielding:** Automated engines exclude `.git/`, `node_modules/`, lockfiles, and historical changelogs from destructive edits while scanning binaries (`\x00`) and oversized artifacts (`>2 MB`).
- **Validation Gate:** [`scripts/validate-skills.sh`](scripts/validate-skills.sh) enforces the `<500` line ceiling, `kebab-case` naming parity, `MIT` license declaration, single-level folder depth, and JSON Schema conformance against [`catalog.schema.json`](catalog.schema.json).

---

## Repository Structure

```text
Cluster-Skills-for-Agents-STLMexico/
├── scripts/
│   ├── install-skill.sh
│   └── validate-skills.sh
├── skills/
│   ├── api-mcp-cli-architect/
│   ├── artisan-web-design/
│   ├── backend-core-governor/
│   ├── cluster-sync-governor/
│   ├── db-migration-governor/
│   ├── git-push-governor/
│   ├── i18n-governor/
│   ├── project-architect-governor/
│   ├── readme-generator/
│   ├── sec-perf-governor/
│   ├── semver-governor/
│   ├── seo-aeo-geo-content-architect/
│   ├── spec-lock-governor/
│   ├── theme-style-governor/
│   ├── token-economy-governor/
│   ├── version-sync/
│   ├── vibe-verify-governor/
│   ├── README.md
│   └── README.es.md
├── templates/
│   └── skill-template/
├── catalog.json
├── catalog.schema.json
├── CHANGELOG.md
├── LICENSE
├── package.json
├── README.es.md
├── README.md
└── version.txt
```

---

## Getting Started & Installation

### Prerequisites
- `Python 3.10+`
- `Git` CLI
- `Bash` (Linux/macOS/WSL) or Node.js (`npx skills`) for remote installs

### Local Validation & Deployment

```bash
# 1. Clone the official Sentinel Mexico cluster
git clone https://github.com/Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico.git
cd Cluster-Skills-for-Agents-STLMexico

# 2. Validate all SKILL.md contracts and catalog.json schema
bash ./scripts/validate-skills.sh

# 3. Install a specific skill (or 'all') via symlink into project targets
./scripts/install-skill.sh \
  --skill all \
  --providers universal,antigravity,claude-code \
  --scope project \
  --method symlink \
  --force
```

### Direct Remote Installation

```bash
# Project scope
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <skill-name>

# Global user scope
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <skill-name> -g
```

### Provider Target Paths

| Provider | Project Scope | User Scope |
| :--- | :--- | :--- |
| **Universal (`.agents`)** | `.agents/skills/<skill-name>/` | `~/.config/agents/skills/<skill-name>/` |
| **Antigravity** | `.agent/skills/<skill-name>/` | `~/.gemini/antigravity/skills/<skill-name>/` |
| **Claude Code** | `.claude/skills/<skill-name>/` | `~/.claude/skills/<skill-name>/` |
| **Cursor** | `.agents/skills/<skill-name>/` | `~/.cursor/skills/<skill-name>/` |

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Skill Specification** | `agentskills.io` YAML Frontmatter + Markdown Contracts |
| **Deterministic Engines** | Python 3.10+ (Standard Library: `ast`, `re`, `json`, `urllib`, `hashlib`, `subprocess`) |
| **Automation & Tooling** | POSIX Bash (`install-skill.sh`, `validate-skills.sh`) |
| **Metadata & Schemas** | JSON Schema Draft 2020-12 (`catalog.schema.json`), `package.json`, `version.txt` |
| **Diagrams & Badges** | Mermaid (`flowchart`), Shields.io (`style=for-the-badge`) |

---

## Documentation & Changelogs

- **Multilingual Mirrors:** [`README.es.md`](README.es.md) · [`README.fr.md`](README.fr.md) · [`README.ru.md`](README.ru.md) · [`README.zh.md`](README.zh.md)
- **Skills Index:** [`skills/README.md`](skills/README.md)
- **Machine Registry & Schema:** [`catalog.json`](catalog.json) & [`catalog.schema.json`](catalog.schema.json)
- **Base Skill Template:** [`templates/skill-template/SKILL.md`](templates/skill-template/SKILL.md)
- **Release History:** [`CHANGELOG.md`](CHANGELOG.md)

---

## Contributing

1. Scaffold a new skill from the canonical template:
   ```bash
   cp -r templates/skill-template skills/<my-skill-name>
   ```
2. Keep `SKILL.md` under `500` lines, match `name` with the directory name in `kebab-case`, attribute `author` to `Sentinel Mexico`, and offload deep manuals to `references/`.
3. Register the skill in [`catalog.json`](catalog.json) and [`skills/README.md`](skills/README.md).
4. Run `bash ./scripts/validate-skills.sh` before opening a Pull Request toward `main`.

---

## License

This project is licensed under the **MIT License** — see [`LICENSE`](LICENSE) for full terms. Maintained by **Sentinel Mexico**.
