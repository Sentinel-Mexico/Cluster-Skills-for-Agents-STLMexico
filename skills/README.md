# Sentinel Mexico · Skills Catalog

> 🌐 **Language / Idioma:** [English](README.md) | [Español](README.es.md)

This directory hosts the official **Agent Skills** created by **Sentinel Mexico** under the open [agentskills.io](https://agentskills.io/specification) standard. Each skill lives in its own dedicated subdirectory (`skills/<skill-name>/`) and stays synchronized with the master registry [`../catalog.json`](../catalog.json).

---

## Registered Skills (16 Active Skills)

| Skill | Category | Version | Status | Documentation | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](api-mcp-cli-architect/README.md) | `arquitectura` | `1.1.0` | `active` | [`SKILL.md`](api-mcp-cli-architect/SKILL.md) | Hexagonal transport architect, security-first scaffolder, 21-rule protocol auditor, external `/llms.txt`/`.md` doc reach (`--reach-doc`), and missing MCP client discovery (`--check-mcp-reach`). |
| [`artisan-web-design`](artisan-web-design/README.md) | `diseno` | `1.1.0` | `active` | [`SKILL.md`](artisan-web-design/SKILL.md) | Unified anti-AI-slop web design, 18 curated archetypes, OKLCH/modern web APIs, 19-signal firewall, zero-dependency 16:9 HTML slide decks (`--scaffold-slides`), stdlib `.pptx` converter (`--convert-pptx`), and `--lint`/`--lint-slides`. |
| [`backend-core-governor`](backend-core-governor/README.md) | `arquitectura` | `1.0.0` | `active` | [`SKILL.md`](backend-core-governor/SKILL.md) | Deterministic backend core, ORM/SQL data safety, `.env.example` 100% parity, client-secret boundary, anti-mock purge, and `.agent/backend-ledger.json` handshake. |
| [`db-migration-governor`](db-migration-governor/README.md) | `arquitectura` | `1.0.0` | `active` | [`SKILL.md`](db-migration-governor/SKILL.md) | Deterministic schema diffing, 10-rule zero-downtime DDL & data-security firewall, and executable `UP`/`ROLLBACK` SQL compiler across Prisma, Drizzle, Python ORMs, and SQL via `.agent/db-schema-ledger.json`. |
| [`git-push-governor`](git-push-governor/README.md) | `gobernanza` | `2.0.0` | `active` | [`SKILL.md`](git-push-governor/SKILL.md) | Interactive Git push coordinator and idempotent dual-changelog synchronizer (`changelog.md`/`changelog-dev.md`) linked to `.agent/semver-ledger.json`. |
| [`i18n-governor`](i18n-governor/README.md) | `localizacion` | `2.0.0` | `active` | [`SKILL.md`](i18n-governor/SKILL.md) | Universal i18n governor with primary language + 51-language catalog, `/locale/` normalization, `--scan-hardcoded`, placeholder checks, and 100% parity auditing. |
| [`project-architect-governor`](project-architect-governor/README.md) | `arquitectura` | `2.0.0` | `active` | [`SKILL.md`](project-architect-governor/SKILL.md) | Multi-device project architect and `grill-me` decision-tree interviewer (`new`/`adaptation`/`integration`, 6 templates, 5 device overlays, automatic `i18n-governor` & `theme-style-governor` handshake). |
| [`readme-generator`](readme-generator/README.md) | `documentacion` | `2.0.0` | `active` | [`SKILL.md`](readme-generator/SKILL.md) | Polyglot `README.md` generator (EN/ES/Bilingual) with interactive module selection, 25+ `for-the-badge` Shields.io, 5-change cadence, custom block preservation, and `--verify`. |
| [`sec-perf-governor`](sec-perf-governor/README.md) | `seguridad` | `1.0.0` | `active` | [`SKILL.md`](sec-perf-governor/SKILL.md) | Deterministic security auditor & performance governor with additive coverage ledger (`.agent/sec-perf-ledger.json`), tri-state adversarial verdicts, UX invariant, and human approval gate. |
| [`semver-governor`](semver-governor/README.md) | `gobernanza` | `2.0.0` | `active` | [`SKILL.md`](semver-governor/SKILL.md) | Polyglot SemVer 2.0.0 engine with `git diff` impact analysis, `>= 1.0.0` milestone graduation, anti-inflation ledger, pre-releases, reclassification, and atomic rollback. |
| [`seo-aeo-geo-content-architect`](seo-aeo-geo-content-architect/README.md) | `contenido` | `1.0.0` | `active` | [`SKILL.md`](seo-aeo-geo-content-architect/SKILL.md) | SEO, AEO, and GEO content architect featuring RAG chunking checks, GEO-bench citation density, E-E-A-T 2.0 rules, JSON-LD `@graph` validator, and `robots.txt`/`llms.txt` governance. |
| [`spec-lock-governor`](spec-lock-governor/README.md) | `gobernanza` | `1.1.0` | `active` | [`SKILL.md`](spec-lock-governor/SKILL.md) | Deterministic feature-freeze, AST/polyglot contract invariant locker, ADRs (`--record-adr`), cross-session handoff compiler (`.agent/CONTEXT_HANDOFF.md`), and control-plane shield. |
| [`theme-style-governor`](theme-style-governor/README.md) | `diseno` | `2.1.0` | `active` | [`SKILL.md`](theme-style-governor/SKILL.md) | Universal visual architecture (`styles/` or `themes/`), OS-adaptive `light`/`dark` parity, WCAG AA contrast, zero-hardcoding scanner, 100% responsive shield, and aesthetic-agnostic 60fps Zero-CLS motion (`--scan-motion`). |
| [`token-economy-governor`](token-economy-governor/README.md) | `gobernanza` | `1.4.0` | `active` | [`SKILL.md`](token-economy-governor/SKILL.md) | Bidirectional token governor building DSM topology maps, persistent AST CodeLedger with surgical slicing (`--codeledger-sync`, `--inspect-ledger`, `--read-symbol`), SHA-256 quarantined script delegation (`--register-script`, `--delegate-script`), `--handoff`/`--resume`, and `--turn-summary`. |
| [`version-sync`](version-sync/README.md) | `automatizacion` | `2.0.0` | `active` | [`SKILL.md`](version-sync/SKILL.md) | Universal version synchronizer and drift auditor connected to `.agent/semver-ledger.json` for manifests, UI components, constants, and README badges while shielding changelogs and lockfiles. |
| [`vibe-verify-governor`](vibe-verify-governor/README.md) | `calidad` | `1.3.0` | `active` | [`SKILL.md`](vibe-verify-governor/SKILL.md) | Runtime verification gate, anti-slop firewall, strict 3-phase `ub-mode` (`--ub-gate`, `CRAP < 10`, `--audit-minimal-edit`, `--audit-assertions`, `--mutate-check`), closed-loop TDD (`--audit-tdd`), `--smoke-build`, Playwright E2E, and circuit breaker. |

---

## Available Categories

Valid categories are defined in [`../catalog.json`](../catalog.json):

| ID (`category`) | Name | Purpose |
| :--- | :--- | :--- |
| `arquitectura` | Architecture | Project architecture and multi-device scaffolding |
| `automatizacion` | Automation | Workflow automation and repetitive task execution |
| `calidad` | Quality | Testing, QA, linting, and code review |
| `contenido` | Content, SEO/AEO & GEO | Content architecture, organic search, answer engines, and LLM citability |
| `diseno` | Design & Frontend | Art direction, design systems, handcrafted UI, and modern web platform |
| `documentacion` | Documentation | Technical documentation, changelogs, and guides |
| `gobernanza` | Governance | Standards, versioning, Git workflows, and internal compliance |
| `localizacion` | Internationalization & Localization | Multilingual i18n, `/locale/` dictionaries, key parity, and zero-hardcoding policy |
| `operaciones` | Operations | DevOps, deployment, observability, and infrastructure |
| `seguridad` | Security | Auditing, hardening, and security best practices |

---

## Skill Structure

```text
skills/<skill-name>/
├── SKILL.md           # Required: YAML frontmatter contract & execution workflow (<500 lines)
├── README.md          # Required: Primary English documentation for the skill
├── README.es.md       # Required: Spanish mirror documentation for the skill
├── scripts/           # Optional: Deterministic stdlib-only scripts (Python, Bash, Node.js)
├── references/        # Optional: Technical manuals and specifications loaded on demand
└── assets/            # Optional: Templates, JSON presets, or static resources
```

---

## How to Add a New Skill

1. Copy the base template to a new `kebab-case` directory:
   ```bash
   cp -r templates/skill-template skills/<skill-name>
   ```
2. Edit `skills/<skill-name>/SKILL.md`, `README.md` (English primary), and `README.es.md` (Spanish mirror):
   - Ensure `name` in YAML frontmatter matches `<skill-name>` identically.
   - Define `description` as a clear activation contract (`<= 1024` chars) and keep the file under `500` lines.
   - Declare `license: MIT` and `Sentinel Mexico` in author metadata.
3. Register the skill in [`../catalog.json`](../catalog.json) inside `"skills"` conforming to [`../catalog.schema.json`](../catalog.schema.json).
4. Add the corresponding row in this file ([`README.md`](README.md)), [`README.es.md`](README.es.md), and root [`../README.md`](../README.md) / [`../README.es.md`](../README.es.md).

---

[← Back to Root Repository Documentation](../README.md)
