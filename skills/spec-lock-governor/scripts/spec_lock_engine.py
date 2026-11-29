#!/usr/bin/env python3
"""
Spec Lock Governor — Deterministic Feature-Freeze, AST Contract Invariant Locker & Control-Plane Shield
For Sentinel Mexico - Cluster-Skills-for-Agents-STLMexico (v1.0.0)

Prevents context amnesia and silent regressions during multi-turn vibecoding sessions.
Zero external dependencies (Python 3.10+ standard library only).
"""

import argparse
import ast
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

# Sensitive agent harness and control-plane files protected by --shield-control-plane
CONTROL_PLANE_CANDIDATES: Tuple[str, ...] = (
    "AGENTS.md",
    "CLAUDE.md",
    ".cursorrules",
    ".windsurfrules",
    ".github/copilot-instructions.md",
    "catalog.schema.json",
    "scripts/validate-skills.sh",
)

# Polyglot extractors for non-Python files (TypeScript/JavaScript/Go/Rust/Shell)
TS_JS_EXPORT_FUNC_RE = re.compile(
    r"\bexport\s+(?:default\s+)?(?:async\s+)?function\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)",
    re.MULTILINE
)
TS_JS_EXPORT_CLASS_OR_TYPE_RE = re.compile(
    r"\bexport\s+(?:default\s+)?(?:abstract\s+)?(class|interface|type|enum|const)\s+([A-Za-z_][A-Za-z0-9_]*)\b",
    re.MULTILINE
)
GO_PUBLIC_FUNC_RE = re.compile(
    r"^\s*func\s+(?:\([^)]+\)\s*)?([A-Z][A-Za-z0-9_]*)\s*\(([^)]*)\)",
    re.MULTILINE
)
RUST_PUB_ITEM_RE = re.compile(
    r"\bpub\s+(?:async\s+)?(fn|struct|enum|trait)\s+([A-Za-z_][A-Za-z0-9_]*)",
    re.MULTILINE
)
SHELL_FUNC_RE = re.compile(
    r"^\s*(?:function\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\(\s*\)\s*\{",
    re.MULTILINE
)

# HTTP Route & CLI Flag extractors across languages
HTTP_ROUTE_PATTERNS: List[re.Pattern] = [
    # Python FastAPI / Flask / Litestar: @app.get("/users") or @router.post("/items")
    re.compile(r"""@(?:app|router|api|bp)\.(get|post|put|delete|patch|route)\s*\(\s*['"]([^'"]+)['"]""", re.IGNORECASE),
    # Express / Hono / Fastify: app.get('/users', ...) or router.post('/items', ...)
    re.compile(r"""\b(?:app|router|server)\.(get|post|put|delete|patch)\s*\(\s*['"]([^'"]+)['"]""", re.IGNORECASE),
    # Next.js App Router: export async function GET(
    re.compile(r"""\bexport\s+(?:async\s+)?function\s+(GET|POST|PUT|DELETE|PATCH|HEAD|OPTIONS)\s*\("""),
]

CLI_FLAG_RE = re.compile(r"""add_argument\s*\(\s*['"](--[A-Za-z0-9_\-]+)['"]""")


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def compute_sha256(fpath: Path) -> str:
    try:
        return hashlib.sha256(fpath.read_bytes()).hexdigest()
    except Exception:
        return ""


def load_spec_ledger(root: Path) -> Dict[str, Any]:
    ledger_path = root / ".agent" / "spec-locks.json"
    default_ledger: Dict[str, Any] = {
        "schema_version": "1.0.0",
        "repository": root.name,
        "spec_lock_gate": "PASSED",
        "last_verified_at": None,
        "control_plane_shield": {
            "enabled": False,
            "files": {}
        },
        "feature_locks": {},
        "history": []
    }
    if not ledger_path.exists():
        return default_ledger
    try:
        loaded = json.loads(ledger_path.read_text(encoding="utf-8"))
        default_ledger.update(loaded)
        return default_ledger
    except Exception:
        return default_ledger


def save_spec_ledger(root: Path, ledger: Dict[str, Any]) -> Path:
    agent_dir = root / ".agent"
    agent_dir.mkdir(parents=True, exist_ok=True)
    ledger_path = agent_dir / "spec-locks.json"
    ledger["history"] = ledger.get("history", [])[-30:]
    ledger_path.write_text(json.dumps(ledger, indent=2), encoding="utf-8")
    return ledger_path


def extract_python_ast_contract(content: str, rel_path: str) -> Dict[str, Any]:
    """
    Extracts public functions, classes, public methods, required arguments, and minimum arity
    from a Python source file using the standard library `ast` module.
    """
    functions: Dict[str, Any] = {}
    classes: Dict[str, Any] = {}

    try:
        tree = ast.parse(content, filename=rel_path)
    except SyntaxError:
        return {"functions": functions, "classes": classes, "ast_valid": False}

    def inspect_fn(fn_node: ast.AST) -> Dict[str, Any]:
        assert isinstance(fn_node, (ast.FunctionDef, ast.AsyncFunctionDef))
        all_pos = [a.arg for a in fn_node.args.posonlyargs] + [a.arg for a in fn_node.args.args]
        if all_pos and all_pos[0] in {"self", "cls"}:
            all_pos = all_pos[1:]
        defaults_count = len(fn_node.args.defaults)
        required_pos = all_pos[: len(all_pos) - defaults_count] if defaults_count <= len(all_pos) else []
        kwonly_req = [
            a.arg for a, d in zip(fn_node.args.kwonlyargs, fn_node.args.kw_defaults)
            if d is None
        ]
        return {
            "params": all_pos,
            "required_params": required_pos,
            "required_kwonly": kwonly_req,
            "has_vararg": fn_node.args.vararg is not None,
            "has_kwarg": fn_node.args.kwarg is not None,
            "is_async": isinstance(fn_node, ast.AsyncFunctionDef),
            "lineno": fn_node.lineno
        }

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if not node.name.startswith("_"):
                functions[node.name] = inspect_fn(node)
        elif isinstance(node, ast.ClassDef):
            if not node.name.startswith("_"):
                methods: Dict[str, Any] = {}
                for item in node.body:
                    if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        if not item.name.startswith("_") or item.name == "__init__":
                            methods[item.name] = inspect_fn(item)
                classes[node.name] = {
                    "methods": methods,
                    "lineno": node.lineno
                }

    return {"functions": functions, "classes": classes, "ast_valid": True}


def extract_polyglot_contract(content: str, rel_path: str) -> Dict[str, Any]:
    """
    Extracts public structural contracts (functions, classes, HTTP routes, CLI flags, JSON top-level keys)
    across Python, TypeScript/JavaScript, Go, Rust, Shell, and JSON files.
    """
    ext = Path(rel_path).suffix.lower()
    contract: Dict[str, Any] = {
        "language": ext.lstrip(".") or "text",
        "functions": {},
        "classes": {},
        "exports": [],
        "http_routes": [],
        "cli_flags": [],
        "json_keys": []
    }

    if ext == ".py":
        py_data = extract_python_ast_contract(content, rel_path)
        contract["functions"] = py_data["functions"]
        contract["classes"] = py_data["classes"]

    elif ext in {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"}:
        for m in TS_JS_EXPORT_FUNC_RE.finditer(content):
            fn_name = m.group(1)
            raw_params = [p.strip() for p in m.group(2).split(",") if p.strip()]
            all_params: List[str] = []
            req_params: List[str] = []
            for p in raw_params:
                clean_p = p.split(":")[0].strip()
                is_optional = ("?" in p.split(":")[0]) or ("=" in p) or clean_p.startswith("...")
                clean_name = clean_p.lstrip(".").rstrip("?").split("=")[0].strip()
                if clean_name:
                    all_params.append(clean_name)
                    if not is_optional:
                        req_params.append(clean_name)
            contract["functions"][fn_name] = {
                "params": all_params,
                "required_params": req_params,
                "has_vararg": any(p.strip().startswith("...") for p in raw_params)
            }
        for m in TS_JS_EXPORT_CLASS_OR_TYPE_RE.finditer(content):
            kind, sym_name = m.group(1), m.group(2)
            contract["exports"].append(f"{kind}:{sym_name}")

    elif ext == ".go":
        for m in GO_PUBLIC_FUNC_RE.finditer(content):
            fn_name = m.group(1)
            raw_params = [p.strip() for p in m.group(2).split(",") if p.strip()]
            contract["functions"][fn_name] = {
                "params": raw_params,
                "required_params": raw_params,
                "has_vararg": "..." in m.group(2)
            }

    elif ext == ".rs":
        for m in RUST_PUB_ITEM_RE.finditer(content):
            kind, sym_name = m.group(1), m.group(2)
            contract["exports"].append(f"pub_{kind}:{sym_name}")

    elif ext == ".sh":
        for m in SHELL_FUNC_RE.finditer(content):
            fn_name = m.group(1)
            if not fn_name.startswith("_"):
                contract["functions"][fn_name] = {"params": [], "required_params": [], "has_vararg": True}

    elif ext == ".json":
        try:
            parsed = json.loads(content)
            if isinstance(parsed, dict):
                contract["json_keys"] = sorted(parsed.keys())
        except Exception:
            pass

    # Extract HTTP routes & CLI flags across all code files
    routes: Set[str] = set()
    for pattern in HTTP_ROUTE_PATTERNS:
        for m in pattern.finditer(content):
            if len(m.groups()) == 2:
                routes.add(f"{m.group(1).upper()} {m.group(2)}")
            elif len(m.groups()) == 1:
                routes.add(f"{m.group(1).upper()} [AppRouter:{rel_path}]")
    contract["http_routes"] = sorted(routes)

    flags: Set[str] = {m.group(1) for m in CLI_FLAG_RE.finditer(content)}
    contract["cli_flags"] = sorted(flags)

    return contract


def verify_signature_compatibility(
    rel_path: str,
    symbol_label: str,
    locked_fn: Dict[str, Any],
    current_fn: Dict[str, Any]
) -> List[Dict[str, Any]]:
    """
    Verifies backward compatibility of a locked function or method signature:
    - All previously required positional parameters must still be accepted.
    - New parameters added to the function are allowed ONLY if they have default values (not required),
      preventing callers in other files from breaking with TypeError.
    - Required keyword-only parameters cannot disappear or expand without defaults.
    """
    violations: List[Dict[str, Any]] = []
    locked_req = locked_fn.get("required_params", [])
    curr_req = current_fn.get("required_params", [])
    curr_all = current_fn.get("params", [])

    # 1. Check if the function now demands MORE required positional arguments than before
    if len(curr_req) > len(locked_req):
        added_req = [p for p in curr_req if p not in locked_req]
        violations.append({
            "error_code": "SIGNATURE_BROKEN",
            "severity": "HIGH",
            "file": rel_path,
            "symbol": symbol_label,
            "detail": (
                f"Locked function `{symbol_label}` increased required positional arguments from "
                f"{len(locked_req)} ({locked_req}) to {len(curr_req)} ({curr_req}). "
                f"New required params {added_req} will break existing callers."
            ),
            "remediation": f"Give new parameter(s) {added_req} a safe default value so existing callers remain valid."
        })

    # 2. Check if previously accepted parameters were removed when *args is not enabled
    if not current_fn.get("has_vararg", False):
        removed_params = [p for p in locked_req if p not in curr_all]
        if removed_params:
            violations.append({
                "error_code": "SIGNATURE_BROKEN",
                "severity": "HIGH",
                "file": rel_path,
                "symbol": symbol_label,
                "detail": (
                    f"Locked function `{symbol_label}` removed or renamed required parameter(s) "
                    f"{removed_params} (expected: {locked_req}, found: {curr_all})."
                ),
                "remediation": f"Restore parameter name(s) {removed_params} in `{symbol_label}`."
            })

    # 3. Check required keyword-only parameters
    locked_kw_req = set(locked_fn.get("required_kwonly", []))
    curr_kw_req = set(current_fn.get("required_kwonly", []))
    new_mandatory_kw = sorted(curr_kw_req - locked_kw_req)
    if new_mandatory_kw:
        violations.append({
            "error_code": "SIGNATURE_BROKEN",
            "severity": "HIGH",
            "file": rel_path,
            "symbol": symbol_label,
            "detail": f"Locked function `{symbol_label}` added mandatory keyword-only argument(s) {new_mandatory_kw}.",
            "remediation": "Provide default values for new keyword-only arguments."
        })

    return violations


def compare_file_contracts(
    rel_path: str,
    locked_contract: Dict[str, Any],
    current_contract: Dict[str, Any]
) -> List[Dict[str, Any]]:
    violations: List[Dict[str, Any]] = []

    # 1. Public Functions
    for fn_name, locked_fn in locked_contract.get("functions", {}).items():
        curr_fn = current_contract.get("functions", {}).get(fn_name)
        if not curr_fn:
            violations.append({
                "error_code": "SYMBOL_DELETED",
                "severity": "HIGH",
                "file": rel_path,
                "symbol": fn_name,
                "detail": f"Locked public function `{fn_name}()` was deleted or made private.",
                "remediation": f"Restore public function `{fn_name}()` in `{rel_path}`."
            })
        else:
            violations.extend(verify_signature_compatibility(rel_path, fn_name, locked_fn, curr_fn))

    # 2. Public Classes & Methods
    for cls_name, locked_cls in locked_contract.get("classes", {}).items():
        curr_cls = current_contract.get("classes", {}).get(cls_name)
        if not curr_cls:
            violations.append({
                "error_code": "SYMBOL_DELETED",
                "severity": "HIGH",
                "file": rel_path,
                "symbol": cls_name,
                "detail": f"Locked public class `{cls_name}` was deleted from `{rel_path}`.",
                "remediation": f"Restore class `{cls_name}` and its public methods."
            })
        else:
            for m_name, locked_m in locked_cls.get("methods", {}).items():
                curr_m = curr_cls.get("methods", {}).get(m_name)
                if not curr_m:
                    violations.append({
                        "error_code": "SYMBOL_DELETED",
                        "severity": "HIGH",
                        "file": rel_path,
                        "symbol": f"{cls_name}.{m_name}",
                        "detail": f"Locked public method `{cls_name}.{m_name}()` was deleted.",
                        "remediation": f"Restore method `{m_name}()` on class `{cls_name}`."
                    })
                else:
                    violations.extend(
                        verify_signature_compatibility(rel_path, f"{cls_name}.{m_name}", locked_m, curr_m)
                    )

    # 3. Exported Types / Symbols (TS/JS/Rust)
    locked_exports = set(locked_contract.get("exports", []))
    curr_exports = set(current_contract.get("exports", []))
    missing_exports = sorted(locked_exports - curr_exports)
    for exp_item in missing_exports:
        violations.append({
            "error_code": "SYMBOL_DELETED",
            "severity": "HIGH",
            "file": rel_path,
            "symbol": exp_item,
            "detail": f"Locked exported symbol `{exp_item}` was removed from `{rel_path}`.",
            "remediation": f"Restore export `{exp_item}`."
        })

    # 4. HTTP Routes
    locked_routes = set(locked_contract.get("http_routes", []))
    curr_routes = set(current_contract.get("http_routes", []))
    missing_routes = sorted(locked_routes - curr_routes)
    for route in missing_routes:
        violations.append({
            "error_code": "ROUTE_OR_FLAG_REMOVED",
            "severity": "HIGH",
            "file": rel_path,
            "symbol": route,
            "detail": f"Locked HTTP endpoint `{route}` was removed or changed in `{rel_path}`.",
            "remediation": f"Restore route `{route}` to preserve API backward compatibility."
        })

    # 5. CLI Flags
    locked_flags = set(locked_contract.get("cli_flags", []))
    curr_flags = set(current_contract.get("cli_flags", []))
    missing_flags = sorted(locked_flags - curr_flags)
    for flag in missing_flags:
        violations.append({
            "error_code": "ROUTE_OR_FLAG_REMOVED",
            "severity": "HIGH",
            "file": rel_path,
            "symbol": flag,
            "detail": f"Locked CLI flag `{flag}` was removed from `{rel_path}`.",
            "remediation": f"Restore argument `{flag}` in the CLI parser."
        })

    # 6. Top-level JSON Schema/Config Keys
    locked_jkeys = set(locked_contract.get("json_keys", []))
    curr_jkeys = set(current_contract.get("json_keys", []))
    missing_jkeys = sorted(locked_jkeys - curr_jkeys)
    for jkey in missing_jkeys:
        violations.append({
            "error_code": "SYMBOL_DELETED",
            "severity": "HIGH",
            "file": rel_path,
            "symbol": f"json_key:{jkey}",
            "detail": f"Locked top-level JSON key `\"{jkey}\"` was removed from `{rel_path}`.",
            "remediation": f"Restore top-level key `\"{jkey}\"` in `{rel_path}`."
        })

    return violations


def lock_feature_contract(
    root: Path,
    feature_id: str,
    rel_files: List[str],
    mode: str,
    must_contain: Optional[List[str]] = None,
    must_not_contain: Optional[List[str]] = None,
    notes: Optional[str] = None
) -> Dict[str, Any]:
    ledger = load_spec_ledger(root)
    clean_id = re.sub(r"[^a-zA-Z0-9_\-]", "-", feature_id.strip())
    locked_files_data: Dict[str, Any] = {}

    for raw_f in rel_files:
        p = (root / raw_f).resolve()
        if not p.exists() or not p.is_file():
            return {"status": "error", "detail": f"Cannot lock non-existent file: {raw_f}"}
        rel = p.relative_to(root).as_posix()
        content = p.read_text(encoding="utf-8", errors="replace")
        contract = extract_polyglot_contract(content, rel)
        locked_files_data[rel] = {
            "sha256": compute_sha256(p),
            "contract": contract,
            "must_contain": must_contain or [],
            "must_not_contain": must_not_contain or []
        }

    now_iso = utc_now_iso()
    feature_record = {
        "feature_id": clean_id,
        "mode": mode,
        "notes": notes or f"Locked {len(locked_files_data)} file(s) in {mode} mode.",
        "locked_at": now_iso,
        "files": locked_files_data
    }
    ledger.setdefault("feature_locks", {})[clean_id] = feature_record
    ledger.setdefault("history", []).append({
        "timestamp": now_iso,
        "event": "LOCK_CREATED",
        "feature_id": clean_id,
        "mode": mode,
        "files": sorted(locked_files_data.keys())
    })
    save_spec_ledger(root, ledger)
    return {
        "status": "feature_locked",
        "feature_id": clean_id,
        "mode": mode,
        "files_locked": sorted(locked_files_data.keys())
    }


def enable_control_plane_shield(root: Path) -> Dict[str, Any]:
    """Automatically locks agent configuration and governance files present in the workspace."""
    ledger = load_spec_ledger(root)
    shield_files: Dict[str, Any] = {}

    for candidate in CONTROL_PLANE_CANDIDATES:
        fpath = root / candidate
        if fpath.exists() and fpath.is_file():
            shield_files[candidate] = {
                "sha256": compute_sha256(fpath),
                "shielded_at": utc_now_iso()
            }

    ledger["control_plane_shield"] = {
        "enabled": True,
        "files": shield_files
    }
    ledger.setdefault("history", []).append({
        "timestamp": utc_now_iso(),
        "event": "CONTROL_PLANE_SHIELD_ENABLED",
        "shielded_files": sorted(shield_files.keys())
    })
    save_spec_ledger(root, ledger)
    return {
        "status": "control_plane_shielded",
        "shielded_files": sorted(shield_files.keys())
    }


def verify_all_locks(root: Path) -> Tuple[Dict[str, Any], int]:
    ledger = load_spec_ledger(root)
    violations: List[Dict[str, Any]] = []

    # 1. Verify Control-Plane Shield
    cp_shield = ledger.get("control_plane_shield", {})
    if cp_shield.get("enabled"):
        for rel_path, meta in cp_shield.get("files", {}).items():
            fpath = root / rel_path
            if not fpath.exists():
                violations.append({
                    "error_code": "CONTROL_PLANE_TAMPERED",
                    "severity": "CRITICAL",
                    "feature_id": "CONTROL_PLANE_SHIELD",
                    "file": rel_path,
                    "detail": f"Protected control-plane file `{rel_path}` was deleted.",
                    "remediation": f"Restore `{rel_path}` via `git checkout -- {rel_path}`."
                })
            else:
                curr_hash = compute_sha256(fpath)
                if curr_hash != meta.get("sha256"):
                    violations.append({
                        "error_code": "CONTROL_PLANE_TAMPERED",
                        "severity": "CRITICAL",
                        "feature_id": "CONTROL_PLANE_SHIELD",
                        "file": rel_path,
                        "detail": (
                            f"Protected control-plane file `{rel_path}` was modified without human unlock "
                            f"(expected SHA-256 {meta.get('sha256', '')[:10]}..., found {curr_hash[:10]}...)."
                        ),
                        "remediation": (
                            f"Revert unauthorized changes to `{rel_path}`, or if the user explicitly requested "
                            "updating this governance file, re-run `--shield-control-plane` after approval."
                        )
                    })

    # 2. Verify Feature Locks (strict & interface)
    for feat_id, feat_data in ledger.get("feature_locks", {}).items():
        mode = feat_data.get("mode", "interface")
        for rel_path, fmeta in feat_data.get("files", {}).items():
            fpath = root / rel_path
            if not fpath.exists():
                violations.append({
                    "error_code": "LOCKED_FILE_DELETED",
                    "severity": "CRITICAL",
                    "feature_id": feat_id,
                    "file": rel_path,
                    "detail": f"File `{rel_path}` locked under feature `{feat_id}` ({mode}) was deleted.",
                    "remediation": f"Restore `{rel_path}` immediately."
                })
                continue

            curr_hash = compute_sha256(fpath)
            locked_hash = fmeta.get("sha256")

            if mode == "strict":
                if curr_hash != locked_hash:
                    violations.append({
                        "error_code": "STRICT_HASH_MISMATCH",
                        "severity": "CRITICAL",
                        "feature_id": feat_id,
                        "file": rel_path,
                        "detail": (
                            f"Strict-locked file `{rel_path}` (feature `{feat_id}`) was modified "
                            f"(expected {str(locked_hash)[:10]}..., got {curr_hash[:10]}...)."
                        ),
                        "remediation": f"Revert `{rel_path}` or obtain human approval before `--refresh-lock {feat_id}`."
                    })
                continue

            # Interface mode: check custom regex invariants and structural AST/polyglot contract
            content = fpath.read_text(encoding="utf-8", errors="replace")

            for pattern_str in fmeta.get("must_contain", []):
                if not re.search(pattern_str, content, re.MULTILINE):
                    violations.append({
                        "error_code": "INVARIANT_VIOLATED",
                        "severity": "HIGH",
                        "feature_id": feat_id,
                        "file": rel_path,
                        "detail": f"Required invariant pattern `{pattern_str}` is missing from `{rel_path}`.",
                        "remediation": f"Restore pattern `{pattern_str}` in `{rel_path}`."
                    })

            for pattern_str in fmeta.get("must_not_contain", []):
                if re.search(pattern_str, content, re.MULTILINE):
                    violations.append({
                        "error_code": "INVARIANT_VIOLATED",
                        "severity": "HIGH",
                        "feature_id": feat_id,
                        "file": rel_path,
                        "detail": f"Prohibited pattern `{pattern_str}` was introduced into `{rel_path}`.",
                        "remediation": f"Remove prohibited pattern `{pattern_str}` from `{rel_path}`."
                    })

            if curr_hash != locked_hash:
                curr_contract = extract_polyglot_contract(content, rel_path)
                locked_contract = fmeta.get("contract", {})
                contract_errs = compare_file_contracts(rel_path, locked_contract, curr_contract)
                for err in contract_errs:
                    err["feature_id"] = feat_id
                    violations.append(err)

    now_iso = utc_now_iso()
    gate = "PASSED" if not violations else "BLOCKED_CONTRACT_REGRESSION"
    ledger["spec_lock_gate"] = gate
    ledger["last_verified_at"] = now_iso
    ledger.setdefault("history", []).append({
        "timestamp": now_iso,
        "event": f"VERIFY_{gate}",
        "violations_count": len(violations)
    })
    save_spec_ledger(root, ledger)

    return {
        "spec_lock_gate": gate,
        "verified_at": now_iso,
        "active_feature_locks": len(ledger.get("feature_locks", {})),
        "control_plane_shield_enabled": bool(cp_shield.get("enabled")),
        "violations_count": len(violations),
        "violations": violations
    }, (0 if not violations else 1)


def run_pre_flight_check(root: Path, target_files: List[str]) -> Dict[str, Any]:
    """
    Advises the agent before editing files which contracts, symbols, routes, or control-plane shields
    apply to the target files and their 1-hop inbound dependents in `.agent/topology-index.json`.
    """
    ledger = load_spec_ledger(root)
    topo_path = root / ".agent" / "topology-index.json"
    topo_nodes: Dict[str, Any] = {}
    if topo_path.exists():
        try:
            topo_nodes = json.loads(topo_path.read_text(encoding="utf-8")).get("nodes", {})
        except Exception:
            topo_nodes = {}

    normalized_targets: List[str] = []
    for raw_f in target_files:
        p = (root / raw_f).resolve()
        try:
            normalized_targets.append(p.relative_to(root).as_posix())
        except ValueError:
            normalized_targets.append(raw_f)

    advisories: List[Dict[str, Any]] = []
    cp_files = ledger.get("control_plane_shield", {}).get("files", {}) if ledger.get("control_plane_shield", {}).get("enabled") else {}

    for rel in normalized_targets:
        if rel in cp_files:
            advisories.append({
                "file": rel,
                "lock_type": "CONTROL_PLANE_SHIELD",
                "policy": "STRICT_NO_EDIT",
                "warning": f"`{rel}` is a shielded control-plane governance file. Direct edits will trip CONTROL_PLANE_TAMPERED."
            })

        for feat_id, feat_data in ledger.get("feature_locks", {}).items():
            if rel in feat_data.get("files", {}):
                fmeta = feat_data["files"][rel]
                contract = fmeta.get("contract", {})
                advisories.append({
                    "file": rel,
                    "feature_id": feat_id,
                    "lock_type": feat_data.get("mode", "interface"),
                    "protected_functions": sorted(contract.get("functions", {}).keys()),
                    "protected_classes": sorted(contract.get("classes", {}).keys()),
                    "protected_http_routes": contract.get("http_routes", []),
                    "protected_cli_flags": contract.get("cli_flags", []),
                    "must_contain": fmeta.get("must_contain", []),
                    "must_not_contain": fmeta.get("must_not_contain", [])
                })

        # Check if 1-hop inbound dependents from topology-index.json are locked
        node = topo_nodes.get(rel, {})
        for in_edge in node.get("inbound", []):
            dep_file = in_edge.get("source")
            for feat_id, feat_data in ledger.get("feature_locks", {}).items():
                if dep_file in feat_data.get("files", {}):
                    advisories.append({
                        "file": rel,
                        "impacted_locked_dependent": dep_file,
                        "feature_id": feat_id,
                        "lock_type": "BLAST_RADIUS_DEPENDENT",
                        "warning": f"Locked file `{dep_file}` (feature `{feat_id}`) imports `{rel}`. Do not break exported symbols consumed by `{dep_file}`."
                    })

    return {
        "status": "pre_flight_complete",
        "target_files": normalized_targets,
        "constraints_found": len(advisories),
        "advisories": advisories
    }


def unlock_feature(root: Path, feature_id: str, reason: str) -> Dict[str, Any]:
    ledger = load_spec_ledger(root)
    locks = ledger.get("feature_locks", {})
    if feature_id not in locks:
        return {"status": "error", "detail": f"Feature lock '{feature_id}' not found in .agent/spec-locks.json"}
    del locks[feature_id]
    ledger.setdefault("history", []).append({
        "timestamp": utc_now_iso(),
        "event": "LOCK_REMOVED",
        "feature_id": feature_id,
        "reason": reason
    })
    save_spec_ledger(root, ledger)
    return {"status": "unlocked", "feature_id": feature_id, "reason": reason}


def refresh_feature_lock(root: Path, feature_id: str, reason: str) -> Dict[str, Any]:
    ledger = load_spec_ledger(root)
    locks = ledger.get("feature_locks", {})
    if feature_id not in locks:
        return {"status": "error", "detail": f"Feature lock '{feature_id}' not found in .agent/spec-locks.json"}

    feat = locks[feature_id]
    files_list = list(feat.get("files", {}).keys())
    first_meta = next(iter(feat.get("files", {}).values()), {})
    res = lock_feature_contract(
        root=root,
        feature_id=feature_id,
        rel_files=files_list,
        mode=feat.get("mode", "interface"),
        must_contain=first_meta.get("must_contain", []),
        must_not_contain=first_meta.get("must_not_contain", []),
        notes=f"Refreshed at {utc_now_iso()}: {reason}"
    )
    res["refresh_reason"] = reason
    return res


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Spec Lock Governor — Feature-Freeze, AST Contract Invariant Locker & Control-Plane Shield"
    )
    parser.add_argument("--root", type=str, default=".", help="Project root directory")
    parser.add_argument("--status", action="store_true", help="Display current spec lock status and active feature locks")
    parser.add_argument("--shield-control-plane", action="store_true", help="Auto-lock agent control-plane and schema files")
    parser.add_argument("--lock", action="store_true", help="Lock a feature's files and contracts in .agent/spec-locks.json")
    parser.add_argument("--feature", type=str, help="Feature identifier for --lock (e.g. 'auth-flow')")
    parser.add_argument("--mode", choices=["interface", "strict"], default="interface", help="Lock mode: 'interface' (AST/routes) or 'strict' (SHA-256)")
    parser.add_argument("--files", nargs="*", help="Relative file paths for --lock or --pre-flight")
    parser.add_argument("--must-contain", nargs="*", help="Regex patterns that locked files must always contain")
    parser.add_argument("--must-not-contain", nargs="*", help="Regex patterns that locked files must never contain")
    parser.add_argument("--notes", type=str, help="Optional architectural notes for the feature lock")
    parser.add_argument("--pre-flight", nargs="*", metavar="FILE", help="Check active lock constraints before editing files")
    parser.add_argument("--verify", action="store_true", help="Verify working tree against all active locks in .agent/spec-locks.json")
    parser.add_argument("--refresh-lock", type=str, metavar="FEATURE_ID", help="Re-baseline an existing lock after human-approved evolution")
    parser.add_argument("--unlock", type=str, metavar="FEATURE_ID", help="Remove a feature lock after explicit human approval")
    parser.add_argument("--reason", type=str, default="Human-approved contract evolution", help="Mandatory reason for --unlock or --refresh-lock")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not root.exists():
        print(json.dumps({"error": f"Root directory not found: {root}"}), file=sys.stderr)
        return 1

    if args.status:
        ledger = load_spec_ledger(root)
        summary_locks = {
            fid: {
                "mode": fdata.get("mode"),
                "locked_at": fdata.get("locked_at"),
                "files": list(fdata.get("files", {}).keys())
            }
            for fid, fdata in ledger.get("feature_locks", {}).items()
        }
        print(json.dumps({
            "repository": ledger.get("repository"),
            "spec_lock_gate": ledger.get("spec_lock_gate"),
            "last_verified_at": ledger.get("last_verified_at"),
            "control_plane_shield": ledger.get("control_plane_shield"),
            "active_feature_locks_count": len(summary_locks),
            "feature_locks": summary_locks
        }, indent=2))
        return 0

    if args.shield_control_plane:
        print(json.dumps(enable_control_plane_shield(root), indent=2))
        return 0

    if args.lock:
        if not args.feature or not args.files:
            print(json.dumps({"error": "--lock requires both --feature <id> and --files <path1> [path2...]"}), file=sys.stderr)
            return 1
        res = lock_feature_contract(
            root=root,
            feature_id=args.feature,
            rel_files=args.files,
            mode=args.mode,
            must_contain=args.must_contain,
            must_not_contain=args.must_not_contain,
            notes=args.notes
        )
        print(json.dumps(res, indent=2))
        return 0 if res.get("status") == "feature_locked" else 1

    if args.pre_flight is not None:
        targets = args.pre_flight if args.pre_flight else (args.files or [])
        print(json.dumps(run_pre_flight_check(root, targets), indent=2))
        return 0

    if args.refresh_lock:
        res = refresh_feature_lock(root, args.refresh_lock, args.reason)
        print(json.dumps(res, indent=2))
        return 0 if res.get("status") == "feature_locked" else 1

    if args.unlock:
        res = unlock_feature(root, args.unlock, args.reason)
        print(json.dumps(res, indent=2))
        return 0 if res.get("status") == "unlocked" else 1

    if args.verify:
        payload, code = verify_all_locks(root)
        print(json.dumps(payload, indent=2))
        return code

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
