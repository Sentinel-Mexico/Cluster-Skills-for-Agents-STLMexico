# Sentinel Mexico · Cluster Officiel d'Agent Skills

[![Version](https://img.shields.io/badge/version-2.20.0-blue?style=for-the-badge)](package.json)
[![AgentSkills](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge&logo=sparkles&logoColor=white)](https://agentskills.io)
[![NodeJS](https://img.shields.io/badge/Node.js-v20+-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Bash](https://img.shields.io/badge/Shell-Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)](LICENSE)

> 🌐 **Language / Idioma / Langue / Язык / 语言:** [English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [中文](README.zh.md)

Le cluster officiel d'**Agent Skills** de **Sentinel Mexico** conçu selon le standard ouvert [agentskills.io](https://agentskills.io). Ce dépôt fournit des capacités déterministes *Code-as-Skill* pour le design web artisanal, l'architecture de contenu SEO/AEO/GEO, la gouvernance des budgets de tokens, l'automatisation des versions SemVer, la synchronisation multi-manifestes, la parité i18n et la documentation institutionnelle sur plus de 30 environnements d'exécution d'agents IA.

---

## Vue d'ensemble

Les agents de programmation IA gaspillent des jetons de contexte et introduisent des dérives lorsqu'ils raisonnent manuellement sur des analyses répétitives, le calcul de versions, les écarts de localisation ou les portes de qualité UI. Ce cluster résout ce problème en associant des contrats `SKILL.md` concis (<500 lignes) à des moteurs déterministes Python 3 sans dépendances externes (`scripts/`) et à des manuels de référence à la demande (`references/`).

Chaque skill du catalogue suit la divulgation progressive, des verdicts JSON déterministes et une validation de schéma stricte via [`catalog.json`](catalog.json) et [`catalog.schema.json`](catalog.schema.json), permettant aux équipes internes et externes à Sentinel Mexico de déployer des workflows standardisés dans Antigravity, Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot et Windsurf.

---

## Fonctionnalités Clés

- **Déterminisme *Code-as-Skill* :** Les inspections lourdes, analyses AST/regex, calculs SemVer et validations JSON-LD s'exécutent dans des scripts Python 3 standard plutôt que dans des boucles de raisonnement LLM coûteuses.
- **Registre lisible par machine :** Toutes les skills et catégories sont suivies dans [`catalog.json`](catalog.json), validées contre [`catalog.schema.json`](catalog.schema.json) et indexées dans [`skills/README.fr.md`](skills/README.fr.md).
- **Porte de vérification sous 24 heures :** Les skills de gouvernance incluent des scripts déterministes `check_update.py` avec cache local et repli silencieux hors ligne.
- **Déploiement multiplateforme :** [`scripts/install-skill.sh`](scripts/install-skill.sh) déploie les skills par lien symbolique ou copie vers plus de 40 cibles fournisseurs avec déduplication automatique `.agents/skills/`.
- **Catalogue canonique des Skills (17 Skills Actives) :**

| Skill | Catégorie | Version | Rôle |
| :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](skills/api-mcp-cli-architect/README.fr.md) ([SKILL](skills/api-mcp-cli-architect/SKILL.md)) | `arquitectura` | `1.2.0` | Échafaudeur de transport hexagonal polyglotte (`--lang python\|ts\|js\|go\|rust`), auditeur de sécurité à 21 règles, portée documentaire `/llms.txt`/`.md` (`--reach-doc`) et découverte MCP (`--check-mcp-reach`). |
| [`artisan-web-design`](skills/artisan-web-design/README.fr.md) ([SKILL](skills/artisan-web-design/SKILL.md)) | `diseno` | `1.2.0` | Design web anti-AI-slop avec archétypes optionnels (`--archetype custom`, `--brand-override`), liberté UI/typographique, OKLCH/API web modernes, présentations HTML 16:9 et convertisseur `.pptx` protégé contre Zip-Bomb/Zip-Slip. |
| [`backend-core-governor`](skills/backend-core-governor/README.fr.md) ([SKILL](skills/backend-core-governor/SKILL.md)) | `arquitectura` | `1.1.0` | Gouverneur polyglotte du cœur backend (Python, TS/JS, Go, Rust, C#, Java, Kotlin, Dart, Swift, Elixir, C/C++, Zig) avec `--arch-style` sélectionnable, parité `.env.example`, purge anti-mocks et `.agent/backend-ledger.json`. |
| [`cluster-sync-governor`](skills/cluster-sync-governor/README.fr.md) ([SKILL](skills/cluster-sync-governor/SKILL.md)) | `gobernanza` | `1.1.0` | Réconciliateur de versions du catalogue (`--reconcile-catalog --auto-fix`), auditeur de parité README multilingue (`--verify-bilingual-docs`) et détecteur de collisions sémantiques (`--audit-triggers`). |
| [`db-migration-governor`](skills/db-migration-governor/README.fr.md) ([SKILL](skills/db-migration-governor/SKILL.md)) | `arquitectura` | `1.1.0` | Gouverneur de schémas SQL et NoSQL multi-moteurs (`--dialect`) avec `--id-strategy`, `--delete-policy` et `--tenancy-policy` via `.agent/project-blueprint.json`, pare-feu DDL *zero-downtime* et plans exécutables `UP`/`ROLLBACK`. |
| [`git-push-governor`](skills/git-push-governor/README.fr.md) ([SKILL](skills/git-push-governor/SKILL.md)) | `gobernanza` | `2.1.0` | Coordinateur interactif de Git push et synchronisateur idempotent *case-insensitive* des changelogs doubles (`CHANGELOG.md`/`CHANGELOG-dev.md`) relié à `.agent/semver-ledger.json`. |
| [`i18n-governor`](skills/i18n-governor/README.fr.md) ([SKILL](skills/i18n-governor/SKILL.md)) | `localizacion` | `2.1.0` | Gouverneur i18n universel prenant en charge tout `--source-locale`, liste blanche `custom_brand_terms` via `.agent/project-blueprint.json`, catalogue de 51 langues + BCP-47, normalisation `/locale/` et audit de parité à 100 %. |
| [`project-architect-governor`](skills/project-architect-governor/README.fr.md) ([SKILL](skills/project-architect-governor/SKILL.md)) | `arquitectura` | `2.1.0` | Architecte multi-appareils et intervieweur `grill-me` piloté par `.agent/project-blueprint.json` avec `brand_profile` sélectionnable, `tech_stack` polyglotte, `enabled_capabilities` optionnelles et fichiers racine *case-insensitive*. |
| [`readme-generator`](skills/readme-generator/README.fr.md) ([SKILL](skills/readme-generator/SKILL.md)) | `documentacion` | `2.1.0` | Générateur polyglotte de README résolvant auteur, marque et licence dynamiquement depuis `.agent/project-blueprint.json` et `LICENSE`, avec `for-the-badge` Shields.io, cadence de 5 modifications et `--verify`. |
| [`sec-perf-governor`](skills/sec-perf-governor/README.fr.md) ([SKILL](skills/sec-perf-governor/SKILL.md)) | `seguridad` | `1.1.0` | Gouverneur polyglotte de sécurité et de performance (28 extensions) avec profils contextuels (`--runtime-context`), registre additif (`.agent/sec-perf-ledger.json`), verdicts tri-états, invariant UX et porte d'approbation. |
| [`semver-governor`](skills/semver-governor/README.fr.md) ([SKILL](skills/semver-governor/SKILL.md)) | `gobernanza` | `2.1.0` | Moteur polyglotte SemVer 2.0.0 (`pyproject.toml`, `Cargo.toml`, `pubspec.yaml`, `composer.json`, `version.txt`, `.agent/semver-ledger.json`) sans imposer `package.json`, analyse d'impact `git diff` et rollback. |
| [`seo-aeo-geo-content-architect`](skills/seo-aeo-geo-content-architect/README.fr.md) ([SKILL](skills/seo-aeo-geo-content-architect/SKILL.md)) | `contenido` | `1.1.0` | Architecte de contenu SEO, AEO et GEO avec visibilité IA sélectionnable (`--visibility-policy`), `--tone-profile`, vérifications RAG, règles de densité GEO-bench, validateur JSON-LD `@graph` et gouvernance `robots.txt`/`llms.txt`. |
| [`spec-lock-governor`](skills/spec-lock-governor/README.fr.md) ([SKILL](skills/spec-lock-governor/SKILL.md)) | `gobernanza` | `1.1.0` | Gel des fonctionnalités, verrouilleur d'invariants AST/polyglottes, ADR (`--record-adr`), compilateur de transfert inter-sessions (`.agent/CONTEXT_HANDOFF.md`) et bouclier du plan de contrôle. |
| [`theme-style-governor`](skills/theme-style-governor/README.fr.md) ([SKILL](skills/theme-style-governor/SKILL.md)) | `diseno` | `2.2.0` | Architecture visuelle universelle (`styles/` ou `themes/`) avec `--theme-policy` sélectionnable (`dual-os\|dark-only\|light-only\|multi-theme`), contraste WCAG AA, scanners zéro hardcoding & responsive et mouvement 60fps Zero-CLS (`--scan-motion`). |
| [`token-economy-governor`](skills/token-economy-governor/README.fr.md) ([SKILL](skills/token-economy-governor/SKILL.md)) | `gobernanza` | `1.4.0` | Gouverneur bidirectionnel de tokens pour cartes topologiques DSM incrémentales, CodeLedger AST persistant & `--read-symbol`, délégation en quarantaine SHA-256, `--handoff`/`--resume` et `--turn-summary`. |
| [`version-sync`](skills/version-sync/README.fr.md) ([SKILL](skills/version-sync/SKILL.md)) | `automatizacion` | `2.1.0` | Synchronisateur universel de versions polyglotte connecté à `.agent/semver-ledger.json`, `pubspec.yaml`, `pyproject.toml`, `Cargo.toml`, `composer.json` et `version.txt` tout en protégeant historiques et lockfiles. |
| [`vibe-verify-governor`](skills/vibe-verify-governor/README.fr.md) ([SKILL](skills/vibe-verify-governor/SKILL.md)) | `calidad` | `1.4.0` | Porte de vérification runtime `shell=False`, pare-feu anti-slop, mode strict `ub-mode` (`--ub-gate`, `CRAP < 10`, `--mutate-check`), TDD polyglotte (Python, TS/JS, Go, Rust), `--smoke-build`, E2E flexible (Playwright, Cypress, `--e2e-cmd`) et disjoncteur. |

---

## Architecture et Sécurité

```mermaid
flowchart TD
    Agent["Agent de Code IA (Antigravity / Claude Code / Cursor)"] --> TokenGov["token-economy-governor (Topologie DSM & CodeLedger)"]
    TokenGov --> ArchGov["project-architect-governor (.agent/project-blueprint.json)"]
    ArchGov --> SpecLock["spec-lock-governor (Gel de Contrats & Anti-Régression)"]
    SpecLock --> Domain["Constructeurs Métier (artisan-web-design / theme-style-governor / backend-core / db-migration / api-mcp-cli / seo-aeo-geo / i18n)"]
    Domain --> Verify["vibe-verify-governor (Porte shell=False & Disjoncteur)"]
    Domain --> SecPerf["sec-perf-governor (Audit Additif Sécurité & Perf)"]
    Verify --> Semver["semver-governor (.agent/semver-ledger.json)"]
    SecPerf --> Semver
    Semver --> Sync["version-sync (--verify / --sync)"]
    Semver --> Readme["readme-generator (Cadence 5 Changements & --verify)"]
    Sync --> Push["git-push-governor (Commit Atomique & Push)"]
    Readme --> Push
    ClusterSync["cluster-sync-governor (--reconcile-catalog & --audit-triggers)"] -. "Parité 17 Skills & Bouclier Triggers" .-> Catalog["catalog.json & skills/*/SKILL.md"]
    Validate["scripts/validate-skills.sh"] -. "Schéma & Plafond de Lignes" .-> Catalog
```

- **Zéro Dépendance Externe :** Tous les scripts s'exécutent uniquement avec la bibliothèque standard Python 3 et Bash POSIX, éliminant tout risque tiers sur la chaîne d'approvisionnement à l'exécution.
- **Aucune Clé en Dur & Protection de Fichiers :** Les moteurs excluent `.git/`, `node_modules/`, les lockfiles et les changelogs historiques des modifications destructives tout en filtrant les binaires (`\x00`) et artefacts volumineux (`>2 MB`).
- **Porte de Validation :** [`scripts/validate-skills.sh`](scripts/validate-skills.sh) applique le plafond `<500` lignes, le nommage `kebab-case`, la licence `MIT`, la profondeur d'un seul niveau et la conformité JSON Schema contre [`catalog.schema.json`](catalog.schema.json).

---

## Structure du Dépôt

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
│   ├── README.es.md
│   ├── README.fr.md
│   ├── README.ru.md
│   └── README.zh.md
├── templates/
│   └── skill-template/
├── catalog.json
├── catalog.schema.json
├── CHANGELOG.md
├── LICENSE
├── package.json
├── README.md
├── README.es.md
├── README.fr.md
├── README.ru.md
├── README.zh.md
└── version.txt
```

---

## Démarrage et Installation

### Prérequis
- `Python 3.10+`
- `Git` CLI
- `Bash` (Linux/macOS/WSL) ou Node.js (`npx skills`) pour l'installation distante

### Validation Locale & Déploiement

```bash
# 1. Cloner le cluster officiel Sentinel Mexico
git clone https://github.com/Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico.git
cd Cluster-Skills-for-Agents-STLMexico

# 2. Valider tous les contrats SKILL.md et le schéma catalog.json
bash ./scripts/validate-skills.sh

# 3. Installer une skill spécifique (ou 'all') par lien symbolique dans les cibles du projet
./scripts/install-skill.sh \
  --skill all \
  --providers universal,antigravity,claude-code \
  --scope project \
  --method symlink \
  --force
```

### Installation Distante Directe

```bash
# Portée projet
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <skill-name>

# Portée utilisateur globale
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <skill-name> -g
```

### Chemins Cibles par Fournisseur

| Fournisseur | Portée Projet | Portée Utilisateur |
| :--- | :--- | :--- |
| **Universal (`.agents`)** | `.agents/skills/<skill-name>/` | `~/.config/agents/skills/<skill-name>/` |
| **Antigravity** | `.agent/skills/<skill-name>/` | `~/.gemini/antigravity/skills/<skill-name>/` |
| **Claude Code** | `.claude/skills/<skill-name>/` | `~/.claude/skills/<skill-name>/` |
| **Cursor** | `.agents/skills/<skill-name>/` | `~/.cursor/skills/<skill-name>/` |

---

## Stack Technique

| Couche | Technologies |
| :--- | :--- |
| **Spécification des Skills** | YAML Frontmatter `agentskills.io` + Contrats Markdown |
| **Moteurs Déterministes** | Python 3.10+ (Bibliothèque standard : `ast`, `re`, `json`, `urllib`, `hashlib`, `subprocess`) |
| **Automatisation & Outillage** | Bash POSIX (`install-skill.sh`, `validate-skills.sh`) |
| **Métadonnées & Schémas** | JSON Schema Draft 2020-12 (`catalog.schema.json`), `package.json`, `version.txt` |
| **Diagrammes & Badges** | Mermaid (`flowchart`), Shields.io (`style=for-the-badge`) |

---

## Documentation et Journaux de Modifications

- **Version Principale en Anglais :** [`README.md`](README.md)
- **Miroirs Multilingues :** [`README.es.md`](README.es.md) · [`README.ru.md`](README.ru.md) · [`README.zh.md`](README.zh.md)
- **Index des Skills :** [`skills/README.fr.md`](skills/README.fr.md)
- **Registre & Schéma Maître :** [`catalog.json`](catalog.json) & [`catalog.schema.json`](catalog.schema.json)
- **Modèle de Base de Skill :** [`templates/skill-template/SKILL.md`](templates/skill-template/SKILL.md)
- **Historique des Versions :** [`CHANGELOG.md`](CHANGELOG.md)

---

## Contribution

1. Échafaudez une nouvelle skill depuis le modèle canonique :
   ```bash
   cp -r templates/skill-template skills/<my-skill-name>
   ```
2. Gardez `SKILL.md` sous `500` lignes, alignez `name` avec le nom du répertoire en `kebab-case`, attribuez `author` à `Sentinel Mexico` et déportez les manuels détaillés dans `references/`.
3. Enregistrez la skill dans [`catalog.json`](catalog.json) et [`skills/README.fr.md`](skills/README.fr.md).
4. Exécutez `bash ./scripts/validate-skills.sh` avant d'ouvrir une Pull Request vers `main`.

---

## Licence

Ce projet est distribué sous **Licence MIT** — consultez [`LICENSE`](LICENSE) pour les conditions complètes. Maintenu par **Sentinel Mexico**.
