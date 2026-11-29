# Sentinel México · Cluster Oficial de Skills para Agentes

[![Version](https://img.shields.io/badge/version-2.20.0-blue?style=for-the-badge)](package.json)
[![AgentSkills](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge&logo=sparkles&logoColor=white)](https://agentskills.io)
[![NodeJS](https://img.shields.io/badge/Node.js-v20+-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Bash](https://img.shields.io/badge/Shell-Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)](LICENSE)

> 🌐 **Language / Idioma / Langue / Язык / 语言:** [English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [中文](README.zh.md)

Cluster oficial de **Agent Skills** creado por el equipo de **Sentinel México** bajo el estándar abierto [agentskills.io](https://agentskills.io). Este repositorio reúne capacidades deterministas bajo metodología *Code-as-Skill* para diseño web artesanal, arquitectura de contenidos SEO/AEO/GEO, gobernanza de tokens, versionado SemVer 2.0.0, sincronización multi-manifiesto, internacionalización y documentación institucional en más de 30 plataformas de IA.

---

## Descripción General

Los agentes de programación pierden contexto y generan inconsistencias cuando calculan versiones, auditan traducciones o validan UI manualmente en múltiples turnos. Este cluster resuelve ese problema combinando contratos concisos `SKILL.md` (<500 líneas) con motores deterministas en Python 3 sin dependencias externas (`scripts/`) y manuales de referencia bajo demanda (`references/`).

Cada skill está inventariada en [`catalog.json`](catalog.json), validada mediante [`catalog.schema.json`](catalog.schema.json) e indexada en [`skills/README.es.md`](skills/README.es.md), lista para desplegarse en Antigravity, Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot y Windsurf.

---

## Características Principales

- **Determinismo *Code-as-Skill*:** Cálculos SemVer, escaneos AST/regex de código, validadores JSON-LD y auditorías de paridad se ejecutan en Python 3 estándar, devolviendo JSON compacto para ahorrar tokens.
- **Registro Estructurado:** Todas las skills y categorías se validan automáticamente contra [`catalog.schema.json`](catalog.schema.json) en [`catalog.json`](catalog.json).
- **Compuerta de Auto-Actualización:** Las skills de gobernanza incorporan `check_update.py` con caché local de 24 horas y fallback silencioso sin conexión.
- **Despliegue Multiplataforma:** [`scripts/install-skill.sh`](scripts/install-skill.sh) instala por enlace simbólico o copia en más de 40 destinos con deduplicación en `.agents/skills/`.
- **Catálogo de Skills Activas (17 Skills Canónicas):**

| Skill | Categoría | Versión | Propósito |
| :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](skills/api-mcp-cli-architect/README.es.md) ([SKILL](skills/api-mcp-cli-architect/SKILL.md)) | `arquitectura` | `1.2.0` | Arquitecto hexagonal políglota (`--lang python\|ts\|js\|go\|rust`), auditor de 21 reglas, enrutador de docs `/llms.txt`/`.md` (`--reach-doc`) y descubrimiento MCP (`--check-mcp-reach`). |
| [`artisan-web-design`](skills/artisan-web-design/README.es.md) ([SKILL](skills/artisan-web-design/SKILL.md)) | `diseno` | `1.2.0` | Diseño web anti-AI-slop con arquetipos opcionales (`--archetype custom`, `--brand-override`), libertad de librería UI/tipografía, presentaciones HTML 16:9 y conversor `.pptx` blindado contra Zip-Bomb/Zip-Slip. |
| [`backend-core-governor`](skills/backend-core-governor/README.es.md) ([SKILL](skills/backend-core-governor/SKILL.md)) | `arquitectura` | `1.1.0` | Gobernador políglota del núcleo backend (Python, TS/JS, Go, Rust, C#, Java, Kotlin, Dart, Swift, Elixir, C/C++, Zig) con `--arch-style` libre, paridad `.env.example`, purga anti-mocks y `.agent/backend-ledger.json`. |
| [`cluster-sync-governor`](skills/cluster-sync-governor/README.es.md) ([SKILL](skills/cluster-sync-governor/SKILL.md)) | `gobernanza` | `1.1.0` | Reconciliador del catálogo (`--reconcile-catalog --auto-fix`), verificador de paridad bilingüe EN/ES (`--verify-bilingual-docs`) y auditor de colisiones semánticas (`--audit-triggers`). |
| [`db-migration-governor`](skills/db-migration-governor/README.es.md) ([SKILL](skills/db-migration-governor/SKILL.md)) | `arquitectura` | `1.1.0` | Gobernador multi-motor SQL y NoSQL (`--dialect`) con `--id-strategy`, `--delete-policy` y `--tenancy-policy` desde `.agent/project-blueprint.json`, cortafuegos DDL *zero-downtime* y compilación `UP`/`ROLLBACK`. |
| [`git-push-governor`](skills/git-push-governor/README.es.md) ([SKILL](skills/git-push-governor/SKILL.md)) | `gobernanza` | `2.1.0` | Orquestador interactivo de Git push y sincronizador idempotente *case-insensitive* de changelogs duales (`CHANGELOG.md`/`CHANGELOG-dev.md`) conectado con `.agent/semver-ledger.json`. |
| [`i18n-governor`](skills/i18n-governor/README.es.md) ([SKILL](skills/i18n-governor/SKILL.md)) | `localizacion` | `2.1.0` | Gobernador universal i18n con `--source-locale` libre, lista blanca `custom_brand_terms` desde `.agent/project-blueprint.json`, catálogo de 51 idiomas + BCP-47 en `/locale/` y paridad 100%. |
| [`project-architect-governor`](skills/project-architect-governor/README.es.md) ([SKILL](skills/project-architect-governor/SKILL.md)) | `arquitectura` | `2.1.0` | Arquitecto universal multi-dispositivo y entrevistador `grill-me` basado en `.agent/project-blueprint.json`: `brand_profile` seleccionable, stack políglota, `enabled_capabilities` opcionales y raíz *case-insensitive*. |
| [`readme-generator`](skills/readme-generator/README.es.md) ([SKILL](skills/readme-generator/SKILL.md)) | `documentacion` | `2.1.0` | Generador políglota de `README.md` que resuelve autor, marca y licencia dinámicamente desde `.agent/project-blueprint.json` y `LICENSE`, con badges `for-the-badge`, cadencia de 5 cambios y `--verify`. |
| [`sec-perf-governor`](skills/sec-perf-governor/README.es.md) ([SKILL](skills/sec-perf-governor/SKILL.md)) | `seguridad` | `1.1.0` | Auditor políglota de seguridad y rendimiento (28 extensiones) con `--runtime-context`, cobertura aditiva (`.agent/sec-perf-ledger.json`), veredictos tri-estado, invariante UX y compuerta humana. |
| [`semver-governor`](skills/semver-governor/README.es.md) ([SKILL](skills/semver-governor/SKILL.md)) | `gobernanza` | `2.1.0` | Motor políglota SemVer 2.0.0 (`pyproject.toml`, `Cargo.toml`, `pubspec.yaml`, `composer.json`, `version.txt`, `.agent/semver-ledger.json`) sin forzar `package.json`, análisis `git diff` y rollback. |
| [`seo-aeo-geo-content-architect`](skills/seo-aeo-geo-content-architect/README.es.md) ([SKILL](skills/seo-aeo-geo-content-architect/SKILL.md)) | `contenido` | `1.1.0` | Arquitecto SEO, AEO y GEO con políticas `--visibility-policy`, tono `--tone-profile`, chunking RAG, reglas GEO-bench, validador JSON-LD `@graph` y gobernanza `robots.txt`/`llms.txt`. |
| [`spec-lock-governor`](skills/spec-lock-governor/README.es.md) ([SKILL](skills/spec-lock-governor/SKILL.md)) | `gobernanza` | `1.1.0` | Congelamiento de contratos AST/políglotas, gestión de ADRs (`--record-adr`), compilador de handoff (`.agent/CONTEXT_HANDOFF.md`) y escudo del plano de control. |
| [`theme-style-governor`](skills/theme-style-governor/README.es.md) ([SKILL](skills/theme-style-governor/SKILL.md)) | `diseno` | `2.2.0` | Gobernador universal de arquitectura visual (`styles/` o `themes/`) con `--theme-policy` (`dual-os\|dark-only\|light-only\|multi-theme`), contraste WCAG AA, escáner `--scan-hardcoded`, blindaje responsivo y fluidez 60fps (`--scan-motion`). |
| [`token-economy-governor`](skills/token-economy-governor/README.es.md) ([SKILL](skills/token-economy-governor/SKILL.md)) | `gobernanza` | `1.4.0` | Gobernador bidireccional de tokens con mapa DSM, CodeLedger AST y `--read-symbol`, delegación en cuarentena SHA-256, `--handoff`/`--resume` y `--turn-summary`. |
| [`version-sync`](skills/version-sync/README.es.md) ([SKILL](skills/version-sync/SKILL.md)) | `automatizacion` | `2.1.0` | Sincronizador universal de versiones conectado a `.agent/semver-ledger.json`, `pubspec.yaml`, `pyproject.toml`, `Cargo.toml`, `composer.json` y `version.txt`, protegiendo históricos y lockfiles. |
| [`vibe-verify-governor`](skills/vibe-verify-governor/README.es.md) ([SKILL](skills/vibe-verify-governor/SKILL.md)) | `calidad` | `1.4.0` | Compuerta runtime `shell=False`, anti-slop, disciplina `ub-mode` (`CRAP < 10`, `--mutate-check`), TDD políglota (Python, TS/JS, Go, Rust), Smoke Build raíz, E2E flexible (Playwright, Cypress, `--e2e-cmd`) y *circuit breaker*. |

---

## Arquitectura y Seguridad

```mermaid
flowchart TD
    Agent["Agente de IA (Antigravity / Claude Code / Cursor)"] --> TokenGov["token-economy-governor (Topología DSM y CodeLedger)"]
    TokenGov --> ArchGov["project-architect-governor (.agent/project-blueprint.json)"]
    ArchGov --> SpecLock["spec-lock-governor (Congelamiento de Contratos y Anti-Regresión)"]
    SpecLock --> Domain["Skills de Dominio (artisan-web-design / theme-style-governor / backend-core / db-migration / api-mcp-cli / seo-aeo-geo / i18n)"]
    Domain --> Verify["vibe-verify-governor (Compuerta shell=False y Circuit Breaker)"]
    Domain --> SecPerf["sec-perf-governor (Auditoría Aditiva Seguridad y Rendimiento)"]
    Verify --> Semver["semver-governor (.agent/semver-ledger.json)"]
    SecPerf --> Semver
    Semver --> Sync["version-sync (--verify / --sync)"]
    Semver --> Readme["readme-generator (Cadencia 5 Cambios y --verify)"]
    Sync --> Push["git-push-governor (Commit Atómico y Push)"]
    Readme --> Push
    ClusterSync["cluster-sync-governor (--reconcile-catalog y --audit-triggers)"] -. "Paridad 17 Skills y Triggers" .-> Catalog["catalog.json y skills/*/SKILL.md"]
    Validate["scripts/validate-skills.sh"] -. "Esquema y Límite de Líneas" .-> Catalog
```

- **Cero Dependencias Externas:** Todos los scripts corren exclusivamente con la biblioteca estándar de Python 3 y Bash POSIX, evitando riesgos de cadena de suministro en tiempo de ejecución.
- **Protección de Archivos y Cero Credenciales:** Los motores excluyen `.git/`, `node_modules/`, lockfiles y changelogs históricos, filtrando binarios (`\x00`) y archivos `>2 MB`.
- **Compuerta de Validación:** [`scripts/validate-skills.sh`](scripts/validate-skills.sh) audita el límite de `<500` líneas, nombrado `kebab-case`, licencia `MIT`, profundidad de un solo nivel y conformidad con [`catalog.schema.json`](catalog.schema.json).

---

## Estructura del Repositorio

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

## Instalación y Configuración

### Requisitos Previos
- `Python 3.10+`
- `Git` CLI
- `Bash` (Linux/macOS/WSL) o Node.js (`npx skills`) para instalaciones remotas

### Validación y Despliegue Local

```bash
# 1. Clonar el cluster oficial de Sentinel México
git clone https://github.com/Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico.git
cd Cluster-Skills-for-Agents-STLMexico

# 2. Validar todos los contratos SKILL.md y catalog.json
bash ./scripts/validate-skills.sh

# 3. Instalar una skill específica (o 'all') por symlink en el proyecto
./scripts/install-skill.sh \
  --skill all \
  --providers universal,antigravity,claude-code \
  --scope project \
  --method symlink \
  --force
```

### Instalación Remota Directa

```bash
# Alcance de proyecto
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <nombre-skill>

# Alcance global de usuario
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <nombre-skill> -g
```

### Rutas por Plataforma

| Plataforma | Alcance de Proyecto | Alcance de Usuario |
| :--- | :--- | :--- |
| **Universal (`.agents`)** | `.agents/skills/<nombre-skill>/` | `~/.config/agents/skills/<nombre-skill>/` |
| **Antigravity** | `.agent/skills/<nombre-skill>/` | `~/.gemini/antigravity/skills/<nombre-skill>/` |
| **Claude Code** | `.claude/skills/<nombre-skill>/` | `~/.claude/skills/<nombre-skill>/` |
| **Cursor** | `.agents/skills/<nombre-skill>/` | `~/.cursor/skills/<nombre-skill>/` |

---

## Stack Tecnológico

| Capa | Tecnologías |
| :--- | :--- |
| **Especificación de Skills** | Frontmatter YAML + Contratos Markdown `agentskills.io` |
| **Motores Deterministas** | Python 3.10+ (Librería estándar: `ast`, `re`, `json`, `urllib`, `hashlib`, `subprocess`) |
| **Automatización y Tooling** | Bash POSIX (`install-skill.sh`, `validate-skills.sh`) |
| **Metadatos y Esquemas** | JSON Schema Draft 2020-12 (`catalog.schema.json`), `package.json`, `version.txt` |
| **Diagramas y Badges** | Mermaid (`flowchart`), Shields.io (`style=for-the-badge`) |

---

## Documentación y Changelogs

- **Versión Primaria en Inglés:** [`README.md`](README.md)
- **Espejos Multilingües:** [`README.fr.md`](README.fr.md) · [`README.ru.md`](README.ru.md) · [`README.zh.md`](README.zh.md)
- **Índice de Skills:** [`skills/README.es.md`](skills/README.es.md)
- **Registro y Esquema Maestro:** [`catalog.json`](catalog.json) y [`catalog.schema.json`](catalog.schema.json)
- **Plantilla Base:** [`templates/skill-template/SKILL.md`](templates/skill-template/SKILL.md)
- **Historial de Cambios:** [`CHANGELOG.md`](CHANGELOG.md)

---

## Contribución

1. Crea la nueva skill partiendo de la plantilla oficial:
   ```bash
   cp -r templates/skill-template skills/<mi-nueva-skill>
   ```
2. Mantén `SKILL.md` por debajo de `500` líneas, haz coincidir `name` con el directorio en `kebab-case`, atribuye la autoría a `Sentinel Mexico` y mueve los manuales extensos a `references/`.
3. Registra la nueva skill en [`catalog.json`](catalog.json) y [`skills/README.es.md`](skills/README.es.md).
4. Ejecuta `bash ./scripts/validate-skills.sh` antes de abrir un Pull Request hacia `main`.

---

## Licencia

Este proyecto se distribuye bajo la **Licencia MIT** — consulta [`LICENSE`](LICENSE) para más detalles. Mantenido por **Sentinel Mexico**.
