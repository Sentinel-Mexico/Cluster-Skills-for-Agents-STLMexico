#!/usr/bin/env bash
# ==============================================================================
# Sentinel Mexico · Agent Skills Validation Engine
# Standard: agentskills.io
# ==============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

echo "Scanning repository ($REPO_ROOT) for SKILL.md specifications..."

REPO_ROOT="$REPO_ROOT" python3 - <<'PYCHECK'
import json
import os
import re
import sys

repo_root = os.environ["REPO_ROOT"]
targets = []

for base_dir in ("skills", "templates"):
    abs_base = os.path.join(repo_root, base_dir)
    if not os.path.isdir(abs_base):
        continue
    for entry in sorted(os.listdir(abs_base)):
        skill_md = os.path.join(abs_base, entry, "SKILL.md")
        if os.path.isfile(skill_md):
            targets.append(skill_md)

if not targets:
    print("Warning: No SKILL.md files found.")
    sys.exit(0)

has_error = False
discovered_skills = set()

for target in targets:
    rel_path = os.path.relpath(target, repo_root)
    skill_dir = os.path.dirname(target)
    dir_name = os.path.basename(skill_dir)
    parent_bucket = os.path.basename(os.path.dirname(skill_dir))

    with open(target, "r", encoding="utf-8") as fh:
        lines = fh.readlines()
        content = "".join(lines)

    print(f"\n[Auditing] {rel_path} ({len(lines)} lines)")

    # 1. Line count ceiling check (<500 lines)
    if len(lines) >= 500:
        print(f"  ERROR: {rel_path} must be <500 lines ({len(lines)} lines).")
        has_error = True
    else:
        print(f"  OK: Line count constraint passed ({len(lines)}/500 lines)")

    # 2. YAML Frontmatter check
    if not content.startswith("---"):
        print(f"  ERROR: {rel_path} does not start with YAML frontmatter delimiter '---'.")
        has_error = True
        continue

    parts = content.split("---", 2)
    if len(parts) < 3:
        print(f"  ERROR: {rel_path} has malformed frontmatter (closing delimiter missing).")
        has_error = True
        continue

    fm_raw = parts[1]

    name_match = re.search(r"^name:\s*(.+)$", fm_raw, re.MULTILINE)
    if not name_match:
        print(f"  ERROR: {rel_path} is missing required 'name' field.")
        has_error = True
    else:
        skill_name = name_match.group(1).strip().strip("'\"")
        if not re.match(r"^[a-z0-9-]+$", skill_name):
            print(f"  ERROR: Name '{skill_name}' must be kebab-case (^[a-z0-9-]+$).")
            has_error = True
        elif dir_name != "skill-template" and skill_name != dir_name:
            print(f"  ERROR: Skill name '{skill_name}' does not match directory '{dir_name}'.")
            has_error = True
        else:
            print(f"  OK: Name valid: '{skill_name}'")
            if parent_bucket == "skills":
                discovered_skills.add(skill_name)

    desc_match = re.search(r"^description:\s*(.+)$", fm_raw, re.MULTILINE)
    if not desc_match:
        print(f"  ERROR: {rel_path} is missing required 'description' field.")
        has_error = True
    else:
        desc = desc_match.group(1).strip().strip("'\"")
        if len(desc) < 1 or len(desc) > 1024:
            print(f"  ERROR: Description length ({len(desc)}) violates [1, 1024] char limits.")
            has_error = True
        else:
            print(f"  OK: Description valid ({len(desc)} characters)")

    lic_match = re.search(r"^license:\s*(.+)$", fm_raw, re.MULTILINE)
    if not lic_match or lic_match.group(1).strip().strip("'\"") != "MIT":
        print(f"  ERROR: {rel_path} must declare 'license: MIT'.")
        has_error = True
    else:
        print("  OK: License MIT verified")

    if "Sentinel Mexico" not in fm_raw and "Sentinel México" not in fm_raw:
        print(f"  ERROR: {rel_path} must cite 'Sentinel Mexico' in author metadata.")
        has_error = True
    else:
        print("  OK: Author metadata verified")

    # 3. Single-level depth check inside references/, scripts/, assets/
    for sub in ("references", "scripts", "assets"):
        sub_path = os.path.join(skill_dir, sub)
        if os.path.isdir(sub_path):
            nested = [
                d for d in os.listdir(sub_path)
                if os.path.isdir(os.path.join(sub_path, d)) and d != "__pycache__"
            ]
            if nested:
                print(f"  ERROR: {rel_path} has nested directories inside {sub}/: {nested}")
                has_error = True
            else:
                print(f"  OK: {sub}/ is single-level depth")

# 4. Catalog synchronization check
catalog_path = os.path.join(repo_root, "catalog.json")
schema_path = os.path.join(repo_root, "catalog.schema.json")
if os.path.isfile(catalog_path):
    with open(catalog_path, "r", encoding="utf-8") as fh:
        catalog = json.load(fh)
    if os.path.isfile(schema_path):
        with open(schema_path, "r", encoding="utf-8") as fh:
            schema = json.load(fh)
        try:
            import jsonschema
            jsonschema.validate(instance=catalog, schema=schema)
            print("\n[Catalog] catalog.json validated against catalog.schema.json")
        except ImportError:
            print("\n[Catalog] jsonschema not installed; skipping formal schema validation")
        except Exception as exc:
            print(f"\n  ERROR: catalog.json failed schema validation: {exc}")
            has_error = True

    cat_ids = {item.get("id") for item in catalog.get("skills", [])}
    missing = sorted(discovered_skills - cat_ids)
    if missing:
        print(f"  ERROR: Skills present in skills/ missing from catalog.json: {missing}")
        has_error = True
    else:
        print(f"  OK: All skills in skills/ registered in catalog.json ({sorted(discovered_skills)})")

if has_error:
    sys.exit(1)

print("\nAll SKILL.md files and catalog entries successfully validated against agentskills.io standard.")
PYCHECK
