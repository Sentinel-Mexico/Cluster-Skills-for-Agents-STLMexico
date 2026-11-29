# Sentinel México · Catálogo de Skills

> 🌐 **Language / Idioma / Langue / Язык / 语言:** [English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [中文](README.zh.md)

Este directorio aloja las **Agent Skills** oficiales desarrolladas por el equipo de **Sentinel México** bajo el estándar abierto [agentskills.io](https://agentskills.io/specification). Cada skill vive en su propia subcarpeta (`skills/<nombre-skill>/`) y debe mantenerse sincronizada con el registro maestro [`../catalog.json`](../catalog.json).

---

## Skills registradas (17 Skills Activas)

| Skill | Categoría | Versión | Estado | Documentación | Descripción |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](api-mcp-cli-architect/README.es.md) | `arquitectura` | `1.2.0` | `active` | [`SKILL.md`](api-mcp-cli-architect/SKILL.md) | Arquitecto hexagonal políglota (`--lang python\|ts\|js\|go\|rust`), generador seguro, auditor de 21 reglas, alcance de docs `/llms.txt`/`.md` (`--reach-doc`) y descubrimiento MCP (`--check-mcp-reach`). |
| [`artisan-web-design`](artisan-web-design/README.es.md) | `diseno` | `1.2.0` | `active` | [`SKILL.md`](artisan-web-design/SKILL.md) | Super-skill unificada de diseño web anti-AI-slop con arquetipos opcionales (`--archetype custom`, `--brand-override`), libertad de librería UI/tipografía, presentaciones 16:9 y conversor `.pptx` blindado contra Zip-Bomb/Zip-Slip. |
| [`backend-core-governor`](backend-core-governor/README.es.md) | `arquitectura` | `1.1.0` | `active` | [`SKILL.md`](backend-core-governor/SKILL.md) | Gobernador políglota del núcleo backend (Python, TS/JS, Go, Rust, C#, Java, Kotlin, Dart, Swift, Elixir, C/C++, Zig) con `--arch-style` libre, paridad `.env.example`, purga anti-mocks y `.agent/backend-ledger.json`. |
| [`cluster-sync-governor`](cluster-sync-governor/README.es.md) | `gobernanza` | `1.1.0` | `active` | [`SKILL.md`](cluster-sync-governor/SKILL.md) | Reconciliador del catálogo (`--reconcile-catalog --auto-fix`), verificador de paridad bilingüe EN/ES (`--verify-bilingual-docs`) y auditor de colisiones semánticas (`--audit-triggers`). |
| [`db-migration-governor`](db-migration-governor/README.es.md) | `arquitectura` | `1.1.0` | `active` | [`SKILL.md`](db-migration-governor/SKILL.md) | Gobernador multi-motor SQL y NoSQL (`--dialect`) con `--id-strategy`, `--delete-policy` y `--tenancy-policy` desde `.agent/project-blueprint.json`, cortafuegos DDL *zero-downtime* y compilación `UP`/`ROLLBACK`. |
| [`git-push-governor`](git-push-governor/README.es.md) | `gobernanza` | `2.1.0` | `active` | [`SKILL.md`](git-push-governor/SKILL.md) | Orquestador interactivo de Git push y sincronizador idempotente *case-insensitive* de changelogs duales (`CHANGELOG.md`/`CHANGELOG-dev.md`) conectado con `.agent/semver-ledger.json`. |
| [`i18n-governor`](i18n-governor/README.es.md) | `localizacion` | `2.1.0` | `active` | [`SKILL.md`](i18n-governor/SKILL.md) | Gobernador universal i18n con `--source-locale` libre, lista blanca `custom_brand_terms` desde `.agent/project-blueprint.json`, catálogo de 51 idiomas + BCP-47 en `/locale/` y paridad 100%. |
| [`project-architect-governor`](project-architect-governor/README.es.md) | `arquitectura` | `2.1.0` | `active` | [`SKILL.md`](project-architect-governor/SKILL.md) | Arquitecto universal multi-dispositivo y entrevistador `grill-me` basado en `.agent/project-blueprint.json`: `brand_profile` seleccionable, stack políglota, `enabled_capabilities` opcionales y raíz *case-insensitive*. |
| [`readme-generator`](readme-generator/README.es.md) | `documentacion` | `2.1.0` | `active` | [`SKILL.md`](readme-generator/SKILL.md) | Generador políglota de `README.md` que resuelve autor, marca y licencia dinámicamente desde `.agent/project-blueprint.json` y `LICENSE`, con badges `for-the-badge`, cadencia de 5 cambios y `--verify`. |
| [`sec-perf-governor`](sec-perf-governor/README.es.md) | `seguridad` | `1.1.0` | `active` | [`SKILL.md`](sec-perf-governor/SKILL.md) | Auditor políglota de seguridad y rendimiento (28 extensiones) con `--runtime-context`, cobertura aditiva (`.agent/sec-perf-ledger.json`), veredictos tri-estado, invariante UX y compuerta humana. |
| [`semver-governor`](semver-governor/README.es.md) | `gobernanza` | `2.1.0` | `active` | [`SKILL.md`](semver-governor/SKILL.md) | Motor políglota SemVer 2.0.0 (`pyproject.toml`, `Cargo.toml`, `pubspec.yaml`, `composer.json`, `version.txt`, `.agent/semver-ledger.json`) sin forzar `package.json`, análisis `git diff` y rollback atómico. |
| [`seo-aeo-geo-content-architect`](seo-aeo-geo-content-architect/README.es.md) | `contenido` | `1.1.0` | `active` | [`SKILL.md`](seo-aeo-geo-content-architect/SKILL.md) | Arquitecto SEO, AEO y GEO con políticas `--visibility-policy`, tono `--tone-profile`, chunking RAG, reglas GEO-bench, validador JSON-LD `@graph` y gobernanza `robots.txt`/`llms.txt`. |
| [`spec-lock-governor`](spec-lock-governor/README.es.md) | `gobernanza` | `1.1.0` | `active` | [`SKILL.md`](spec-lock-governor/SKILL.md) | Congelamiento de contratos AST/políglotas, gestión de ADRs (`--record-adr`), compilador de handoff (`.agent/CONTEXT_HANDOFF.md`) y escudo del plano de control. |
| [`theme-style-governor`](theme-style-governor/README.es.md) | `diseno` | `2.2.0` | `active` | [`SKILL.md`](theme-style-governor/SKILL.md) | Gobernador universal de arquitectura visual (`styles/` o `themes/`) con `--theme-policy` (`dual-os\|dark-only\|light-only\|multi-theme`), contraste WCAG AA, escáner `--scan-hardcoded`, blindaje responsivo y escudo 60fps (`--scan-motion`). |
| [`token-economy-governor`](token-economy-governor/README.es.md) | `gobernanza` | `1.4.0` | `active` | [`SKILL.md`](token-economy-governor/SKILL.md) | Gobernador bidireccional de tokens: mapa DSM, CodeLedger AST con slicing quirúrgico (`--codeledger-sync`, `--inspect-ledger`, `--read-symbol`), delegación en cuarentena SHA-256 (`--register-script`, `--delegate-script`), `--handoff`/`--resume` y `--turn-summary`. |
| [`version-sync`](version-sync/README.es.md) | `automatizacion` | `2.1.0` | `active` | [`SKILL.md`](version-sync/SKILL.md) | Sincronizador universal de versiones (`v2.1.0`) conectado a `.agent/semver-ledger.json`, `pubspec.yaml`, `pyproject.toml`, `Cargo.toml`, `composer.json` y `version.txt`, protegiendo históricos y lockfiles. |
| [`vibe-verify-governor`](vibe-verify-governor/README.es.md) | `calidad` | `1.4.0` | `active` | [`SKILL.md`](vibe-verify-governor/SKILL.md) | Compuerta runtime `shell=False`, anti-slop, disciplina `ub-mode` (`CRAP < 10`, `--mutate-check`), TDD políglota (Python, TS/JS, Go, Rust), Smoke Build raíz, E2E flexible (Playwright, Cypress, `--e2e-cmd`) y *circuit breaker*. |

---

## Categorías disponibles

Las categorías válidas están definidas en [`../catalog.json`](../catalog.json):

| ID (`category`) | Nombre | Propósito |
| :--- | :--- | :--- |
| `arquitectura` | Arquitectura | Arquitectura y scaffolding multi-dispositivo de proyectos |
| `automatizacion` | Automatización | Automatización de flujos y tareas repetitivas |
| `calidad` | Calidad | Pruebas, QA, linting y revisión de código |
| `contenido` | Contenido, SEO/AEO y GEO | Arquitectura de contenidos, posicionamiento orgánico, motores de respuesta y citabilidad en LLMs |
| `diseno` | Diseño y Frontend | Dirección de arte, sistemas de diseño, UI artesanal y plataforma web moderna |
| `documentacion` | Documentación | Documentación técnica, changelogs y guías |
| `gobernanza` | Gobernanza | Estándares, versionado, Git y cumplimiento interno |
| `localizacion` | Internacionalización y Localización | Gestión multilingüe i18n, diccionarios `/locale/`, paridad de claves y política *zero-hardcoding* |
| `operaciones` | Operaciones | DevOps, despliegue, observabilidad e infraestructura |
| `seguridad` | Seguridad | Auditoría, endurecimiento y buenas prácticas de seguridad |

---

## Estructura de una skill

```text
skills/<nombre-skill>/
├── SKILL.md           # Obligatorio: contrato YAML y flujo de ejecución (<500 líneas)
├── README.md          # Obligatorio: documentación principal en inglés
├── README.es.md       # Obligatorio: espejo de documentación en español
├── scripts/           # Opcional: scripts deterministas sin dependencias externas (Python, Bash, Node.js)
├── references/        # Opcional: manuales y especificaciones cargadas bajo demanda
└── assets/            # Opcional: plantillas, presets JSON o recursos estáticos
```

---

## Cómo agregar una nueva skill

1. Copia la plantilla base a un nuevo directorio en `kebab-case`:
   ```bash
   cp -r templates/skill-template skills/<nombre-skill>
   ```
2. Edita `skills/<nombre-skill>/SKILL.md`, `README.md` (inglés principal) y `README.es.md` (espejo en español):
   - Asegura que `name` en el frontmatter coincida exactamente con `<nombre-skill>`.
   - Define `description` como contrato claro de activación (`<= 1024` caracteres) y mantén el cuerpo bajo `500` líneas.
   - Declara `license: MIT` y `Sentinel Mexico` en los metadatos de autor.
3. Registra la skill en [`../catalog.json`](../catalog.json) dentro de `"skills"` siguiendo el esquema [`../catalog.schema.json`](../catalog.schema.json).
4. Agrega la fila correspondiente en este archivo ([`README.es.md`](README.es.md)), en [`README.md`](README.md) y en [`../README.md`](../README.md) / [`../README.es.md`](../README.es.md).

---

[← Volver a la documentación principal del repositorio](../README.es.md)
