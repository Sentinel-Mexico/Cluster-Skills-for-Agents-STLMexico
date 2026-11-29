# Sentinel Mexico · Catalogue des Skills

> 🌐 **Language / Idioma / Langue / Язык / 语言:** [English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [中文](README.zh.md)

Ce répertoire héberge les **Agent Skills** officielles conçues par **Sentinel Mexico** selon le standard ouvert [agentskills.io](https://agentskills.io/specification). Chaque skill réside dans son propre sous-répertoire (`skills/<skill-name>/`) et reste synchronisée avec le registre maître [`../catalog.json`](../catalog.json).

---

## Skills enregistrées (17 Skills Actives)

| Skill | Catégorie | Version | Statut | Documentation | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](api-mcp-cli-architect/README.fr.md) | `arquitectura` | `1.2.0` | `active` | [`SKILL.md`](api-mcp-cli-architect/SKILL.md) | Architecte de transport hexagonal polyglotte (`--lang python\|ts\|js\|go\|rust`), échafaudeur axé sécurité, auditeur de protocole à 21 règles, portée documentaire `/llms.txt`/`.md` (`--reach-doc`) et découverte des clients MCP manquants (`--check-mcp-reach`). |
| [`artisan-web-design`](artisan-web-design/README.fr.md) | `diseno` | `1.2.0` | `active` | [`SKILL.md`](artisan-web-design/SKILL.md) | Design web unifié anti-AI-slop avec archétypes optionnels (`--archetype custom`, `--brand-override`), liberté totale de bibliothèque UI/polices, OKLCH/API web modernes, pare-feu 19 signaux, diapositives HTML 16:9 et convertisseur `.pptx` protégé contre Zip-Bomb/Zip-Slip. |
| [`backend-core-governor`](backend-core-governor/README.fr.md) | `arquitectura` | `1.1.0` | `active` | [`SKILL.md`](backend-core-governor/SKILL.md) | Gouverneur polyglotte du cœur backend (Python, TS/JS, Go, Rust, C#, Java, Kotlin, Dart, Swift, Elixir, C/C++, Zig) avec `--arch-style` sélectionnable, parité `.env.example` à 100 %, purge anti-mocks et `.agent/backend-ledger.json`. |
| [`cluster-sync-governor`](cluster-sync-governor/README.fr.md) | `gobernanza` | `1.1.0` | `active` | [`SKILL.md`](cluster-sync-governor/SKILL.md) | Réconciliateur du catalogue du cluster (`--reconcile-catalog --auto-fix`), auditeur de parité documentaire multilingue (`--verify-bilingual-docs`) et détecteur sémantique de collisions de déclencheurs (`--audit-triggers`). |
| [`db-migration-governor`](db-migration-governor/README.fr.md) | `arquitectura` | `1.1.0` | `active` | [`SKILL.md`](db-migration-governor/SKILL.md) | Gouverneur de schémas SQL et NoSQL multi-moteurs (`--dialect`) avec politiques sélectionnables (`--id-strategy`, `--delete-policy`, `--tenancy-policy`) depuis `.agent/project-blueprint.json`, pare-feu DDL *zero-downtime* et compilation `UP`/`ROLLBACK`. |
| [`git-push-governor`](git-push-governor/README.fr.md) | `gobernanza` | `2.1.0` | `active` | [`SKILL.md`](git-push-governor/SKILL.md) | Coordinateur interactif de Git push et synchronisateur idempotent *case-insensitive* des changelogs doubles (`CHANGELOG.md`/`CHANGELOG-dev.md`) relié à `.agent/semver-ledger.json`. |
| [`i18n-governor`](i18n-governor/README.fr.md) | `localizacion` | `2.1.0` | `active` | [`SKILL.md`](i18n-governor/SKILL.md) | Gouverneur i18n universel prenant en charge tout `--source-locale`, liste blanche `custom_brand_terms` via `.agent/project-blueprint.json`, catalogue de 51 langues + BCP-47 dans `/locale/` et audit de parité à 100 %. |
| [`project-architect-governor`](project-architect-governor/README.fr.md) | `arquitectura` | `2.1.0` | `active` | [`SKILL.md`](project-architect-governor/SKILL.md) | Architecte de projet multi-appareils et intervieweur `grill-me` piloté par `.agent/project-blueprint.json` : `brand_profile` sélectionnable, stack polyglotte, `enabled_capabilities` optionnelles et résolution *case-insensitive* des fichiers racine. |
| [`readme-generator`](readme-generator/README.fr.md) | `documentacion` | `2.1.0` | `active` | [`SKILL.md`](readme-generator/SKILL.md) | Générateur polyglotte de `README.md` résolvant auteur, marque et licence dynamiquement depuis `.agent/project-blueprint.json` et `LICENSE`, avec badges `for-the-badge` Shields.io, cadence de 5 modifications et `--verify`. |
| [`sec-perf-governor`](sec-perf-governor/README.fr.md) | `seguridad` | `1.1.0` | `active` | [`SKILL.md`](sec-perf-governor/SKILL.md) | Auditeur polyglotte de sécurité et de performance (28 extensions) avec profil d'exécution contextuel (`--runtime-context`), registre additif (`.agent/sec-perf-ledger.json`), verdicts tri-états, invariant UX et validation humaine. |
| [`semver-governor`](semver-governor/README.fr.md) | `gobernanza` | `2.1.0` | `active` | [`SKILL.md`](semver-governor/SKILL.md) | Moteur polyglotte SemVer 2.0.0 (`pyproject.toml`, `Cargo.toml`, `pubspec.yaml`, `composer.json`, `version.txt`, `.agent/semver-ledger.json`) sans imposer `package.json`, analyse d'impact `git diff` et rollback atomique. |
| [`seo-aeo-geo-content-architect`](seo-aeo-geo-content-architect/README.fr.md) | `contenido` | `1.1.0` | `active` | [`SKILL.md`](seo-aeo-geo-content-architect/SKILL.md) | Architecte de contenu SEO, AEO et GEO avec politique de visibilité IA (`--visibility-policy`), profil de ton (`--tone-profile`), découpage RAG, règles GEO-bench, E-E-A-T 2.0, validateur JSON-LD `@graph` et gouvernance `robots.txt`/`llms.txt`. |
| [`spec-lock-governor`](spec-lock-governor/README.fr.md) | `gobernanza` | `1.1.0` | `active` | [`SKILL.md`](spec-lock-governor/SKILL.md) | Gel déterministe des fonctionnalités, verrouilleur d'invariants AST/polyglottes, ADR (`--record-adr`), compilateur de transfert inter-sessions (`.agent/CONTEXT_HANDOFF.md`) et bouclier du plan de contrôle. |
| [`theme-style-governor`](theme-style-governor/README.fr.md) | `diseno` | `2.2.0` | `active` | [`SKILL.md`](theme-style-governor/SKILL.md) | Architecture visuelle universelle (`styles/` ou `themes/`) avec `--theme-policy` sélectionnable (`dual-os\|dark-only\|light-only\|multi-theme`), contraste WCAG AA, scanner zéro hardcoding, bouclier responsive et mouvement 60fps Zero-CLS (`--scan-motion`). |
| [`token-economy-governor`](token-economy-governor/README.fr.md) | `gobernanza` | `1.4.0` | `active` | [`SKILL.md`](token-economy-governor/SKILL.md) | Gouverneur bidirectionnel de tokens générant des cartes DSM, CodeLedger AST avec découpage chirurgical (`--codeledger-sync`, `--inspect-ledger`, `--read-symbol`), délégation en quarantaine SHA-256 (`--register-script`, `--delegate-script`), `--handoff`/`--resume` et `--turn-summary`. |
| [`version-sync`](version-sync/README.fr.md) | `automatizacion` | `2.1.0` | `active` | [`SKILL.md`](version-sync/SKILL.md) | Synchronisateur de versions polyglotte universel connecté à `.agent/semver-ledger.json`, `pubspec.yaml`, `pyproject.toml`, `Cargo.toml`, `composer.json` et `version.txt`, tout en protégeant historiques et lockfiles. |
| [`vibe-verify-governor`](vibe-verify-governor/README.fr.md) | `calidad` | `1.4.0` | `active` | [`SKILL.md`](vibe-verify-governor/SKILL.md) | Porte de vérification runtime `shell=False`, pare-feu anti-slop, discipline `ub-mode` en 3 phases (`--ub-gate`, `CRAP < 10`, `--mutate-check`), TDD polyglotte (Python, TS/JS, Go, Rust), Smoke Build racine, E2E flexible (Playwright, Cypress, `--e2e-cmd`) et disjoncteur. |

---

## Catégories disponibles

Les catégories valides sont définies dans [`../catalog.json`](../catalog.json) :

| ID (`category`) | Nom | Objectif |
| :--- | :--- | :--- |
| `arquitectura` | Architecture | Architecture et génération multi-appareils de projets |
| `automatizacion` | Automatisation | Automatisation des flux de travail et tâches répétitives |
| `calidad` | Qualité | Tests, QA, linting et revue de code |
| `contenido` | Contenu, SEO/AEO & GEO | Architecture de contenu, recherche organique, moteurs de réponse et citabilité LLM |
| `diseno` | Design & Frontend | Direction artistique, systèmes de design, UI artisanale et plateforme web moderne |
| `documentacion` | Documentation | Documentation technique, journaux de modifications et guides |
| `gobernanza` | Gouvernance | Standards, gestion de versions, workflows Git et conformité interne |
| `localizacion` | Internationalisation & Localisation | i18n multilingue, dictionnaires `/locale/`, parité des clés et politique zéro hardcoding |
| `operaciones` | Opérations | DevOps, déploiement, observabilité et infrastructure |
| `seguridad` | Sécurité | Audit, durcissement et bonnes pratiques de sécurité |

---

## Structure d'une Skill

```text
skills/<skill-name>/
├── SKILL.md           # Obligatoire : contrat YAML frontmatter et workflow d'exécution (<500 lignes)
├── README.md          # Obligatoire : documentation principale en anglais
├── README.es.md       # Obligatoire : miroir en espagnol
├── README.fr.md       # Obligatoire : miroir en français
├── README.ru.md       # Obligatoire : miroir en russe
├── README.zh.md       # Obligatoire : miroir en chinois simplifié
├── scripts/           # Optionnel : scripts déterministes stdlib uniquement (Python, Bash, Node.js)
├── references/        # Optionnel : manuels techniques et spécifications chargés à la demande
└── assets/            # Optionnel : modèles, préréglages JSON ou ressources statiques
```

---

## Comment ajouter une nouvelle Skill

1. Copiez le modèle de base vers un nouveau répertoire en `kebab-case` :
   ```bash
   cp -r templates/skill-template skills/<skill-name>
   ```
2. Éditez `skills/<skill-name>/SKILL.md`, `README.md` (anglais principal) et les miroirs multilingues (`README.es.md`, `README.fr.md`, `README.ru.md`, `README.zh.md`) :
   - Assurez-vous que `name` dans le frontmatter YAML corresponde exactement à `<skill-name>`.
   - Définissez `description` comme un contrat d'activation clair (`<= 1024` caractères) et gardez le fichier sous `500` lignes.
   - Déclarez `license: MIT` et `Sentinel Mexico` dans les métadonnées d'auteur.
3. Enregistrez la skill dans [`../catalog.json`](../catalog.json) sous `"skills"` en conformité avec [`../catalog.schema.json`](../catalog.schema.json).
4. Ajoutez la ligne correspondante dans [`README.md`](README.md), [`README.es.md`](README.es.md), [`README.fr.md`](README.fr.md), [`README.ru.md`](README.ru.md), [`README.zh.md`](README.zh.md) ainsi que dans les `README*.md` racine.

---

[← Retour à la documentation racine du dépôt](../README.fr.md)
