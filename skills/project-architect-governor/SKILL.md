---
name: project-architect-governor
description: Universal multi-device project architect, repository template scaffolder, and relentless Grill-Me design-tree interviewer (v2.0.0 — successor to project-init). Determines whether the effort is a brand-new build, an adaptation, or an integration; discerns project typology (Website, WebApp, Mobile/Native App, Desktop App, API/Backend, Hybrid Ecosystem) and target form-factors (phone, tablet, desktop, Smart TV, smartwatch, or multi-device combinations); interviews the user via Frontier Rounds with Recommended Answers; and applies tailored repository templates that automatically adapt when i18n-governor (/locale/) and theme-style-governor (/styles/ or /themes/) are detected.
license: MIT
compatibility: Universal (Python 3.10+, Git CLI — Claude Code, Antigravity, Cursor, Codex, Gemini CLI, Windsurf)
metadata:
  author: "Sentinel Mexico"
  version: "2.0.0"
  repository: "https://github.com/Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico"
  skill-origin: "skills/project-architect-governor"
  replaces: "project-init"
  category: architecture-and-project-governance
allowed-tools: Bash(git:*) Bash(python3:*) Read Write
---

# Universal Project Architect & Grill-Me Governor (v2.0.0)

Stress-test project ideas through systematic **Design-Tree Grilling** and scaffold deterministic, multi-device repository structures that automatically integrate with `i18n-governor`, `theme-style-governor`, `semver-governor`, `version-sync`, and `readme-generator`.

---

## Stage 0: Version Freshness Gate (Self-Update Check)
Verify if a newer version of `project-architect-governor` exists in the official Sentinel Mexico cluster (cached for 24 hours):

```bash
python3 skills/project-architect-governor/scripts/check_update.py
```
*(Adjust the script path if installed inside `.agent/skills/` or `.agents/skills/`).*
- If `"update_available": true`, pause and ask the user:
  *"⚠️ Se detectó una nueva versión de la skill `project-architect-governor` (v`<latest>` disponible, instalada v`<current>`). ¿Deseas actualizarla antes de continuar? [S/N]"*

---

## Stage 1: Codebase-First Inspection (Grill-Me Rule #1)
**Never ask the user a question that the repository can already answer.** Before asking a single question, run the deterministic workspace inspector:

```bash
python3 skills/project-architect-governor/scripts/architect_engine.py --inspect
```

The JSON payload reveals:
- `is_greenfield` & `inferred_lifecycle_mode` (`"new"` vs `"integration"`)
- `detected_manifests`, `existing_top_directories`, and `git` branch state (`main` and `dev`)
- `ecosystem_governors`: whether `i18n-governor`, `theme-style-governor`, `semver-governor`, and `version-sync` are installed or already configured in `.agent/`.

---

## Stage 2: The `grill-me` Decision-Tree Interview Protocol

Adopt Matt Pocock's **`grill-me` / `grilling`** methodology to refine and stress-test the user's plan before creating or mutating directories:

### Core `grill-me` Rules:
1. **Walk the Design Tree by Frontier Rounds (*La Frontera*):** Map the project as a decision tree where downstream choices depend on upstream answers. In each round, ask **only the current frontier** (decisions whose prerequisites are settled). Never dump 20 dependent questions at once.
2. **Always Provide a Recommended Answer:** For every question you ask, provide your **opinionated recommendation** (`➡️ Recomendación: ...`) explaining *why* it prevents technical debt or edge-case failures.
3. **Challenge Unstated Assumptions:** Push back gently if a combination has hidden traps (e.g., building a Smart TV interface with mouse-only interactions, or a Smartwatch app with complex multi-field forms).
4. **Grillable vs. Ungrillable Stop-Gate:** Architectural boundaries, device targets, offline strategy, tenancy, and `/locale/` or `/styles/` setup are *grillable*. Visual micro-interactions that require seeing a screen to judge are *ungrillable*—stop grilling once the architecture frontier is empty and build the scaffold.

---

### Round 1 — Identity, Lifecycle Mode, Project Typology & Target Devices (Frontier 1)
Skip any item already provided in the user's prompt or answered by `--inspect`. Ask the remaining items of Frontier 1 clearly with your recommended defaults:

**🏗️ Ronda 1 de Arquitectura (`project-architect-governor` — Frontera de Identidad y Pantallas):**

1. **Origen y Modo de Ciclo de Vida (`--mode`):**
   - `[1]` **Proyecto Nuevo (`new`):** Creación desde cero (ramas `main` + `dev`, versión `1.0.0`, scaffolding completo).
   - `[2]` **Adaptación / Portabilidad (`adaptation`):** Adaptar otro proyecto existente hacia nuevas pantallas o stack reutilizando diccionarios `/locale/` y tokens visuales.
   - `[3]` **Integración / Extensión (`integration`):** Acoplar de forma no destructiva un nuevo módulo, servicio o dispositivo dentro de un repositorio vivo.
2. **Tipología del Proyecto (`--type` — Determina la Plantilla del Repositorio):**
   - `[A]` **`website`**: Sitio Web (Landing page, Corporativo, Blog/Editorial, Docs, E-commerce).
   - `[B]` **`webapp`**: Aplicación Web Interactiva (SaaS, PWA, Dashboard, Plataforma Multi-tenant).
   - `[C]` **`mobile_app`**: Aplicación Nativa / Multiplataforma para dispositivos personales.
   - `[D]` **`desktop_app`**: Aplicación de Escritorio (Electron, Tauri, PyQt6).
   - `[E]` **`api_backend`**: API, Microservicio, Backend puro o CLI.
   - `[F]` **`hybrid_ecosystem`**: Monorepo Completo (`frontend/`, `backend/`, `api/` + dispositivos).
3. **Dispositivos y Factores de Forma Objetivo (`--devices` — Puedes elegir uno o combinar varios):**
   - `[M]` **Celular (`phone`)** *(320px–480px, Touch 44px, Safe-Area Notch, Bottom Tab Bar)*
   - `[T]` **Tableta (`tablet`)** *(600px–1024px, Split-View Master-Detail, Navigation Rail)*
   - `[D]` **Computadora (`desktop`)** *(1024px–4K, Multi-panel, Atajos de teclado)*
   - `[TV]` **Televisión (`tv`)** *(Smart TV 10-Foot UI a 3 metros, Control Remoto D-Pad sin mouse, Overscan 5%)*
   - `[W]` **Reloj (`watch`)** *(Smartwatch 160px–240px circular/rectangular, Negro OLED `#000000`, flujos `< 5s`)*

Wait for the user's Round 1 answer.

---

### Round 2 — Deep-Dive Frontier & Ecosystem Governors (`--grill-tree`)
Once Round 1 is answered, generate the exact Round 2 decision frontier deterministically:

```bash
python3 skills/project-architect-governor/scripts/architect_engine.py --grill-tree \
  --mode <new|adaptation|integration> \
  --type <website|webapp|mobile_app|desktop_app|api_backend|hybrid_ecosystem> \
  --devices "<phone,tablet,desktop,tv,watch>"
```

Present the `frontier_questions` returned by `--grill-tree` (each with its **`recommended`** answer!), covering:
- **Architectural & Device-Specific Edge Cases:** (e.g., Multi-tenancy & Offline PWA for `webapp`; D-Pad focus rings for `tv`; `< 5s` glanceable flows for `watch`; shared contracts for `adaptation`/`integration`).
- **If `i18n_governor` is detected and not yet configured:** Ask for the **Primary Reference Language** (e.g. `es` or `en`) and **Target Languages** from the 51-language catalog for `/locale/`.
- **If `theme_style_governor` is detected and project has UI:** Ask whether the master visual vault should be **`/styles/`** or **`/themes/`**, and confirm `light` + `dark` with **Automatic OS Theme Detection (`both`)**.

*(If a deeper Round 3 is needed to resolve a conflict in the user's Round 2 answers, ask only that remaining branch until the frontier is empty).*

---

## Stage 3: Deterministic Template Scaffolding & Governor Handshake
Once the grilling frontier is settled, execute `--scaffold` to build the repository template and automatically configure `i18n-governor` and `theme-style-governor`:

```bash
python3 skills/project-architect-governor/scripts/architect_engine.py --scaffold \
  --mode <new|adaptation|integration> \
  --type <website|webapp|mobile_app|desktop_app|api_backend|hybrid_ecosystem> \
  --devices "<selected_devices>" \
  --primary-lang <es|en|...> \
  --target-langs "<code1,code2,...>" \
  --style-folder <styles|themes> \
  --theme-modes <both|light|dark> \
  --primary-theme <dark|light> \
  --summary "<concise description>" \
  --glossary '<optional JSON dictionary of domain terms>'
```

### What `--scaffold` Executes Deterministically:
1. **Git & Branch Invariants:** Initializes Git (if needed) and guarantees both `main` (production) and `dev` (development) branches exist.
2. **Project-Type Template + Device Overlays:** Applies the exact `/src/` directory structure for the chosen `--type` (including mandatory `img/`, `video/`, `audio/`, `icons/`) plus device-specific directories (`tv-leanback/`, `watch-glanceable/`, `layouts/split-view/`, `navigation/bottom-tabs/`).
3. **`i18n-governor` Structural Adaptation:** Creates `/locale/` in every active workspace and invokes `i18n_manager.py --configure` to provision `<primary>.json` and all selected target language files.
4. **`theme-style-governor` Structural Adaptation:** When `theme-style-governor` is detected on a UI project, replaces generic style folders with the canonical `/<styles|themes>/` 7-subfolder architecture (`tokens/`, `themes/` [`light.json` & `dark.json`], `base/`, `layouts/` [`responsive.css` + `device-tv-10ft.css`, `device-watch-glanceable.css`, `device-tablet.css`, `device-phone.css`], `components/`, `utilities/`, `adapters/`) and compiles `index.css`.
5. **Root Artifacts & Blueprint:** Creates `package.json` at `1.0.0` (if no manifest exists), `changelog.md`, `changelog-dev.md`, `GLOSSARY.md` (if domain terms were settled), `.gitignore`, and saves `.agent/project-blueprint.json`.

---

## Stage 4: Architectural Health Audit & Downstream Hand-off (`--doctor`)
Verify the generated structure and hand off to downstream skills:

```bash
python3 skills/project-architect-governor/scripts/architect_engine.py --doctor
```
- If `README.md` is a newly created stub, hand off to **`readme-generator`** so the user can choose the README language (`ES` / `EN` / `BI`) and optional modules.
- If `repo-graph-index` is present, trigger its `--init` / `--sync` to index the new architecture.
