# Sentinel México · Cluster de Skills para Agentes

[![Versión](https://img.shields.io/badge/version-0.1.0-blue.svg)](version.txt)
[![Estándar](https://img.shields.io/badge/spec-agentskills.io-0A66C2.svg)](https://agentskills.io/specification)
[![Licencia: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Repositorio oficial del **cluster de skills para agentes de IA** desarrollado por el equipo de **Sentinel México**. Está diseñado desde cero bajo el estándar abierto [agentskills.io](https://agentskills.io/specification) para centralizar, documentar y distribuir capacidades reutilizables entre los distintos entornos de desarrollo asistido por agentes.

---

## 1. Propósito del repositorio

Este proyecto funciona como fuente única de verdad para las skills internas y públicas creadas por el equipo de **Sentinel México**:

- **Registro estructurado**: inventario legible por máquina en [`catalog.json`](catalog.json) validado con [`catalog.schema.json`](catalog.schema.json).
- **Índice humano**: tabla de skills y categorías en [`skills/README.md`](skills/README.md).
- **Estandarización**: plantilla base en [`templates/skill-template/SKILL.md`](templates/skill-template/SKILL.md) para que cada nueva skill cumpla el mismo formato desde el primer día.

---

## 2. Estructura del repositorio

```text
Cluster-Skills-for-Agents-STLMexico/
├── .gitignore
├── CHANGELOG.md
├── LICENSE
├── README.md
├── catalog.json
├── catalog.schema.json
├── package.json
├── version.txt
├── scripts/
│   ├── install-skill.sh
│   └── validate-skills.sh
├── skills/
│   ├── README.md
│   ├── artisan-web-design/
│   │   ├── SKILL.md
│   │   ├── assets/
│   │   ├── references/
│   │   └── scripts/
│   ├── semver-governor/
│   │   ├── SKILL.md
│   │   ├── assets/
│   │   ├── references/
│   │   └── scripts/
│   ├── seo-aeo-geo-content-architect/
│   │   ├── SKILL.md
│   │   ├── assets/
│   │   ├── references/
│   │   └── scripts/
│   └── token-economy-governor/
│       ├── SKILL.md
│       ├── references/
│       └── scripts/
└── templates/
    └── skill-template/
        └── SKILL.md
```

---

## 3. Catálogo estructurado (`catalog.json`)

El cluster separa la definición estructurada de las skills de su documentación en Markdown mediante tres piezas sincronizadas:

1. [`catalog.schema.json`](catalog.schema.json): esquema JSON Schema (Draft 2020-12) que define los campos obligatorios, formatos SemVer, estados permitidos (`draft`, `active`, `deprecated`) y reglas de nombrado.
2. [`catalog.json`](catalog.json): registro maestro con los metadatos del cluster, las 9 categorías oficiales (`arquitectura`, `automatizacion`, `calidad`, `contenido`, `diseno`, `documentacion`, `gobernanza`, `operaciones`, `seguridad`) y el arreglo `"skills"`.
3. [`skills/README.md`](skills/README.md): índice visual en Markdown para consulta rápida del equipo.

---

## 4. Estándar de skills (`agentskills.io`)

Toda skill alojada en `skills/<nombre-skill>/` debe cumplir estas reglas:

- **Nombrado `kebab-case`**: el campo `name` del frontmatter YAML (máximo 64 caracteres, patrón `^[a-z0-9-]+$`) debe coincidir exactamente con el nombre del directorio.
- **Contrato de activación (`description`)**: entre 1 y 1024 caracteres describiendo qué hace la skill y cuándo debe activarse.
- **Autoría**: `metadata.author` debe atribuirse a `Sentinel México`.
- **Divulgación progresiva**: mantener `SKILL.md` por debajo de 500 líneas; cuando una skill requiera lógica pesada o manuales extensos, dividirlos en subcarpetas opcionales (`scripts/`, `references/`, `assets/`).

---

## 5. Cómo crear y registrar una nueva skill

1. Copia la plantilla base hacia `skills/<nombre-skill>/`:
   ```bash
   cp -r templates/skill-template skills/<nombre-skill>
   ```
2. Edita `skills/<nombre-skill>/SKILL.md` adaptando `name`, `description`, `metadata.category`, instrucciones y guardrails.
3. Añade la entrada correspondiente en el arreglo `"skills"` de [`catalog.json`](catalog.json) respetando [`catalog.schema.json`](catalog.schema.json).
4. Actualiza la tabla de skills registradas en [`skills/README.md`](skills/README.md).
5. Documenta el cambio en [`CHANGELOG.md`](CHANGELOG.md).

---

## 6. Validación e instalación en agentes

Valida las especificaciones `SKILL.md` y el catálogo antes de publicar:

```bash
bash ./scripts/validate-skills.sh
```

Instala una skill localmente mediante el instalador oficial o directamente desde GitHub:

```bash
# Instalación local por symlink para Universal, Antigravity y Claude Code
./scripts/install-skill.sh --skill artisan-web-design --providers universal,antigravity,claude-code --scope project --method symlink --force

# Instalación remota en el proyecto actual
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <nombre-skill>

# Instalación global para el usuario
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <nombre-skill> -g
```

Rutas principales donde los agentes cargan skills:

| Plataforma | Alcance de proyecto | Alcance de usuario |
| :--- | :--- | :--- |
| **Universal (`.agents`)** | `.agents/skills/<nombre-skill>/` | `~/.config/agents/skills/<nombre-skill>/` |
| **Antigravity** | `.agent/skills/<nombre-skill>/` | `~/.gemini/antigravity/skills/<nombre-skill>/` |
| **Claude Code** | `.claude/skills/<nombre-skill>/` | `~/.claude/skills/<nombre-skill>/` |
| **Cursor** | `.agents/skills/<nombre-skill>/` | `~/.cursor/skills/<nombre-skill>/` |

---

## 7. Organización y licencia

- **Equipo y mantenimiento**: Sentinel México
- **Repositorio oficial**: https://github.com/Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico
- **Licencia**: [MIT License](LICENSE)
