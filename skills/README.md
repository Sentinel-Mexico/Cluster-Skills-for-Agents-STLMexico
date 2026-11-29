# Sentinel México · Catálogo de Skills

Este directorio aloja las skills desarrolladas por el equipo de **Sentinel México** bajo el estándar abierto [agentskills.io](https://agentskills.io/specification). Cada skill vive en su propia subcarpeta (`skills/<nombre-skill>/`) y debe mantenerse sincronizada con el registro maestro [`../catalog.json`](../catalog.json).

---

## Skills registradas

| Skill | Categoría | Versión | Estado | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| [`artisan-web-design`](artisan-web-design/SKILL.md) | `diseno` | `1.0.0` | `active` | Super-skill unificada de diseño web anti-AI-slop, dirección de arte, cortafuegos de 19 señales, contratos `DESIGN.md`/`PRODUCT.md`, APIs web modernas y auditoría determinista. |
| [`semver-governor`](semver-governor/SKILL.md) | `gobernanza` | `2.0.0` | `active` | Gobernador políglota SemVer 2.0.0 con análisis heurístico de impacto en `git diff`, hito de producción (`>= 1.0.0`), ledger anti-inflación y rollback atómico. |
| [`seo-aeo-geo-content-architect`](seo-aeo-geo-content-architect/SKILL.md) | `contenido` | `1.0.0` | `active` | Arquitecto de contenidos para SEO, AEO y GEO con chunking RAG, tácticas GEO-bench, E-E-A-T 2.0, validador JSON-LD `@graph` y gobernanza `robots.txt`/`llms.txt`. |
| [`token-economy-governor`](token-economy-governor/SKILL.md) | `gobernanza` | `1.0.0` | `active` | Gobernador bidireccional de tokens: mapa topológico incremental DSM (`.agent/TOPOLOGY_MATRIX.md`), bóveda de recuperación, compactación de documentos y sintaxis telegráfica de salida. |

---

## Categorías disponibles

Las categorías válidas están definidas en [`../catalog.json`](../catalog.json):

| ID (`category`) | Nombre | Propósito |
| :--- | :--- | :--- |
| `arquitectura` | Arquitectura | Arquitectura y scaffolding de proyectos |
| `automatizacion` | Automatización | Automatización de flujos y tareas repetitivas |
| `calidad` | Calidad | Pruebas, QA, linting y revisión de código |
| `contenido` | Contenido, SEO/AEO y GEO | Arquitectura de contenidos, posicionamiento orgánico, motores de respuesta y citabilidad en LLMs |
| `diseno` | Diseño y Frontend | Dirección de arte, sistemas de diseño, UI artesanal y plataforma web moderna |
| `documentacion` | Documentación | Documentación técnica, changelogs y guías |
| `gobernanza` | Gobernanza | Estándares, versionado, Git y cumplimiento interno |
| `operaciones` | Operaciones | DevOps, despliegue, observabilidad e infraestructura |
| `seguridad` | Seguridad | Auditoría, endurecimiento y buenas prácticas de seguridad |

---

## Estructura de una skill

```text
skills/<nombre-skill>/
├── SKILL.md           # Obligatorio: contrato YAML y flujo de ejecución (<500 líneas)
├── scripts/           # Opcional: scripts deterministas (Python, Bash, Node.js)
├── references/        # Opcional: manuales y referencias cargadas bajo demanda
└── assets/            # Opcional: plantillas, esquemas JSON o recursos estáticos
```

---

## Cómo agregar una nueva skill

1. Copia la plantilla base a un nuevo directorio en `kebab-case`:
   ```bash
   cp -r templates/skill-template skills/<nombre-skill>
   ```
2. Edita `skills/<nombre-skill>/SKILL.md`:
   - Asegura que `name` en el frontmatter coincida exactamente con `<nombre-skill>`.
   - Define `description` como contrato claro de activación (qué hace y cuándo usarla).
   - Mantén el cuerpo por debajo de 500 líneas.
3. Registra la skill en [`../catalog.json`](../catalog.json) dentro del arreglo `"skills"` siguiendo el esquema [`../catalog.schema.json`](../catalog.schema.json):
   ```json
   {
     "id": "<nombre-skill>",
     "name": "<Nombre legible>",
     "version": "0.1.0",
     "category": "automatizacion",
     "status": "active",
     "path": "skills/<nombre-skill>",
     "description": "Describe qué ejecuta la skill y cuándo debe activarla el agente.",
     "authors": ["Sentinel México"],
     "tags": ["ejemplo"],
     "runtimes": ["antigravity", "claude-code", "cursor"]
   }
   ```
4. Agrega la fila correspondiente en la tabla **Skills registradas** de este archivo.
