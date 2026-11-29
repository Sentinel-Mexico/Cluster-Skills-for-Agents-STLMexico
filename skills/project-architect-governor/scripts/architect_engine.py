#!/usr/bin/env python3
"""
Deterministic Project Architect, Multi-Device Template & Grill-Me Decision Engine (v2.0.0).
Replaces and expands project-init for Sentinel Mexico & Public Open Source repositories.

Subsystems:
1. Codebase-First Inspector & Installed Governor Detector (--inspect)
2. Grill-Me Decision-Tree Frontier Generator with Recommended Answers (--grill-tree)
3. Project-Type & Multi-Device Repository Template Scaffolder (--scaffold)
4. Dynamic Ecosystem Handshake (Auto-adapts structure when i18n-governor & theme-style-governor are detected)
5. Non-Destructive Adaptation & Integration Retrofitter (modes: new | adaptation | integration)
6. Architectural Doctor & Blueprint Memory (.agent/project-blueprint.json) (--doctor)
"""
import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

VALID_LIFECYCLE_MODES = ("new", "adaptation", "integration")
VALID_PROJECT_TYPES = ("website", "webapp", "mobile_app", "desktop_app", "api_backend", "hybrid_ecosystem")
VALID_DEVICES = ("phone", "tablet", "desktop", "tv", "watch")

SKILL_SEARCH_PATHS = [
    "skills",
    ".agent/skills",
    ".agents/skills",
    ".claude/skills",
]


def load_templates_catalog() -> Dict[str, Any]:
    tpath = Path(__file__).resolve().parent.parent / "assets" / "repo-templates.json"
    if tpath.exists():
        try:
            return json.loads(tpath.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"version": "2.0.0", "project_types": {}, "device_overlays": {}}


def run_cmd(root: Path, args: List[str]) -> Tuple[int, str, str]:
    res = subprocess.run(
        args,
        cwd=str(root),
        capture_output=True,
        text=True,
        errors="replace"
    )
    return res.returncode, res.stdout.strip(), res.stderr.strip()


def find_governor_script(root: Path, skill_name: str, script_name: str) -> Optional[Path]:
    """
    Locates a sibling governor script either inside the target project,
    the parent skill cluster, or user home skill directories.
    """
    candidates: List[Path] = []
    # 1. Inside target repository
    for prefix in SKILL_SEARCH_PATHS:
        candidates.append(root / prefix / skill_name / "scripts" / script_name)
    # 2. Sibling to this script's own skill directory
    own_skills_root = Path(__file__).resolve().parent.parent.parent
    candidates.append(own_skills_root / skill_name / "scripts" / script_name)
    # 3. Global home directories
    home = Path.home()
    candidates.append(home / ".agent" / "skills" / skill_name / "scripts" / script_name)
    candidates.append(home / ".claude" / "skills" / skill_name / "scripts" / script_name)

    for c in candidates:
        if c.exists() and c.is_file():
            return c
    return None


def detect_ecosystem_governors(root: Path) -> Dict[str, Any]:
    i18n_script = find_governor_script(root, "i18n-governor", "i18n_manager.py")
    theme_script = find_governor_script(root, "theme-style-governor", "theme_manager.py")
    semver_script = find_governor_script(root, "semver-governor", "semver_bump.py")
    vsync_script = find_governor_script(root, "version-sync", "sync_version.py")
    rgraph_script = find_governor_script(root, "repo-graph-index", "repo_graph.py")

    i18n_cfg = root / ".agent" / "i18n-config.json"
    theme_cfg = root / ".agent" / "theme-style-config.json"

    return {
        "i18n_governor": {
            "detected": i18n_script is not None or i18n_cfg.exists(),
            "script_path": str(i18n_script) if i18n_script else None,
            "configured": i18n_cfg.exists(),
            "config": json.loads(i18n_cfg.read_text(encoding="utf-8")) if i18n_cfg.exists() else None
        },
        "theme_style_governor": {
            "detected": theme_script is not None or theme_cfg.exists(),
            "script_path": str(theme_script) if theme_script else None,
            "configured": theme_cfg.exists(),
            "config": json.loads(theme_cfg.read_text(encoding="utf-8")) if theme_cfg.exists() else None
        },
        "semver_governor": {
            "detected": semver_script is not None,
            "script_path": str(semver_script) if semver_script else None
        },
        "version_sync": {
            "detected": vsync_script is not None,
            "script_path": str(vsync_script) if vsync_script else None
        },
        "repo_graph_index": {
            "detected": rgraph_script is not None,
            "script_path": str(rgraph_script) if rgraph_script else None
        }
    }


def inspect_workspace(root: Path) -> Dict[str, Any]:
    """
    Codebase-First Inspection (Grill-Me Rule #1):
    Answers everything the existing repository can already tell us so the agent never wastes
    the user's time asking redundant questions.
    """
    git_exists = (root / ".git").exists()
    branches: List[str] = []
    current_branch = "none"
    if git_exists:
        _, b_out, _ = run_cmd(root, ["git", "branch", "--format=%(refname:short)"])
        branches = [b.strip() for b in b_out.splitlines() if b.strip()]
        _, c_out, _ = run_cmd(root, ["git", "branch", "--show-current"])
        current_branch = c_out or "detached"

    manifests_found = [
        m for m in ("package.json", "pyproject.toml", "Cargo.toml", "composer.json", "pubspec.yaml", "app.json", "version.txt", "VERSION")
        if (root / m).exists()
    ]

    top_dirs = sorted([
        d.name for d in root.iterdir()
        if d.is_dir() and not d.name.startswith(".") and d.name not in ("node_modules", "venv", ".venv", "dist", "build")
    ]) if root.exists() else []

    blueprint_path = root / ".agent" / "project-blueprint.json"
    existing_blueprint = None
    if blueprint_path.exists():
        try:
            existing_blueprint = json.loads(blueprint_path.read_text(encoding="utf-8"))
        except Exception:
            pass

    governors = detect_ecosystem_governors(root)
    is_greenfield = (len(manifests_found) == 0 and len(top_dirs) == 0)

    inferred_mode = "new" if is_greenfield else "integration"

    return {
        "status": "inspected",
        "root_name": root.name,
        "is_greenfield": is_greenfield,
        "inferred_lifecycle_mode": inferred_mode,
        "git": {
            "initialized": git_exists,
            "current_branch": current_branch,
            "branches": branches,
            "has_main": "main" in branches,
            "has_dev": "dev" in branches
        },
        "detected_manifests": manifests_found,
        "existing_top_directories": top_dirs,
        "existing_root_docs": {
            "readme": (root / "README.md").exists() or (root / "readme.md").exists(),
            "changelog_main": (root / "changelog.md").exists(),
            "changelog_dev": (root / "changelog-dev.md").exists(),
            "glossary": (root / "GLOSSARY.md").exists()
        },
        "existing_blueprint": existing_blueprint,
        "ecosystem_governors": governors
    }


def generate_grill_frontier(
    root: Path,
    lifecycle_mode: str,
    project_type: str,
    devices_raw: str
) -> Dict[str, Any]:
    """
    Generates the intelligent Grill-Me decision tree frontier tailored to the exact
    project type, device form-factors, lifecycle mode, and detected governors.
    """
    catalog = load_templates_catalog()
    inspection = inspect_workspace(root)
    governors = inspection["ecosystem_governors"]

    pt_info = catalog.get("project_types", {}).get(project_type, {})
    dev_overlays = catalog.get("device_overlays", {})

    selected_devices = [
        d.strip().lower() for d in re.split(r"[,;\s]+", devices_raw)
        if d.strip().lower() in VALID_DEVICES
    ]
    if not selected_devices:
        selected_devices = ["desktop", "phone"] if pt_info.get("has_ui", True) else []

    frontier_rounds: List[Dict[str, Any]] = []

    # Branch 1: Lifecycle & Adaptation/Integration Boundaries (if not brand new)
    if lifecycle_mode in ("adaptation", "integration"):
        frontier_rounds.append({
            "branch": "lifecycle_boundary",
            "question": (
                "Dado que es una Adaptación/Integración sobre una base existente: "
                "¿Qué módulos, contratos de datos o diccionarios (`/locale/` y tokens de tema) deben compartirse con el proyecto origen y qué debe aislarse en su propio entorno?"
            ),
            "recommended": (
                "Reutilizar `/locale/` y los tokens base de color (`light.json`/`dark.json`), pero aislar la nueva lógica y vistas del dispositivo en su propio sub-entorno sin alterar las rutas existentes."
            ),
            "decision_type": "grillable"
        })

    # Branch 2: Project-Type Core Architecture Questions
    for q in pt_info.get("grill_questions", []):
        frontier_rounds.append({
            "branch": f"project_type_{project_type}",
            "id": q["id"],
            "question": q["question"],
            "recommended": q["recommended"],
            "decision_type": "grillable"
        })

    # Branch 3: Device Form-Factor Specific Constraints (Phone, Tablet, Desktop, TV, Watch)
    for dev in selected_devices:
        ov = dev_overlays.get(dev)
        if ov and ov.get("grill_question"):
            rec_map = {
                "phone": "Bottom Tab Bar (máximo 4-5 iconos en zona del pulgar), áreas táctiles >= 44px y protección de notch `env(safe-area-inset-*)`.",
                "tablet": "Layout adaptable Master-Detail (lista + vista detallada simultánea) con Navigation Rail lateral.",
                "desktop": "Atajos de teclado rápidos, paneles colapsables y aprovechamiento de ancho hasta 1440px sin estirar líneas de texto (>68ch).",
                "tv": "Navegación 100% por foco espacial D-Pad (anillo de foco de 4px con escala 1.04x), margen Overscan del 5% y tipografía legible a 3 metros (>=24px).",
                "watch": "Fondo OLED negro puro (#000000), flujo de vistazo rápido (<5 segundos, 1 acción principal por pantalla) compatible con pantalla circular y rectangular."
            }
            frontier_rounds.append({
                "branch": f"device_{dev}",
                "device": dev,
                "question": ov["grill_question"],
                "recommended": rec_map.get(dev, "Aplicar layout nativo del factor de forma."),
                "decision_type": "grillable"
            })

    # Branch 4: Multi-Device Synchronization (if >1 device selected)
    if len(selected_devices) > 1:
        frontier_rounds.append({
            "branch": "multi_device_continuity",
            "question": f"Seleccionaste múltiples dispositivos ({', '.join(selected_devices)}): ¿El usuario podrá iniciar una acción en uno (ej. Celular/Reloj) y continuarla en tiempo real en otro (ej. WebApp/TV)?",
            "recommended": "Mantener el estado de sesión sincronizado mediante eventos ligeros y compartir el mismo catálogo `/locale/` y tokens semánticos.",
            "decision_type": "grillable"
        })

    # Branch 5: i18n-governor Integration Branch (if detected)
    if governors["i18n_governor"]["detected"]:
        i18n_cfg = governors["i18n_governor"]["config"]
        if i18n_cfg:
            frontier_rounds.append({
                "branch": "i18n_governor_detected",
                "already_answered_by_codebase": True,
                "note": f"i18n-governor ya está configurado con idioma principal '{i18n_cfg.get('primary_language')}' y {len(i18n_cfg.get('target_languages', []))} idiomas destino en `/locale/`."
            })
        else:
            frontier_rounds.append({
                "branch": "i18n_governor_setup",
                "question": "Se detectó `i18n-governor` en el clúster: ¿Cuál será el Idioma Principal de referencia (ej. `es` o `en`) y a cuáles de los 51 idiomas deseas traducir `/locale/`?",
                "recommended": "Definir `es` (o `en`) como referencia maestra y activar al menos `es, en, pt, fr, de` desde el inicio con cero texto quemado en código.",
                "decision_type": "grillable"
            })

    # Branch 6: theme-style-governor Integration Branch (if detected and project has UI)
    if governors["theme_style_governor"]["detected"] and pt_info.get("has_ui", True):
        theme_cfg = governors["theme_style_governor"]["config"]
        if theme_cfg:
            frontier_rounds.append({
                "branch": "theme_style_governor_detected",
                "already_answered_by_codebase": True,
                "note": f"theme-style-governor ya está configurado en `/{theme_cfg.get('canonical_folder_name', 'styles')}/` con modos {theme_cfg.get('enabled_themes')} y auto-detección del SO."
            })
        else:
            frontier_rounds.append({
                "branch": "theme_style_governor_setup",
                "question": "Se detectó `theme-style-governor`: ¿Prefieres nombrar la carpeta visual maestra `/styles/` o `/themes/`, y cuál archivo (`dark` o `light`) será tu referencia maestra con auto-detección del tema del Sistema Operativo?",
                "recommended": "Usar `/styles/`, habilitar ambos modos (`both`: `light` + `dark` con auto-detección del SO por defecto) y usar `dark` como archivo de referencia.",
                "decision_type": "grillable"
            })

    return {
        "status": "grill_frontier_ready",
        "lifecycle_mode": lifecycle_mode,
        "project_type": project_type,
        "selected_devices": selected_devices,
        "detected_governors": {
            "i18n_governor": governors["i18n_governor"]["detected"],
            "theme_style_governor": governors["theme_style_governor"]["detected"]
        },
        "frontier_questions": frontier_rounds
    }


def ensure_git_and_branches(root: Path) -> Dict[str, Any]:
    git_dir = root / ".git"
    if not git_dir.exists():
        run_cmd(root, ["git", "init", "-b", "main"])

    # Ensure initial commit exists if repo is completely empty so we can create 'dev' branch
    code_head, _, _ = run_cmd(root, ["git", "rev-parse", "--verify", "HEAD"])
    if code_head != 0:
        gitkeep = root / ".gitkeep"
        gitkeep.write_text("", encoding="utf-8")
        run_cmd(root, ["git", "add", ".gitkeep"])
        run_cmd(root, ["git", "commit", "-m", "chore: initial repository genesis"])
        gitkeep.unlink(missing_ok=True)

    _, b_out, _ = run_cmd(root, ["git", "branch", "--format=%(refname:short)"])
    branches = [b.strip() for b in b_out.splitlines() if b.strip()]

    if "main" not in branches:
        run_cmd(root, ["git", "branch", "-M", "main"])
        branches.append("main")

    if "dev" not in branches:
        run_cmd(root, ["git", "branch", "dev"])
        branches.append("dev")

    return {"git_initialized": True, "branches": sorted(list(set(branches)))}


def scaffold_repository(
    root: Path,
    lifecycle_mode: str,
    project_type: str,
    devices_raw: str,
    workspaces_raw: Optional[str] = None,
    primary_lang: str = "es",
    target_langs: str = "en",
    style_folder: str = "styles",
    theme_modes: str = "both",
    primary_theme: str = "dark",
    project_summary: str = "",
    glossary_terms_json: Optional[str] = None
) -> Dict[str, Any]:
    """
    Applies the canonical repository structure template for `project_type` and `devices`,
    dynamically adapting the directory layout if `i18n-governor` and/or `theme-style-governor`
    are detected in the environment.
    """
    catalog = load_templates_catalog()
    if project_type not in catalog.get("project_types", {}):
        return {"status": "error", "message": f"Unsupported project_type '{project_type}'. Choose from: {VALID_PROJECT_TYPES}"}

    pt_template = catalog["project_types"][project_type]
    dev_overlays = catalog.get("device_overlays", {})

    selected_devices = [
        d.strip().lower() for d in re.split(r"[,;\s]+", devices_raw)
        if d.strip().lower() in VALID_DEVICES
    ]
    if not selected_devices and pt_template.get("has_ui", True):
        selected_devices = ["desktop", "phone"]

    if workspaces_raw and workspaces_raw.strip():
        workspaces = [w.strip() for w in re.split(r"[,;\s]+", workspaces_raw) if w.strip()]
    else:
        workspaces = list(pt_template.get("default_workspaces", ["root"]))
        # If hybrid_ecosystem and mobile/tv/watch selected, add dedicated device workspaces if not present
        if project_type == "hybrid_ecosystem":
            for d in selected_devices:
                if d in ("tv", "watch") and d not in workspaces:
                    workspaces.append(d)
                elif d in ("phone", "tablet") and "mobile" not in workspaces:
                    workspaces.append("mobile")

    governors = detect_ecosystem_governors(root)
    has_i18n_gov = governors["i18n_governor"]["detected"]
    has_theme_gov = governors["theme_style_governor"]["detected"]
    has_ui = pt_template.get("has_ui", True)

    created_dirs: List[str] = []
    created_files: List[str] = []
    governor_actions: Dict[str, Any] = {}

    # 1. Ensure Git & mandatory 'main' + 'dev' branches
    git_res = ensure_git_and_branches(root)

    # 2. Create root extra directories from template (e.g., public, docs, tests, packages/shared-core)
    for rdir in pt_template.get("root_extra_dirs", []):
        p = root / rdir
        p.mkdir(parents=True, exist_ok=True)
        created_dirs.append(str(p.relative_to(root)))

    # 3. Provision each workspace environment (root or frontend, backend, api, mobile, tv, watch)
    for ws in workspaces:
        ws_root = root if ws == "root" else (root / ws)
        ws_root.mkdir(parents=True, exist_ok=True)

        # Determine whether this specific workspace has a visual UI
        ws_has_ui = has_ui and (ws.lower() not in ("backend", "api", "worker", "cli"))

        # 3a. Create /src/ hierarchy with template subdirs + mandatory media dirs + device overlay dirs
        src_dir = ws_root / "src"
        src_subdirs = list(pt_template.get("src_subdirs", []))

        if not ws_has_ui:
            # Backend/API workspace uses api_backend src structure
            src_subdirs = list(catalog["project_types"]["api_backend"]["src_subdirs"]) + ["img", "video", "audio", "icons"]
        else:
            # Add device-specific subdirectories inside src/
            for dev in selected_devices:
                ov = dev_overlays.get(dev, {})
                for extra_sd in ov.get("extra_src_dirs", []):
                    if extra_sd not in src_subdirs:
                        src_subdirs.append(extra_sd)

            # Note: If theme-style-governor is NOT detected, add fallback src/styles;
            # If theme-style-governor IS detected, styles live in canonical /<styles|themes>/ at workspace root!
            if not has_theme_gov and "styles" not in src_subdirs:
                src_subdirs.append("styles")

        for sd in src_subdirs:
            target_sd = src_dir / sd
            target_sd.mkdir(parents=True, exist_ok=True)
            created_dirs.append(str(target_sd.relative_to(root)))

        # 3b. Always create canonical /locale/ inside each workspace
        locale_dir = ws_root / "locale"
        locale_dir.mkdir(parents=True, exist_ok=True)
        created_dirs.append(str(locale_dir.relative_to(root)))

    # 4. Dynamic Integration with i18n-governor (if detected)
    if has_i18n_gov and governors["i18n_governor"]["script_path"]:
        i18n_script = governors["i18n_governor"]["script_path"]
        code_i, out_i, err_i = run_cmd(
            root,
            [sys.executable, i18n_script, "--root", str(root), "--configure", "--primary", primary_lang, "--targets", target_langs]
        )
        if code_i == 0:
            try:
                governor_actions["i18n_governor"] = json.loads(out_i)
            except Exception:
                governor_actions["i18n_governor"] = {"status": "configured"}
        else:
            governor_actions["i18n_governor"] = {"status": "error", "details": err_i or out_i}
    else:
        # Fallback if i18n-governor is not installed: create primary & target .json in /locale/
        for ws in workspaces:
            ws_root = root if ws == "root" else (root / ws)
            loc_dir = ws_root / "locale"
            for lcode in [primary_lang] + [t.strip() for t in target_langs.split(",") if t.strip()]:
                lf = loc_dir / f"{lcode}.json"
                if not lf.exists():
                    lf.write_text(json.dumps({"app": {"title": root.name}}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
                    created_files.append(str(lf.relative_to(root)))

    # 5. Dynamic Integration with theme-style-governor (if detected and project has UI)
    if has_ui:
        if has_theme_gov and governors["theme_style_governor"]["script_path"]:
            theme_script = governors["theme_style_governor"]["script_path"]
            code_t, out_t, err_t = run_cmd(
                root,
                [
                    sys.executable, theme_script,
                    "--root", str(root),
                    "--configure",
                    "--folder-name", style_folder,
                    "--modes", theme_modes,
                    "--primary", primary_theme
                ]
            )
            if code_t == 0:
                try:
                    governor_actions["theme_style_governor"] = json.loads(out_t)
                except Exception:
                    governor_actions["theme_style_governor"] = {"status": "configured"}
            else:
                governor_actions["theme_style_governor"] = {"status": "error", "details": err_t or out_t}

            # Inject device-specific CSS overlays (phone, tablet, desktop, tv, watch) into /<styles|themes>/layouts/
            for ws in workspaces:
                if ws.lower() in ("backend", "api", "worker", "cli"):
                    continue
                ws_root = root if ws == "root" else (root / ws)
                layouts_dir = ws_root / style_folder / "layouts"
                if layouts_dir.is_dir():
                    for dev in selected_devices:
                        ov = dev_overlays.get(dev)
                        if ov and ov.get("css_overlay_file"):
                            ov_path = layouts_dir / ov["css_overlay_file"]
                            if not ov_path.exists():
                                ov_path.write_text(ov["css_rules"], encoding="utf-8")
                                created_files.append(str(ov_path.relative_to(root)))
                    # Recompile index.css so the new device overlay CSS files are auto-imported
                    run_cmd(root, [sys.executable, theme_script, "--root", str(root), "--compile"])

    # 6. Root Governance Files (Non-destructive in 'adaptation' or 'integration' modes)
    date_now = datetime.now().strftime("%Y-%m-%d")

    # 6a. package.json / version.txt at 1.0.0 if no manifest exists
    has_any_manifest = any((root / m).exists() for m in ("package.json", "pyproject.toml", "Cargo.toml", "composer.json", "version.txt", "VERSION"))
    if not has_any_manifest:
        pkg_file = root / "package.json"
        pkg_file.write_text(
            json.dumps(
                {
                    "name": root.name.lower().replace(" ", "-"),
                    "version": "1.0.0",
                    "description": project_summary or f"{pt_template.get('label_en')} governed by Sentinel Mexico",
                    "license": "MIT",
                    "private": True
                },
                indent=2,
                ensure_ascii=False
            ) + "\n",
            encoding="utf-8"
        )
        created_files.append("package.json")

    # 6b. Changelogs & README (preserve existing in integration/adaptation mode)
    changelog_main = root / "changelog.md"
    if not changelog_main.exists():
        changelog_main.write_text(
            f"# CHANGELOG — Producción (`main`)\n\n"
            f"## [1.0.0] - {date_now} (RELEASE)\n"
            f"### Resumen\n"
            f"- Inicialización arquitectónica (`{project_type}`) para dispositivos: `{', '.join(selected_devices) or 'server'}`.\n",
            encoding="utf-8"
        )
        created_files.append("changelog.md")

    changelog_dev = root / "changelog-dev.md"
    if not changelog_dev.exists():
        changelog_dev.write_text(
            f"# CHANGELOG-DEV — Desarrollo (`dev`)\n\n"
            f"## [1.0.0] - {date_now} (INIT)\n"
            f"### Resumen\n"
            f"- Configuración de plantilla `{project_type}` ({lifecycle_mode}), `/locale/` y estructura visual.\n",
            encoding="utf-8"
        )
        created_files.append("changelog-dev.md")

    readme_path = root / "README.md"
    if not readme_path.exists() and not (root / "readme.md").exists():
        # Leave a 2-line stub so readme-generator automatically detects reason == 'empty_readme'
        # and prompts the user for language (ES/EN/BI) and optional modules!
        readme_path.write_text(f"# {root.name}\n", encoding="utf-8")
        created_files.append("README.md")

    # 6c. Ubiquitous Language Glossary (GLOSSARY.md from grill-me / grill-with-docs methodology)
    if glossary_terms_json:
        try:
            g_terms = json.loads(glossary_terms_json)
            g_path = root / "GLOSSARY.md"
            g_lines = [
                "# Domain Glossary (Ubiquitous Language)",
                "",
                "Términos canónicos acordados durante la sesión `grill-me` para mantener consistencia en código, base de datos y `/locale/`:",
                ""
            ]
            for term, definition in g_terms.items():
                g_lines.append(f"- **{term}**: {definition}")
            g_path.write_text("\n".join(g_lines) + "\n", encoding="utf-8")
            created_files.append("GLOSSARY.md")
        except Exception:
            pass

    # 6d. Security-hardened .gitignore
    gitignore = root / ".gitignore"
    if not gitignore.exists():
        gitignore.write_text(
            "# Dependencies & Build Artifacts\n"
            "node_modules/\ndist/\nbuild/\nout/\n.next/\n.turbo/\ntarget/\n__pycache__/\n*.py[cod]\n.venv/\nvenv/\n\n"
            "# Secrets & Environment Variables\n"
            ".env\n.env.local\n.env.*.local\n*.pem\n*.key\n*.keystore\n*.jks\n*.p12\n\n"
            "# OS & IDE\n"
            ".DS_Store\nThumbs.db\n.idea/\n.vscode/*\n!.vscode/extensions.json\n",
            encoding="utf-8"
        )
        created_files.append(".gitignore")

    # 7. Persist Master Architectural Blueprint in .agent/project-blueprint.json
    blueprint_payload = {
        "schema_version": "2.0.0",
        "governed_by": "project-architect-governor",
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "project_name": root.name,
        "project_summary": project_summary,
        "lifecycle_mode": lifecycle_mode,
        "project_type": project_type,
        "target_devices": selected_devices,
        "workspaces": workspaces,
        "integrations": {
            "i18n_governor_active": has_i18n_gov,
            "primary_language": primary_lang,
            "target_languages": [t.strip() for t in target_langs.split(",") if t.strip()],
            "theme_style_governor_active": has_theme_gov and has_ui,
            "visual_master_folder": f"/{style_folder}/" if has_ui else None,
            "theme_modes": theme_modes if has_ui else None,
            "primary_theme": primary_theme if has_ui else None
        }
    }
    bp_path = root / ".agent" / "project-blueprint.json"
    bp_path.parent.mkdir(parents=True, exist_ok=True)
    bp_path.write_text(json.dumps(blueprint_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    created_files.append(".agent/project-blueprint.json")

    return {
        "status": "scaffolded",
        "lifecycle_mode": lifecycle_mode,
        "project_type": project_type,
        "target_devices": selected_devices,
        "workspaces_provisioned": workspaces,
        "git": git_res,
        "governor_handshakes": governor_actions,
        "directories_created_count": len(created_dirs),
        "sample_directories": created_dirs[:25],
        "files_created": sorted(list(set(created_files))),
        "blueprint_path": ".agent/project-blueprint.json"
    }


def run_architect_doctor(root: Path) -> Tuple[int, Dict[str, Any]]:
    """
    Audits architectural compliance against the saved .agent/project-blueprint.json
    and Sentinel Mexico structural invariants.
    """
    inspection = inspect_workspace(root)
    bp = inspection["existing_blueprint"]
    issues: List[str] = []

    if not inspection["git"]["initialized"]:
        issues.append("Git repository is not initialized.")
    else:
        if not inspection["git"]["has_main"]:
            issues.append("Missing mandatory production branch 'main'.")
        if not inspection["git"]["has_dev"]:
            issues.append("Missing mandatory development branch 'dev'.")

    if not inspection["existing_root_docs"]["changelog_main"]:
        issues.append("Missing root 'changelog.md'.")
    if not inspection["existing_root_docs"]["changelog_dev"]:
        issues.append("Missing root 'changelog-dev.md'.")
    if not inspection["existing_root_docs"]["readme"]:
        issues.append("Missing root 'README.md'.")

    workspaces = bp.get("workspaces", ["root"]) if bp else ["root"]
    for ws in workspaces:
        ws_root = root if ws == "root" else (root / ws)
        if not (ws_root / "src").is_dir():
            issues.append(f"Workspace '{ws}' is missing mandatory '/src/' directory.")
        else:
            for mdir in ("img", "video", "audio", "icons"):
                if not (ws_root / "src" / mdir).is_dir():
                    issues.append(f"Workspace '{ws}/src/' is missing mandatory media folder '{mdir}/'.")
        if not (ws_root / "locale").is_dir():
            issues.append(f"Workspace '{ws}' is missing mandatory '/locale/' directory.")

    return (0 if not issues else 1), {
        "status": "healthy" if not issues else "architectural_drift_detected",
        "blueprint_loaded": bp is not None,
        "project_type": bp.get("project_type") if bp else "unconfigured",
        "target_devices": bp.get("target_devices") if bp else [],
        "issues_count": len(issues),
        "issues": issues
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Deterministic Project Architect, Multi-Device Template & Grill-Me Engine v2.0.0"
    )
    parser.add_argument("--root", type=str, default=".", help="Target repository root")
    parser.add_argument("--inspect", action="store_true", help="Codebase-First inspection & installed governor detection")
    parser.add_argument("--list-templates", action="store_true", help="List all project type templates and device overlays")
    parser.add_argument("--grill-tree", action="store_true", help="Generate the dynamic Grill-Me decision frontier for a project type & devices")
    parser.add_argument("--scaffold", action="store_true", help="Apply project template, device overlays, and i18n/theme governor structures")
    parser.add_argument("--doctor", action="store_true", help="Audit repository structure against .agent/project-blueprint.json")

    parser.add_argument("--mode", type=str, default="new", choices=VALID_LIFECYCLE_MODES, help="Lifecycle mode: new | adaptation | integration")
    parser.add_argument("--type", type=str, default="webapp", choices=VALID_PROJECT_TYPES, help="Project type template")
    parser.add_argument("--devices", type=str, default="desktop,phone", help="Comma-separated devices: phone,tablet,desktop,tv,watch")
    parser.add_argument("--workspaces", type=str, default=None, help="Optional custom workspaces (e.g., 'frontend,backend,api,mobile')")
    parser.add_argument("--primary-lang", type=str, default="es", help="Primary reference language for i18n-governor (/locale/)")
    parser.add_argument("--target-langs", type=str, default="en", help="Comma-separated target languages from the 51-language catalog")
    parser.add_argument("--style-folder", type=str, default="styles", choices=["styles", "themes"], help="Master visual folder for theme-style-governor")
    parser.add_argument("--theme-modes", type=str, default="both", choices=["both", "light", "dark"], help="Supported theme modes (default: both with OS auto-detect)")
    parser.add_argument("--primary-theme", type=str, default="dark", choices=["dark", "light"], help="Primary reference theme file")
    parser.add_argument("--summary", type=str, default="", help="Concise project summary")
    parser.add_argument("--glossary", type=str, default=None, help="JSON object of domain glossary terms settled during grilling")

    args = parser.parse_args()
    root = Path(args.root).resolve()

    if args.inspect:
        print(json.dumps(inspect_workspace(root), indent=2, ensure_ascii=False))
        return 0

    if args.list_templates:
        print(json.dumps(load_templates_catalog(), indent=2, ensure_ascii=False))
        return 0

    if args.grill_tree:
        res = generate_grill_frontier(root, lifecycle_mode=args.mode, project_type=args.type, devices_raw=args.devices)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.scaffold:
        res = scaffold_repository(
            root=root,
            lifecycle_mode=args.mode,
            project_type=args.type,
            devices_raw=args.devices,
            workspaces_raw=args.workspaces,
            primary_lang=args.primary_lang,
            target_langs=args.target_langs,
            style_folder=args.style_folder,
            theme_modes=args.theme_modes,
            primary_theme=args.primary_theme,
            project_summary=args.summary,
            glossary_terms_json=args.glossary
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if res.get("status") == "scaffolded" else 1

    if args.doctor:
        code, res = run_architect_doctor(root)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return code

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
