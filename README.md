# Sentinel Mexico · Official Agent Skills Cluster

[![Version](https://img.shields.io/badge/version-2.17.0-blue?style=for-the-badge)](package.json)
[![AgentSkills](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge&logo=sparkles&logoColor=white)](https://agentskills.io)
[![NodeJS](https://img.shields.io/badge/Node.js-v20+-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Bash](https://img.shields.io/badge/Shell-Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)](LICENSE)

> 🌐 **Language / Idioma:** [English](README.md) | [Español](README.es.md)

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
- **Canonical Skills Catalog (16 Active Skills):**

| Skill | Category | Version | Purpose |
| :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](skills/api-mcp-cli-architect/README.md) ([SKILL](skills/api-mcp-cli-architect/SKILL.md)) | `arquitectura` | `1.1.0` | Hexagonal transport scaffolder, 21-rule security auditor, `/llms.txt`/`.md` doc reach (`--reach-doc`), and missing MCP client discovery (`--check-mcp-reach`). |
| [`artisan-web-design`](skills/artisan-web-design/README.md) ([SKILL](skills/artisan-web-design/SKILL.md)) | `diseno` | `1.1.0` | Anti-AI-slop web design, 18 curated archetypes, OKLCH/modern web APIs, 19-signal firewall, 16:9 HTML slide decks (`--scaffold-slides`), stdlib `.pptx` converter, and `--lint`/`--lint-slides`. |
| [`backend-core-governor`](skills/backend-core-governor/README.md) ([SKILL](skills/backend-core-governor/SKILL.md)) | `arquitectura` | `1.0.0` | Backend core governor for 100% `.env.example` parity, client-secret boundary, ORM/SQL safety, anti-mock purge, and `.agent/backend-ledger.json` handshake. |
| [`db-migration-governor`](skills/db-migration-governor/README.md) ([SKILL](skills/db-migration-governor/SKILL.md)) | `arquitectura` | `1.0.0` | Schema diffing, 10-rule zero-downtime DDL & data-security firewall, and mandatory executable `UP`/`ROLLBACK` SQL compiler via `.agent/db-schema-ledger.json`. |
| [`git-push-governor`](skills/git-push-governor/README.md) ([SKILL](skills/git-push-governor/SKILL.md)) | `gobernanza` | `2.0.0` | Interactive Git push coordinator and idempotent dual-changelog synchronizer linked to `.agent/semver-ledger.json`. |
| [`i18n-governor`](skills/i18n-governor/README.md) ([SKILL](skills/i18n-governor/SKILL.md)) | `localizacion` | `2.0.0` | Universal i18n governor with 51-language catalog, `/locale/` normalization, `--scan-hardcoded`, and 100% parity auditing. |
| [`project-architect-governor`](skills/project-architect-governor/README.md) ([SKILL](skills/project-architect-governor/SKILL.md)) | `arquitectura` | `2.0.0` | Multi-device project architect and `grill-me` decision-tree interviewer (`new`/`adaptation`/`integration`, 6 templates, 5 device overlays, automatic `i18n-governor` & `theme-style-governor` handshake). |
| [`readme-generator`](skills/readme-generator/README.md) ([SKILL](skills/readme-generator/SKILL.md)) | `documentacion` | `2.0.0` | Polyglot README generator (EN/ES/Bilingual) with `for-the-badge` Shields.io, 5-changelog cadence, custom block preservation, and `--verify`. |
| [`sec-perf-governor`](skills/sec-perf-governor/README.md) ([SKILL](skills/sec-perf-governor/SKILL.md)) | `seguridad` | `1.0.0` | Deterministic security auditor & performance governor with additive coverage ledger (`.agent/sec-perf-ledger.json`), tri-state verdicts, UX invariant, and approval gate. |
| [`semver-governor`](skills/semver-governor/README.md) ([SKILL](skills/semver-governor/SKILL.md)) | `gobernanza` | `2.0.0` | Polyglot SemVer 2.0.0 engine with `git diff` impact analysis, `>= 1.0.0` milestone graduation, anti-inflation ledger, and rollback. |
| [`seo-aeo-geo-content-architect`](skills/seo-aeo-geo-content-architect/README.md) ([SKILL](skills/seo-aeo-geo-content-architect/SKILL.md)) | `contenido` | `1.0.0` | SEO, AEO, and GEO content architect with RAG chunking checks, GEO-bench density rules, JSON-LD `@graph` validator, and `robots.txt`/`llms.txt` governance. |
| [`spec-lock-governor`](skills/spec-lock-governor/README.md) ([SKILL](skills/spec-lock-governor/SKILL.md)) | `gobernanza` | `1.1.0` | Feature-freeze, AST/polyglot contract invariant locker, ADRs (`--record-adr`), cross-session handoff compiler (`.agent/CONTEXT_HANDOFF.md`), and control-plane shield. |
| [`theme-style-governor`](skills/theme-style-governor/README.md) ([SKILL](skills/theme-style-governor/SKILL.md)) | `diseno` | `2.1.0` | Universal visual architecture (`styles/` or `themes/`), OS-adaptive `light`/`dark` parity, WCAG AA contrast, zero-hardcoding & responsive scanners, and 60fps Zero-CLS motion (`--scan-motion`). |
| [`token-economy-governor`](skills/token-economy-governor/README.md) ([SKILL](skills/token-economy-governor/SKILL.md)) | `gobernanza` | `1.4.0` | Bidirectional token governor for incremental DSM topology maps, persistent AST CodeLedger & `--read-symbol`, SHA-256 quarantined script delegation, `--handoff`/`--resume`, and `--turn-summary`. |
| [`version-sync`](skills/version-sync/README.md) ([SKILL](skills/version-sync/SKILL.md)) | `automatizacion` | `2.0.0` | Universal version synchronizer and drift auditor reading `.agent/semver-ledger.json` while shielding historical changelogs and lockfiles. |
| [`vibe-verify-governor`](skills/vibe-verify-governor/README.md) ([SKILL](skills/vibe-verify-governor/SKILL.md)) | `calidad` | `1.3.0` | Runtime verification gate, anti-slop firewall, strict `ub-mode` (`--ub-gate`, `CRAP < 10`, `--mutate-check`, `--audit-minimal-edit`, `--audit-assertions`), TDD (`--audit-tdd`), `--smoke-build`, Playwright E2E, and circuit breaker. |

---

## Architecture & Security

```mermaid
flowchart TD
    Agent["AI Coding Agent (Antigravity / Claude Code / Cursor)"] --> TokenGov["token-economy-governor (DSM Topology & Vault)"]
    TokenGov --> SpecLock["spec-lock-governor (Contract Freeze & Anti-Regression)"]
    SpecLock --> Domain["Domain Skills (artisan-web-design / backend-core / db-migration / api-mcp-cli / seo-aeo-geo / i18n)"]
    Domain --> Verify["vibe-verify-governor (Runtime Gate & Circuit Breaker)"]
    Domain --> SecPerf["sec-perf-governor (Additive Security & Perf Audit)"]
    Verify --> Semver["semver-governor (.agent/semver-ledger.json)"]
    SecPerf --> Semver
    Semver --> Sync["version-sync (--verify / --sync)"]
    Semver --> Readme["readme-generator (5-Change Cadence & --verify)"]
    Sync --> Push["git-push-governor (Atomic Commit & Push)"]
    Readme --> Push
    Validate["scripts/validate-skills.sh"] -. "Schema & Line Gate" .-> Catalog["catalog.json & skills/*/SKILL.md"]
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

- **Spanish Mirror:** [`README.es.md`](README.es.md)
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
