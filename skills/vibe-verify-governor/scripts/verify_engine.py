#!/usr/bin/env python3
"""
Vibe Verify Governor — Deterministic Verification Gate, Anti-Slop Firewall, Clean Code & Circuit Breaker
For Sentinel Mexico - Cluster-Skills-for-Agents-STLMexico (v1.1.0)

Zero external dependencies (Python 3.10+ standard library only).
"""

import argparse
import ast
import hashlib
import json
import math
import os
import py_compile
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

EXCLUDED_DIRS: Set[str] = {
    ".git", "node_modules", "dist", "build", "out", "coverage", ".next",
    ".turbo", ".nuxt", "__pycache__", ".pytest_cache", ".mypy_cache",
    ".venv", "venv", "env", "target", "vendor", ".agent", ".agents",
    ".claude", ".cursor", ".idea", ".vscode"
}

SUPPORTED_EXTENSIONS: Set[str] = {
    ".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".json", ".sh", ".rs", ".go"
}

ANSI_STRIP_RE = re.compile(r"\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])")

# Dangerous shell patterns blocked from --test-cmd execution
FORBIDDEN_CMD_PATTERNS: List[Tuple[str, re.Pattern]] = [
    ("destructive_rm_root", re.compile(r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f?\s+(/|\.\.|~|\*)")),
    ("disk_format_or_dd", re.compile(r"\b(mkfs|fdisk|dd\s+if=)\b")),
    ("remote_pipe_exec", re.compile(r"\b(curl|wget)\b.*\|\s*(sh|bash|zsh|python)")),
    ("git_hard_wipe", re.compile(r"\bgit\s+(reset\s+--hard|clean\s+-[a-zA-Z]*f|push\s+--force)")),
    ("privilege_escalation", re.compile(r"\b(sudo|su\s+-|chmod\s+777\s+/)\b")),
]

# AI Slop, lazy truncation & leftover debug markers
SLOP_PATTERNS: List[Tuple[str, str, re.Pattern]] = [
    (
        "AI_TRUNCATION_PLACEHOLDER",
        "HIGH",
        re.compile(
            r"(?://|#|--|/\*)\s*\.\.\.\s*(?:rest of (?:the )?(?:code|file|implementation)|existing (?:code|implementation|methods)|remains unchanged|keep existing)",
            re.IGNORECASE,
        ),
    ),
    (
        "UNIMPLEMENTED_STUB",
        "MEDIUM",
        re.compile(
            r"(?://|#)\s*(?:TODO|FIXME)\s*:\s*(?:implement this|fill in|add logic here|placeholder by agent)",
            re.IGNORECASE,
        ),
    ),
    (
        "MERGE_CONFLICT_MARKER",
        "CRITICAL",
        re.compile(r"^(?:<{7}\s|={7}$|>{7}\s)", re.MULTILINE),
    ),
    (
        "LEFTOVER_DEBUGGER",
        "HIGH",
        re.compile(r"^\s*(?:debugger;|breakpoint\(\)|import\s+pdb;\s*pdb\.set_trace\(\))\s*$", re.MULTILINE),
    ),
]

SECRET_ASSIGNMENT_RE = re.compile(
    r"""(?i)\b(api[_-]?key|secret[_-]?key|access[_-]?token|private[_-]?key|client[_-]?secret|password|passwd)\b\s*[:=]\s*['"]([A-Za-z0-9_\-/+=]{16,})['"]"""
)

SAFE_SECRET_PLACEHOLDERS = {
    "your_api_key_here", "replace_with_secret", "changeme", "example_token_12345",
    "xxxx", "todo", "dummy", "mock", "test", "none", "null", "undefined"
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def shannon_entropy(data: str) -> float:
    if not data:
        return 0.0
    freq: Dict[str, int] = {}
    for ch in data:
        freq[ch] = freq.get(ch, 0) + 1
    length = len(data)
    return -sum((count / length) * math.log2(count / length) for count in freq.values())


def load_ledger(root: Path) -> Dict[str, Any]:
    ledger_path = root / ".agent" / "verify-ledger.json"
    default_ledger: Dict[str, Any] = {
        "schema_version": "1.0.0",
        "repository": root.name,
        "circuit_state": "CLOSED",
        "consecutive_failures": 0,
        "same_error_streak": 0,
        "last_error_fingerprint": None,
        "last_verdict": "UNVERIFIED",
        "last_verified_at": None,
        "last_green_git_head": None,
        "active_snapshot": None,
        "snapshots": [],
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


def save_ledger(root: Path, ledger: Dict[str, Any]) -> Path:
    agent_dir = root / ".agent"
    agent_dir.mkdir(parents=True, exist_ok=True)
    ledger_path = agent_dir / "verify-ledger.json"
    ledger["history"] = ledger.get("history", [])[-25:]
    ledger["snapshots"] = ledger.get("snapshots", [])[-15:]
    ledger_path.write_text(json.dumps(ledger, indent=2), encoding="utf-8")
    return ledger_path


def get_git_head(root: Path) -> Optional[str]:
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "--short=12", "HEAD"],
            cwd=str(root),
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=5
        )
        return proc.stdout.strip() if proc.returncode == 0 else None
    except Exception:
        return None


def get_modified_files(root: Path, explicit_files: Optional[List[str]] = None) -> List[str]:
    if explicit_files:
        cleaned = []
        for f in explicit_files:
            p = (root / f).resolve()
            if p.exists() and p.is_file():
                cleaned.append(p.relative_to(root).as_posix())
        return sorted(set(cleaned))

    touched: Set[str] = set()
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain", "-uall"],
            cwd=str(root),
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=10
        )
        if proc.returncode == 0:
            for line in proc.stdout.splitlines():
                if len(line) < 4:
                    continue
                status_code = line[:2]
                raw_path = line[3:].strip()
                if " -> " in raw_path:
                    raw_path = raw_path.split(" -> ", 1)[1].strip()
                raw_path = raw_path.strip('"')
                if "D" in status_code:
                    continue
                fpath = root / raw_path
                if fpath.exists() and fpath.is_file():
                    parts = set(Path(raw_path).parts)
                    if not (parts & EXCLUDED_DIRS):
                        touched.add(Path(raw_path).as_posix())
    except Exception:
        pass

    if not touched:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in sorted(dirnames) if d not in EXCLUDED_DIRS]
            for fname in sorted(filenames):
                fpath = Path(dirpath) / fname
                if fpath.suffix.lower() in SUPPORTED_EXTENSIONS:
                    touched.add(fpath.relative_to(root).as_posix())

    return sorted(touched)


def resolve_blast_radius(root: Path, touched_files: List[str]) -> Tuple[List[str], List[Dict[str, Any]]]:
    """Reads `.agent/topology-index.json` (if available) to include 1-hop inbound dependents."""
    topo_path = root / ".agent" / "topology-index.json"
    dependents: Set[str] = set()
    broken_links: List[Dict[str, Any]] = []

    if not topo_path.exists():
        return [], []

    try:
        topo = json.loads(topo_path.read_text(encoding="utf-8"))
        nodes = topo.get("nodes", {})
        for rel in touched_files:
            node = nodes.get(rel)
            if not node:
                continue
            for in_edge in node.get("inbound", []):
                src = in_edge.get("source")
                if src and src not in touched_files and (root / src).exists():
                    dependents.add(src)
            if node.get("broken_targets"):
                broken_links.append({
                    "file": rel,
                    "type": "BROKEN_INTERNAL_IMPORT",
                    "severity": "HIGH",
                    "detail": f"Unresolved local imports: {', '.join(node['broken_targets'])}"
                })
    except Exception:
        return [], []

    return sorted(dependents), broken_links


def scan_file_for_slop_and_secrets(root: Path, rel_path: str) -> List[Dict[str, Any]]:
    fpath = root / rel_path
    if not fpath.exists() or fpath.stat().st_size > 2 * 1024 * 1024:
        return []
    # Skip scanning skill reference manuals or test fixtures for intentional examples
    if "/references/" in rel_path or rel_path.endswith(".md"):
        return []
    if Path(rel_path).name == "verify_engine.py":
        return []

    content = fpath.read_text(encoding="utf-8", errors="replace")
    findings: List[Dict[str, Any]] = []

    for code, severity, pattern in SLOP_PATTERNS:
        for match in pattern.finditer(content):
            line_num = content[:match.start()].count("\n") + 1
            snippet = match.group(0).strip()[:90]
            findings.append({
                "file": rel_path,
                "line": line_num,
                "type": code,
                "severity": severity,
                "detail": f"Prohibited vibecoding artifact: '{snippet}'"
            })

    for match in SECRET_ASSIGNMENT_RE.finditer(content):
        key_name, secret_val = match.group(1), match.group(2)
        lower_val = secret_val.lower()
        if any(p in lower_val for p in SAFE_SECRET_PLACEHOLDERS):
            continue
        entropy = shannon_entropy(secret_val)
        if entropy >= 3.65:
            line_num = content[:match.start()].count("\n") + 1
            masked = secret_val[:4] + "..." + secret_val[-3:]
            findings.append({
                "file": rel_path,
                "line": line_num,
                "type": "HIGH_ENTROPY_HARDCODED_SECRET",
                "severity": "CRITICAL",
                "detail": f"Potential hardcoded credential in '{key_name}' ({masked}, entropy={entropy:.2f})"
            })

    return findings


def verify_single_file_syntax(root: Path, rel_path: str) -> List[Dict[str, Any]]:
    fpath = root / rel_path
    ext = fpath.suffix.lower()
    errors: List[Dict[str, Any]] = []

    if not fpath.exists():
        return errors

    if ext == ".py":
        source = fpath.read_text(encoding="utf-8", errors="replace")
        try:
            ast.parse(source, filename=rel_path)
            with tempfile.NamedTemporaryFile(suffix=".pyc", delete=True) as tmp_pyc:
                py_compile.compile(str(fpath), cfile=tmp_pyc.name, doraise=True)
        except SyntaxError as exc:
            errors.append({
                "file": rel_path,
                "line": exc.lineno or 1,
                "type": "PYTHON_SYNTAX_ERROR",
                "severity": "CRITICAL",
                "detail": f"{exc.msg} (line {exc.lineno})"
            })
        except py_compile.PyCompileError as exc:
            errors.append({
                "file": rel_path,
                "line": 1,
                "type": "PYTHON_COMPILE_ERROR",
                "severity": "CRITICAL",
                "detail": str(exc.msg)[:160]
            })

    elif ext == ".json":
        source = fpath.read_text(encoding="utf-8", errors="replace")
        try:
            json.loads(source)
        except json.JSONDecodeError as exc:
            errors.append({
                "file": rel_path,
                "line": exc.lineno,
                "type": "JSON_SYNTAX_ERROR",
                "severity": "CRITICAL",
                "detail": f"{exc.msg} at line {exc.lineno}, col {exc.colno}"
            })

    elif ext == ".sh":
        if shutil.which("bash"):
            proc = subprocess.run(
                ["bash", "-n", str(fpath)],
                cwd=str(root),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                timeout=10
            )
            if proc.returncode != 0:
                errors.append({
                    "file": rel_path,
                    "line": 1,
                    "type": "SHELL_SYNTAX_ERROR",
                    "severity": "CRITICAL",
                    "detail": (proc.stdout or "bash -n failed").strip()[:180]
                })

    elif ext in {".js", ".mjs", ".cjs"}:
        if shutil.which("node"):
            proc = subprocess.run(
                ["node", "--check", str(fpath)],
                cwd=str(root),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                timeout=10
            )
            if proc.returncode != 0:
                first_err = "\n".join((proc.stdout or "").strip().splitlines()[:3])
                errors.append({
                    "file": rel_path,
                    "line": 1,
                    "type": "JS_SYNTAX_ERROR",
                    "severity": "CRITICAL",
                    "detail": first_err[:200]
                })

    return errors


def run_project_typecheckers(root: Path, candidate_files: List[str]) -> List[Dict[str, Any]]:
    """Runs project-level typecheckers (e.g. tsc --noEmit, cargo check, go vet) if applicable files were modified."""
    errors: List[Dict[str, Any]] = []
    exts = {Path(f).suffix.lower() for f in candidate_files}

    if (exts & {".ts", ".tsx"}) and (root / "tsconfig.json").exists():
        tsc_bin = root / "node_modules" / ".bin" / "tsc"
        cmd = [str(tsc_bin), "--noEmit", "--pretty", "false"] if tsc_bin.exists() else (
            ["tsc", "--noEmit", "--pretty", "false"] if shutil.which("tsc") else None
        )
        if cmd:
            try:
                proc = subprocess.run(
                    cmd,
                    cwd=str(root),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    timeout=45
                )
                if proc.returncode != 0:
                    lines = (proc.stdout or "").strip().splitlines()
                    for line in lines[:8]:
                        errors.append({
                            "file": "tsconfig.json",
                            "line": 1,
                            "type": "TYPESCRIPT_TYPECHECK_ERROR",
                            "severity": "HIGH",
                            "detail": line[:200]
                        })
            except subprocess.TimeoutExpired:
                errors.append({
                    "file": "tsconfig.json",
                    "line": 1,
                    "type": "TYPECHECK_TIMEOUT",
                    "severity": "HIGH",
                    "detail": "tsc --noEmit exceeded 45s timeout"
                })

    if ".rs" in exts and (root / "Cargo.toml").exists() and shutil.which("cargo"):
        try:
            proc = subprocess.run(
                ["cargo", "check", "--quiet"],
                cwd=str(root),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                timeout=60
            )
            if proc.returncode != 0:
                snippet = "\n".join((proc.stdout or "").strip().splitlines()[:5])
                errors.append({
                    "file": "Cargo.toml",
                    "line": 1,
                    "type": "RUST_CARGO_CHECK_ERROR",
                    "severity": "HIGH",
                    "detail": snippet[:220]
                })
        except subprocess.TimeoutExpired:
            errors.append({
                "file": "Cargo.toml",
                "line": 1,
                "type": "CARGO_CHECK_TIMEOUT",
                "severity": "HIGH",
                "detail": "cargo check exceeded 60s timeout"
            })

    return errors


def validate_command_safety(cmd: str) -> Optional[str]:
    for rule_name, pattern in FORBIDDEN_CMD_PATTERNS:
        if pattern.search(cmd):
            return f"Command blocked by security policy ({rule_name}): '{cmd}'"
    return None


def run_sandboxed_test_command(root: Path, cmd: str, timeout_sec: int) -> Dict[str, Any]:
    safety_err = validate_command_safety(cmd)
    if safety_err:
        return {
            "passed": False,
            "exit_code": 126,
            "error_type": "COMMAND_SECURITY_BLOCK",
            "vault_key": None,
            "digest": safety_err
        }

    vault_dir = root / ".agent" / "recovery-vault"
    vault_dir.mkdir(parents=True, exist_ok=True)

    sanitized_env = {
        k: v for k, v in os.environ.items()
        if not any(secret_word in k.upper() for secret_word in ("SECRET", "PRIVATE_KEY", "PASSWORD"))
    }
    sanitized_env["CI"] = "true"
    sanitized_env["PYTHONDONTWRITEBYTECODE"] = "1"
    sanitized_env["NO_COLOR"] = "1"

    try:
        proc = subprocess.run(
            cmd,
            shell=True,
            cwd=str(root),
            env=sanitized_env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
            timeout=timeout_sec
        )
        raw_out = proc.stdout or ""
        exit_code = proc.returncode
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        raw_out = (exc.stdout or "") if isinstance(exc.stdout, str) else ""
        raw_out += f"\n[FATAL] Command timed out after {timeout_sec} seconds: {cmd}\n"
        exit_code = 124
        timed_out = True

    clean_out = ANSI_STRIP_RE.sub("", raw_out)
    vault_id = hashlib.sha256(clean_out.encode("utf-8")).hexdigest()[:12]
    vault_file = vault_dir / f"verify-{vault_id}.log"
    vault_file.write_text(raw_out, encoding="utf-8")

    lines = clean_out.splitlines()
    if len(lines) <= 30:
        digest = "\n".join(lines)
    else:
        sig_re = re.compile(r"(error|fail|failed|exception|traceback|assert|fatal|panic|timeout)", re.IGNORECASE)
        chosen: Set[int] = set(range(min(4, len(lines)))) | set(range(max(0, len(lines) - 10), len(lines)))
        for idx, line in enumerate(lines):
            if sig_re.search(line):
                for n in range(max(0, idx - 1), min(len(lines), idx + 3)):
                    chosen.add(n)
        ordered = sorted(chosen)[:40]
        digest = "\n".join(lines[i] for i in ordered)

    return {
        "passed": exit_code == 0 and not timed_out,
        "exit_code": exit_code,
        "error_type": "TEST_TIMEOUT" if timed_out else ("TEST_SUITE_FAILURE" if exit_code != 0 else "NONE"),
        "vault_key": f"vault:verify-{vault_id}",
        "digest": digest
    }


def compute_error_fingerprint(failures: List[Dict[str, Any]], test_result: Optional[Dict[str, Any]]) -> str:
    """Computes a stable 12-char SHA-256 fingerprint of the current failure set to detect repetitive bug loops."""
    canonical_items: List[str] = []
    for f in sorted(failures, key=lambda x: (x.get("file", ""), x.get("type", ""), x.get("line", 0))):
        norm_detail = re.sub(r"\d+", "#", f.get("detail", ""))[:80]
        canonical_items.append(f"{f.get('file')}:{f.get('type')}:{norm_detail}")
    if test_result and not test_result.get("passed", True):
        norm_digest = re.sub(r"\d+", "#", test_result.get("digest", ""))[:160]
        canonical_items.append(f"TEST:{test_result.get('error_type')}:{norm_digest}")
    payload = "|".join(canonical_items).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()[:12]


def create_shadow_snapshot(root: Path, label: str) -> Dict[str, Any]:
    """Creates a non-destructive Git shadow snapshot using `git stash create` or current HEAD."""
    ledger = load_ledger(root)
    git_head = get_git_head(root)
    stash_oid: Optional[str] = None

    try:
        proc = subprocess.run(
            ["git", "stash", "create", f"vibe-verify-snapshot:{label}"],
            cwd=str(root),
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=10
        )
        if proc.returncode == 0 and proc.stdout.strip():
            stash_oid = proc.stdout.strip()
    except Exception:
        stash_oid = None

    commit_ref = stash_oid or git_head
    if not commit_ref:
        return {"status": "error", "detail": "Git repository not initialized or no commits available for snapshot."}

    snap_entry = {
        "snapshot_id": commit_ref[:12],
        "commit_oid": commit_ref,
        "kind": "dirty_tree_stash" if stash_oid else "clean_head",
        "label": label,
        "created_at": utc_now_iso()
    }
    ledger["active_snapshot"] = snap_entry
    ledger.setdefault("snapshots", []).append(snap_entry)
    save_ledger(root, ledger)
    return {"status": "snapshot_created", "snapshot": snap_entry}


def rollback_to_snapshot(root: Path, target_id: Optional[str] = None) -> Dict[str, Any]:
    """Restores tracked files from the active or specified shadow snapshot and closes the circuit breaker."""
    ledger = load_ledger(root)
    snap = ledger.get("active_snapshot")
    if target_id:
        for candidate in reversed(ledger.get("snapshots", [])):
            if candidate.get("snapshot_id", "").startswith(target_id):
                snap = candidate
                break

    if not snap and ledger.get("last_green_git_head"):
        snap = {
            "snapshot_id": ledger["last_green_git_head"],
            "commit_oid": ledger["last_green_git_head"],
            "kind": "last_green_head",
            "label": "auto-last-green"
        }

    if not snap:
        return {"status": "error", "detail": "No active snapshot or last_green_git_head found in .agent/verify-ledger.json"}

    oid = snap["commit_oid"]
    try:
        proc = subprocess.run(
            ["git", "checkout", oid, "--", "."],
            cwd=str(root),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=15
        )
        if proc.returncode != 0:
            return {"status": "error", "detail": (proc.stdout or "git checkout failed").strip()}
    except Exception as exc:
        return {"status": "error", "detail": str(exc)}

    ledger["circuit_state"] = "CLOSED"
    ledger["consecutive_failures"] = 0
    ledger["same_error_streak"] = 0
    ledger["last_error_fingerprint"] = None
    ledger["last_verdict"] = "ROLLED_BACK"
    ledger.setdefault("history", []).append({
        "timestamp": utc_now_iso(),
        "event": "ROLLBACK",
        "restored_snapshot": snap["snapshot_id"]
    })
    save_ledger(root, ledger)
    return {
        "status": "rolled_back",
        "restored_snapshot": snap,
        "circuit_state": "CLOSED"
    }


def reset_circuit_breaker(root: Path, reason: str) -> Dict[str, Any]:
    ledger = load_ledger(root)
    ledger["circuit_state"] = "CLOSED"
    ledger["consecutive_failures"] = 0
    ledger["same_error_streak"] = 0
    ledger["last_error_fingerprint"] = None
    ledger.setdefault("history", []).append({
        "timestamp": utc_now_iso(),
        "event": "CIRCUIT_RESET",
        "reason": reason
    })
    save_ledger(root, ledger)
    return {
        "status": "circuit_closed",
        "circuit_state": "CLOSED",
        "reason": reason
    }


def calculate_crap_score(cc: int, has_test_coverage: bool) -> float:
    """
    Computes Change Risk Anti-Patterns (CRAP) score:
      CRAP(m) = comp(m)^2 * (1 - cov(m))^3 + comp(m)
    Uses deterministic test-pairing heuristic: cov=0.85 if paired unit test exists, else cov=0.0.
    To keep CRAP < 10 on untested code, CC must be <= 2; with unit tests (cov=0.85), CC up to 9 yields CRAP < 10.
    """
    cov = 0.85 if has_test_coverage else 0.0
    score = (cc ** 2) * ((1.0 - cov) ** 3) + cc
    return round(score, 2)


def detect_repo_test_mentions(root: Path) -> Set[str]:
    """Collects identifiers mentioned inside test files (tests/, __tests__, *.test.*, *.spec.*) to estimate coverage."""
    tested_symbols: Set[str] = set()
    ident_re = re.compile(r"\b([A-Za-z_][A-Za-z0-9_]{2,})\b")
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in sorted(dirnames) if d not in EXCLUDED_DIRS]
        for fname in filenames:
            low = fname.lower()
            rel_dir = Path(dirpath).relative_to(root).as_posix().lower()
            is_test = (
                "test" in rel_dir
                or low.startswith("test_")
                or low.endswith(("_test.py", "_test.go", ".test.ts", ".test.tsx", ".test.js", ".spec.ts", ".spec.js"))
            )
            if not is_test:
                continue
            fpath = Path(dirpath) / fname
            try:
                if fpath.stat().st_size <= 1024 * 1024:
                    text = fpath.read_text(encoding="utf-8", errors="replace")
                    tested_symbols.update(ident_re.findall(text))
            except Exception:
                pass
    return tested_symbols


def analyze_python_clean_metrics(
    content: str,
    rel_path: str,
    tested_symbols: Set[str]
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """
    Computes Python AST McCabe Cyclomatic Complexity, Nesting Depth, Function Length,
    Parameter Count, Unreachable Dead Code, and CRAP Score per function/method.
    """
    metrics: List[Dict[str, Any]] = []
    findings: List[Dict[str, Any]] = []
    try:
        tree = ast.parse(content, filename=rel_path)
    except SyntaxError:
        return metrics, findings

    def max_nesting_depth(node: ast.AST, current: int = 0) -> int:
        branch_nodes = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.With, ast.AsyncWith, ast.Try)
        depths = [current]
        for child in ast.iter_child_nodes(node):
            next_d = current + 1 if isinstance(child, branch_nodes) else current
            depths.append(max_nesting_depth(child, next_d))
        return max(depths)

    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue

        fn_name = node.name
        start_line = getattr(node, "lineno", 1)
        end_line = getattr(node, "end_lineno", start_line)
        fn_length = max(1, end_line - start_line + 1)
        param_count = len(node.args.posonlyargs) + len(node.args.args) + len(node.args.kwonlyargs)
        if node.args.args and node.args.args[0].arg in {"self", "cls"}:
            param_count -= 1

        cc = 1
        for sub in ast.walk(node):
            if isinstance(sub, (ast.If, ast.IfExp, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.With, ast.AsyncWith, ast.Assert, ast.comprehension)):
                cc += 1
            elif isinstance(sub, ast.BoolOp):
                cc += max(1, len(sub.values) - 1)

        nesting = max_nesting_depth(node, 0)
        is_tested = (fn_name in tested_symbols) or ("test" in rel_path.lower())
        crap = calculate_crap_score(cc, is_tested)

        for sub in ast.walk(node):
            body_list = getattr(sub, "body", None)
            if isinstance(body_list, list):
                for idx, stmt in enumerate(body_list[:-1]):
                    if isinstance(stmt, (ast.Return, ast.Raise, ast.Break, ast.Continue)):
                        dead_line = getattr(body_list[idx + 1], "lineno", start_line)
                        findings.append({
                            "file": rel_path,
                            "line": dead_line,
                            "type": "DEAD_UNREACHABLE_CODE",
                            "severity": "MEDIUM",
                            "detail": f"Unreachable code detected after terminal statement in `{fn_name}()` at line {dead_line}."
                        })
                        break

        fn_metric = {
            "file": rel_path,
            "function": fn_name,
            "line": start_line,
            "length_lines": fn_length,
            "params": param_count,
            "cyclomatic_complexity": cc,
            "nesting_depth": nesting,
            "crap_score": crap
        }
        metrics.append(fn_metric)

        if cc > 10:
            findings.append({
                "file": rel_path,
                "line": start_line,
                "type": "HIGH_CYCLOMATIC_COMPLEXITY",
                "severity": "HIGH" if cc > 15 else "MEDIUM",
                "detail": f"Function `{fn_name}()` has Cyclomatic Complexity CC={cc} (threshold <= 10) and CRAP={crap}. Extract smaller pure functions."
            })
        if nesting > 4:
            findings.append({
                "file": rel_path,
                "line": start_line,
                "type": "DEEP_NESTING_COMPLEXITY",
                "severity": "MEDIUM",
                "detail": f"Function `{fn_name}()` reaches nesting depth {nesting} (threshold <= 4). Use guard clauses / early returns."
            })
        if fn_length > 65:
            findings.append({
                "file": rel_path,
                "line": start_line,
                "type": "LONG_FUNCTION_SMELL",
                "severity": "LOW",
                "detail": f"Function `{fn_name}()` spans {fn_length} lines (threshold <= 65). Split responsibilities."
            })
        if param_count > 6:
            findings.append({
                "file": rel_path,
                "line": start_line,
                "type": "EXCESSIVE_PARAMETER_LIST",
                "severity": "LOW",
                "detail": f"Function `{fn_name}()` takes {param_count} parameters (threshold <= 6). Group into a typed data object/contract."
            })

    return metrics, findings


def analyze_polyglot_clean_metrics(
    content: str,
    rel_path: str,
    tested_symbols: Set[str]
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Calculates lexical Cyclomatic Complexity and CRAP score for TS/JS/Go/Rust functions."""
    metrics: List[Dict[str, Any]] = []
    findings: List[Dict[str, Any]] = []
    fn_header_re = re.compile(
        r"(?:export\s+)?(?:async\s+)?(?:function\s+([A-Za-z_][A-Za-z0-9_]*)|(?:const|let)\s+([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>|func\s+([A-Za-z_][A-Za-z0-9_]*)|(?:pub\s+)?fn\s+([A-Za-z_][A-Za-z0-9_]*))\s*\(([^)]*)\)(?:\s*(?::|->)\s*[^\n{]+)?\s*\{",
        re.MULTILINE
    )
    branch_token_re = re.compile(r"\b(?:if|else\s+if|for|while|case|catch)\b|&&|\|\||\?")

    for m in fn_header_re.finditer(content):
        fn_name = m.group(1) or m.group(2) or m.group(3) or m.group(4) or "anonymous"
        params_raw = [p.strip() for p in (m.group(5) or "").split(",") if p.strip()]
        start_line = content[:m.start()].count("\n") + 1

        brace_idx = m.end() - 1
        depth = 0
        end_idx = len(content)
        for i in range(brace_idx, min(len(content), brace_idx + 12000)):
            if content[i] == "{":
                depth += 1
            elif content[i] == "}":
                depth -= 1
                if depth == 0:
                    end_idx = i
                    break

        body_slice = content[brace_idx:end_idx]
        fn_length = body_slice.count("\n") + 1
        cc = 1 + len(branch_token_re.findall(body_slice))
        is_tested = (fn_name in tested_symbols) or ("test" in rel_path.lower())
        crap = calculate_crap_score(cc, is_tested)

        metrics.append({
            "file": rel_path,
            "function": fn_name,
            "line": start_line,
            "length_lines": fn_length,
            "params": len(params_raw),
            "cyclomatic_complexity": cc,
            "crap_score": crap
        })
        if cc > 10:
            findings.append({
                "file": rel_path,
                "line": start_line,
                "type": "HIGH_CYCLOMATIC_COMPLEXITY",
                "severity": "HIGH" if cc > 15 else "MEDIUM",
                "detail": f"Function `{fn_name}()` has Cyclomatic Complexity CC={cc} (threshold <= 10) and CRAP={crap}."
            })

    return metrics, findings


def _collect_all_code_files(root: Path) -> List[str]:
    """Walks the workspace for supported clean-code source files when no explicit/git diff files are set."""
    collected: List[str] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in sorted(dirnames) if d not in EXCLUDED_DIRS]
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            if fpath.suffix.lower() in {".py", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".go", ".rs"}:
                collected.append(fpath.relative_to(root).as_posix())
    return collected


def execute_clean_code_audit(root: Path, target_files: List[str]) -> Dict[str, Any]:
    """Runs Cyclomatic Complexity, CRAP < 10 evaluation, and DRY duplicate block detection."""
    tested_symbols = detect_repo_test_mentions(root)
    all_metrics: List[Dict[str, Any]] = []
    findings: List[Dict[str, Any]] = []
    block_hashes: Dict[str, Tuple[str, int]] = {}

    for rel_path in target_files:
        if Path(rel_path).name in {"verify_engine.py", "sec_perf_engine.py", "backend_engine.py", "interface_engine.py", "db_migration_engine.py", "cluster_sync_engine.py"}:
            continue
        fpath = root / rel_path
        if not fpath.exists() or fpath.stat().st_size > 1024 * 1024:
            continue
        ext = fpath.suffix.lower()
        if ext not in {".py", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".go", ".rs"}:
            continue

        content = fpath.read_text(encoding="utf-8", errors="replace")
        if ext == ".py":
            m_list, f_list = analyze_python_clean_metrics(content, rel_path, tested_symbols)
        else:
            m_list, f_list = analyze_polyglot_clean_metrics(content, rel_path, tested_symbols)
        all_metrics.extend(m_list)
        findings.extend(f_list)

        norm_lines: List[Tuple[int, str]] = []
        for idx, raw_l in enumerate(content.splitlines(), start=1):
            s = raw_l.strip()
            if len(s) < 12 or s.startswith(("#", "//", "/*", "*", "import ", "from ", "export ")):
                continue
            norm_lines.append((idx, re.sub(r"\s+", " ", s)))

        window_size = 8
        idx = 0
        last_reported_ln = -window_size
        while idx <= len(norm_lines) - window_size:
            chunk = "\n".join(line_text for _, line_text in norm_lines[idx:idx + window_size])
            h = hashlib.sha256(chunk.encode("utf-8")).hexdigest()[:16]
            start_ln = norm_lines[idx][0]
            if h in block_hashes:
                orig_file, orig_ln = block_hashes[h]
                if (orig_file != rel_path or abs(start_ln - orig_ln) >= window_size) and (start_ln - last_reported_ln >= window_size):
                    findings.append({
                        "file": rel_path,
                        "line": start_ln,
                        "type": "DRY_DUPLICATE_CODE_BLOCK",
                        "severity": "LOW",
                        "detail": f"8-line duplicated code block matches `{orig_file}:{orig_ln}` (DRY principle violation)."
                    })
                    last_reported_ln = start_ln
                    idx += window_size
                    continue
            else:
                block_hashes[h] = (rel_path, start_ln)
            idx += 1

    all_metrics.sort(key=lambda x: x.get("crap_score", 0.0), reverse=True)
    max_cc = max((m.get("cyclomatic_complexity", 1) for m in all_metrics), default=1)
    max_crap = max((m.get("crap_score", 1.0) for m in all_metrics), default=1.0)

    return {
        "clean_code_gate": "PASSED" if max_cc <= 15 else "REFACTOR_RECOMMENDED",
        "functions_analyzed": len(all_metrics),
        "max_cyclomatic_complexity": max_cc,
        "max_crap_score": max_crap,
        "top_complexity_hotspots": all_metrics[:10],
        "clean_findings_count": len(findings),
        "clean_findings": findings[:20]
    }


def execute_verification_pipeline(
    root: Path,
    explicit_files: Optional[List[str]],
    test_cmd: Optional[str],
    timeout_sec: int,
    slop_only: bool = False,
    audit_clean: bool = False
) -> Tuple[Dict[str, Any], int]:
    ledger = load_ledger(root)

    if ledger.get("circuit_state") == "OPEN":
        return {
            "verdict": "BLOCKED_BY_CIRCUIT_BREAKER",
            "circuit_state": "OPEN",
            "consecutive_failures": ledger.get("consecutive_failures", 0),
            "same_error_streak": ledger.get("same_error_streak", 0),
            "last_error_fingerprint": ledger.get("last_error_fingerprint"),
            "active_snapshot": ledger.get("active_snapshot"),
            "remediation": (
                "Circuit breaker is OPEN due to repeated verification failures. "
                "Stop blind edits. Run `--rollback` to restore the last clean snapshot, "
                "or diagnose the root cause with the user and run `--reset-circuit --reason \"...\"`."
            )
        }, 2

    touched = get_modified_files(root, explicit_files)
    blast_dependents, broken_import_findings = resolve_blast_radius(root, touched)
    all_target_files = sorted(set(touched) | set(blast_dependents))

    failures: List[Dict[str, Any]] = []
    failures.extend(broken_import_findings)

    for rel_path in touched:
        failures.extend(scan_file_for_slop_and_secrets(root, rel_path))

    if not slop_only:
        for rel_path in all_target_files:
            failures.extend(verify_single_file_syntax(root, rel_path))
        failures.extend(run_project_typecheckers(root, all_target_files))

    test_result: Optional[Dict[str, Any]] = None
    if test_cmd and not slop_only and not failures:
        test_result = run_sandboxed_test_command(root, test_cmd, timeout_sec)
        if not test_result["passed"]:
            failures.append({
                "file": "TEST_RUNNER",
                "line": 1,
                "type": test_result["error_type"],
                "severity": "CRITICAL",
                "detail": f"Command `{test_cmd}` failed (exit {test_result['exit_code']}). Archive: {test_result['vault_key']}"
            })

    now_iso = utc_now_iso()
    git_head = get_git_head(root)
    clean_report: Optional[Dict[str, Any]] = None
    if audit_clean:
        clean_report = execute_clean_code_audit(root, all_target_files or _collect_all_code_files(root))

    if not failures:
        ledger["circuit_state"] = "CLOSED"
        ledger["consecutive_failures"] = 0
        ledger["same_error_streak"] = 0
        ledger["last_error_fingerprint"] = None
        ledger["last_verdict"] = "PASSED"
        ledger["last_verified_at"] = now_iso
        if git_head:
            ledger["last_green_git_head"] = git_head
        ledger.setdefault("history", []).append({
            "timestamp": now_iso,
            "event": "VERIFY_PASSED",
            "touched_count": len(touched),
            "blast_radius_count": len(blast_dependents),
            "git_head": git_head
        })
        save_ledger(root, ledger)
        ok_payload: Dict[str, Any] = {
            "verdict": "PASSED",
            "circuit_state": "CLOSED",
            "verified_at": now_iso,
            "git_head": git_head,
            "checked_files": {
                "modified": touched,
                "blast_radius_dependents": blast_dependents
            },
            "test_execution": test_result,
            "ledger_path": ".agent/verify-ledger.json"
        }
        if clean_report is not None:
            ok_payload["clean_code_report"] = clean_report
        return ok_payload, 0

    err_fp = compute_error_fingerprint(failures, test_result)
    prev_fp = ledger.get("last_error_fingerprint")
    same_streak = (ledger.get("same_error_streak", 0) + 1) if (err_fp == prev_fp) else 1
    total_streak = ledger.get("consecutive_failures", 0) + 1

    tripped = (same_streak >= 2) or (total_streak >= 3)
    new_state = "OPEN" if tripped else "CLOSED"
    verdict_label = "TRIPPED" if tripped else "FAILED"

    ledger["circuit_state"] = new_state
    ledger["consecutive_failures"] = total_streak
    ledger["same_error_streak"] = same_streak
    ledger["last_error_fingerprint"] = err_fp
    ledger["last_verdict"] = verdict_label
    ledger.setdefault("history", []).append({
        "timestamp": now_iso,
        "event": f"VERIFY_{verdict_label}",
        "error_fingerprint": err_fp,
        "failure_count": len(failures)
    })
    save_ledger(root, ledger)

    payload: Dict[str, Any] = {
        "verdict": verdict_label,
        "circuit_state": new_state,
        "error_fingerprint": err_fp,
        "consecutive_failures": total_streak,
        "same_error_streak": same_streak,
        "checked_files": {
            "modified": touched,
            "blast_radius_dependents": blast_dependents
        },
        "failure_count": len(failures),
        "failures": failures[:20],
        "test_execution": test_result,
        "remediation": (
            "CIRCUIT BREAKER TRIPPED (OPEN): Repeated failure detected. Do NOT attempt another speculative edit. "
            "Execute `--rollback` or perform Root-Cause Analysis with the user before `--reset-circuit`."
            if tripped else
            "Fix the exact reported file/line failures and re-run `--verify`."
        )
    }
    return payload, (2 if tripped else 1)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Vibe Verify Governor — Runtime Gate, Anti-Slop Firewall & Circuit Breaker"
    )
    parser.add_argument("--root", type=str, default=".", help="Project root directory")
    parser.add_argument("--status", action="store_true", help="Show current circuit breaker and verification ledger status")
    parser.add_argument("--snapshot", type=str, help="Create a non-destructive Git shadow snapshot with label")
    parser.add_argument("--verify", action="store_true", help="Run anti-slop firewall, polyglot syntax/type check, and blast-radius verification")
    parser.add_argument("--audit-slop", action="store_true", help="Run only anti-truncation, conflict, debugger, and hardcoded secret checks")
    parser.add_argument("--audit-clean", action="store_true", help="Run Cyclomatic Complexity, CRAP < 10, dead-code, and DRY duplication audit")
    parser.add_argument("--files", nargs="*", help="Explicit relative file paths to verify (defaults to git modified files)")
    parser.add_argument("--test-cmd", type=str, help="Optional test command to execute inside timeout-guarded sandbox")
    parser.add_argument("--timeout", type=int, default=60, help="Timeout in seconds for --test-cmd (default: 60)")
    parser.add_argument("--rollback", action="store_true", help="Restore tracked files to active snapshot and close circuit breaker")
    parser.add_argument("--snapshot-id", type=str, help="Specific snapshot ID for --rollback")
    parser.add_argument("--reset-circuit", action="store_true", help="Manually reset an OPEN circuit breaker after root-cause diagnosis")
    parser.add_argument("--reason", type=str, default="Manual root-cause review completed", help="Reason for --reset-circuit")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not root.exists():
        print(json.dumps({"error": f"Root directory not found: {root}"}), file=sys.stderr)
        return 1

    if args.status:
        print(json.dumps(load_ledger(root), indent=2))
        return 0

    if args.snapshot:
        res = create_shadow_snapshot(root, args.snapshot)
        print(json.dumps(res, indent=2))
        return 0 if res.get("status") == "snapshot_created" else 1

    if args.rollback:
        res = rollback_to_snapshot(root, args.snapshot_id)
        print(json.dumps(res, indent=2))
        return 0 if res.get("status") == "rolled_back" else 1

    if args.reset_circuit:
        res = reset_circuit_breaker(root, args.reason)
        print(json.dumps(res, indent=2))
        return 0

    if args.audit_slop or args.verify:
        payload, code = execute_verification_pipeline(
            root=root,
            explicit_files=args.files,
            test_cmd=args.test_cmd,
            timeout_sec=max(5, args.timeout),
            slop_only=args.audit_slop and not args.verify,
            audit_clean=args.audit_clean
        )
        print(json.dumps(payload, indent=2))
        return code

    if args.audit_clean:
        targets = get_modified_files(root, args.files) or _collect_all_code_files(root)
        print(json.dumps(execute_clean_code_audit(root, targets), indent=2))
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
