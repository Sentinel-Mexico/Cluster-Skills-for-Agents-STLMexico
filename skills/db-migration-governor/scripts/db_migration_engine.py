#!/usr/bin/env python3
"""
Database & SQL Migration Governor — Deterministic Schema Diff, Zero-Downtime DDL Firewall
& Executable SQL Compiler
For Sentinel Mexico - Cluster-Skills-for-Agents-STLMexico (v1.0.0)

Subsystems:
1. Polyglot ORM & SQL Schema Extractor (Prisma, Drizzle, TypeORM, SQLAlchemy/Django, Raw SQL)
2. O(Delta) Schema Diff Engine against `.agent/db-schema-ledger.json`
3. 10-Rule Database Security & Zero-Downtime DDL Auditor
4. Multi-Dialect Idempotent UP + DOWN Executable SQL Compiler (`postgresql`, `mysql`, `sqlite`)
5. Verified Parameterized Query Registry (Anti-Hallucination Warehouse Memory)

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

EXCLUDED_DIRS: Set[str] = {
    ".git", "node_modules", "dist", "build", "out", "coverage", ".next",
    ".turbo", ".nuxt", "__pycache__", ".pytest_cache", ".mypy_cache",
    ".venv", "venv", "env", "target", "vendor", ".agent", ".agents",
    ".claude", ".cursor", ".idea", ".vscode"
}

SCHEMA_AND_CODE_EXTENSIONS: Set[str] = {
    ".prisma", ".sql", ".py", ".ts", ".tsx", ".js", ".mjs"
}

SELF_ENGINE_FILES: Set[str] = {
    "db_migration_engine.py", "backend_engine.py", "interface_engine.py",
    "sec_perf_engine.py", "verify_engine.py", "spec_lock_engine.py",
    "economy_engine.py", "cluster_sync_engine.py", "semver_bump.py",
    "push_governor.py", "sync_version.py", "architect_engine.py",
    "readme_engine.py", "design_engine.py", "i18n_manager.py",
    "theme_manager.py", "seo_geo_aeo_engine.py", "check_update.py"
}

# ============================================================================
# POLYGLOT SCHEMA EXTRACTOR REGEXES
# ============================================================================
PRISMA_MODEL_BLOCK_RE = re.compile(
    r"^\s*model\s+([A-Za-z_][A-Za-z0-9_]*)\s*\{([^}]*)\}",
    re.MULTILINE | re.DOTALL
)

SQL_CREATE_TABLE_BLOCK_RE = re.compile(
    r"CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?[`\"']?([A-Za-z_][A-Za-z0-9_.]*)[`\"']?\s*\((.*?)\)\s*;",
    re.IGNORECASE | re.DOTALL
)

DRIZZLE_TABLE_BLOCK_RE = re.compile(
    r"export\s+const\s+([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(pgTable|mysqlTable|sqliteTable)\s*\(\s*['\"]([A-Za-z_][A-Za-z0-9_]*)['\"]\s*,\s*\{([^}]*)\}",
    re.MULTILINE | re.DOTALL
)

# ============================================================================
# 10 DATABASE SECURITY & ZERO-DOWNTIME DDL RULES
# ============================================================================
HARDCODED_DB_URI_RE = re.compile(
    r"""(?i)\b(postgres(?:ql)?|mysql|mariadb|mongodb(?:\+srv)?|redis|mssql)://([A-Za-z0-9_.\-]+):([^@\s'"]{4,})@([A-Za-z0-9_.\-]+)"""
)

RAW_SQL_INTERPOLATION_RE = re.compile(
    r"""(?:execute|query|raw|cursor\.execute|queryRawUnsafe|executeRawUnsafe)\s*\(\s*(?:f['\"](?:SELECT|INSERT|UPDATE|DELETE|ALTER|DROP)\b[^'\"]*\{|['\"](?:SELECT|INSERT|UPDATE|DELETE)\b[^'\"]*['\"]\s*\+|`(?:SELECT|INSERT|UPDATE|DELETE)\b[^`]*\$\{)""",
    re.IGNORECASE
)

DESTRUCTIVE_DDL_RE = re.compile(
    r"\b(?:DROP\s+TABLE(?:\s+IF\s+EXISTS)?|DROP\s+COLUMN(?:\s+IF\s+EXISTS)?|TRUNCATE\s+TABLE)\b",
    re.IGNORECASE
)

ADD_NOT_NULL_NO_DEFAULT_RE = re.compile(
    r"\bALTER\s+TABLE\s+[`\"']?[A-Za-z0-9_.]+[`\"']?\s+ADD\s+(?:COLUMN\s+)?[`\"']?([A-Za-z0-9_]+)[`\"']?\s+[A-Za-z0-9_()]+\s+NOT\s+NULL(?![^;]*\bDEFAULT\b)",
    re.IGNORECASE
)

SQL_MUTATION_STMT_RE = re.compile(
    r"\b(?:DELETE\s+FROM\s+[`\"']?[A-Za-z0-9_.]+[`\"']?\b|UPDATE\s+[`\"']?[A-Za-z0-9_.]+[`\"']?\s+SET\b)[^;]*;",
    re.IGNORECASE | re.DOTALL
)

SQL_DML_STMT_RE = re.compile(
    r"\b(?:SELECT\b[\s\S]*?\bFROM\s+[`\"']?([A-Za-z0-9_.]+)[`\"']?|UPDATE\s+[`\"']?([A-Za-z0-9_.]+)[`\"']?\s+SET\b|DELETE\s+FROM\s+[`\"']?([A-Za-z0-9_.]+)[`\"']?)[^;]*;",
    re.IGNORECASE
)

SQL_CREATE_INDEX_RE = re.compile(
    r"\bCREATE\s+(?:UNIQUE\s+)?INDEX\b[^;]*;",
    re.IGNORECASE | re.DOTALL
)

PLAINTEXT_SENSITIVE_COL_NAMES: Set[str] = {
    "password", "passwd", "raw_password", "user_password",
    "credit_card", "card_number", "cvv", "cvc", "ssn", "private_key", "secret_key"
}

PRISMA_TO_SQL_TYPES: Dict[str, Dict[str, str]] = {
    "postgresql": {
        "String": "TEXT",
        "Int": "INTEGER",
        "BigInt": "BIGINT",
        "Float": "DOUBLE PRECISION",
        "Decimal": "NUMERIC(18,4)",
        "Boolean": "BOOLEAN",
        "DateTime": "TIMESTAMPTZ",
        "Json": "JSONB",
        "Bytes": "BYTEA"
    },
    "mysql": {
        "String": "VARCHAR(255)",
        "Int": "INT",
        "BigInt": "BIGINT",
        "Float": "DOUBLE",
        "Decimal": "DECIMAL(18,4)",
        "Boolean": "TINYINT(1)",
        "DateTime": "DATETIME",
        "Json": "JSON",
        "Bytes": "LONGBLOB"
    },
    "sqlite": {
        "String": "TEXT",
        "Int": "INTEGER",
        "BigInt": "INTEGER",
        "Float": "REAL",
        "Decimal": "NUMERIC",
        "Boolean": "INTEGER",
        "DateTime": "TEXT",
        "Json": "TEXT",
        "Bytes": "BLOB"
    }
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def strip_sql_comments_preserve_lines(sql_text: str) -> str:
    """Strips `--` line comments while keeping newline positions intact for accurate line numbers."""
    return re.sub(r"--[^\n]*", "", sql_text)


def compute_table_sig(table_data: Dict[str, Any]) -> str:
    canonical = json.dumps({
        "columns": table_data.get("columns", {}),
        "primary_key": table_data.get("primary_key", []),
        "indexes": sorted(table_data.get("indexes", [])),
        "foreign_keys": sorted(table_data.get("foreign_keys", []))
    }, sort_keys=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]


def load_db_ledger(root: Path) -> Dict[str, Any]:
    ledger_path = root / ".agent" / "db-schema-ledger.json"
    default_ledger: Dict[str, Any] = {
        "schema_version": "1.0.0",
        "repository": root.name,
        "dialect": "postgresql",
        "db_gate": "UNAUDITED",
        "last_audited_at": None,
        "schema_changed": False,
        "tables": {},
        "last_delta": {},
        "latest_compiled_sql": None,
        "verified_queries": {},
        "findings": [],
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


def save_db_ledger(root: Path, ledger: Dict[str, Any]) -> Path:
    agent_dir = root / ".agent"
    agent_dir.mkdir(parents=True, exist_ok=True)
    ledger_path = agent_dir / "db-schema-ledger.json"
    ledger["history"] = ledger.get("history", [])[-25:]
    ledger_path.write_text(json.dumps(ledger, indent=2), encoding="utf-8")
    return ledger_path


def detect_project_dialect(root: Path, files: List[str]) -> str:
    for rel in files:
        fpath = root / rel
        if not fpath.exists():
            continue
        if rel.endswith("schema.prisma"):
            text = fpath.read_text(encoding="utf-8", errors="replace")
            if 'provider = "mysql"' in text:
                return "mysql"
            if 'provider = "sqlite"' in text:
                return "sqlite"
            if 'provider = "postgresql"' in text or 'provider = "postgres"' in text:
                return "postgresql"
        elif rel.endswith((".ts", ".js")):
            text = fpath.read_text(encoding="utf-8", errors="replace")
            if "mysqlTable" in text or "mysql2" in text:
                return "mysql"
            if "sqliteTable" in text or "better-sqlite3" in text:
                return "sqlite"
            if "pgTable" in text:
                return "postgresql"
    return "postgresql"


def collect_project_files(root: Path) -> List[str]:
    collected: List[str] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in sorted(dirnames) if d not in EXCLUDED_DIRS]
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            if fpath.suffix.lower() in SCHEMA_AND_CODE_EXTENSIONS:
                rel = fpath.relative_to(root).as_posix()
                if Path(rel).name in SELF_ENGINE_FILES or "/references/" in rel:
                    continue
                collected.append(rel)
    return sorted(collected)


# ============================================================================
# SCHEMA PARSERS (PRISMA, DRIZZLE, SQLALCHEMY, RAW SQL)
# ============================================================================
def parse_prisma_models(content: str, rel_path: str, dialect: str) -> Dict[str, Dict[str, Any]]:
    tables: Dict[str, Dict[str, Any]] = {}
    tmap = PRISMA_TO_SQL_TYPES.get(dialect, PRISMA_TO_SQL_TYPES["postgresql"])

    for m in PRISMA_MODEL_BLOCK_RE.finditer(content):
        model_name = m.group(1)
        body = m.group(2)
        columns: Dict[str, Dict[str, Any]] = {}
        pk_cols: List[str] = []
        fk_cols: List[str] = []
        indexes: List[str] = []

        for raw_line in body.splitlines():
            line = raw_line.strip()
            if not line or line.startswith("//"):
                continue
            if line.startswith("@@index") or line.startswith("@@unique"):
                indexes.append(line)
                continue
            if line.startswith("@@id"):
                m_id = re.search(r"\[([^\]]+)\]", line)
                if m_id:
                    pk_cols.extend([c.strip() for c in m_id.group(1).split(",")])
                continue
            if line.startswith("@@"):
                continue

            tokens = line.split()
            if len(tokens) < 2:
                continue
            col_name, raw_type = tokens[0], tokens[1]
            # Skip relation array virtual fields
            if raw_type.endswith("[]"):
                continue
            nullable = raw_type.endswith("?")
            clean_type = raw_type.rstrip("?")
            if clean_type not in tmap and "@relation" in line:
                continue

            sql_type = tmap.get(clean_type, "TEXT")
            has_default = "@default(" in line or "@updatedAt" in line
            default_expr = None
            if "@default(now())" in line:
                default_expr = "CURRENT_TIMESTAMP"
            elif "@default(true)" in line:
                default_expr = "TRUE" if dialect != "sqlite" else "1"
            elif "@default(false)" in line:
                default_expr = "FALSE" if dialect != "sqlite" else "0"
            elif "@default(autoincrement())" in line:
                default_expr = "AUTOINCREMENT"

            if "@id" in line:
                pk_cols.append(col_name)
            if "@unique" in line:
                indexes.append(f"UNIQUE({col_name})")
            if col_name.endswith("_id") or col_name.endswith("Id"):
                fk_cols.append(col_name)

            columns[col_name] = {
                "type": sql_type,
                "nullable": nullable,
                "has_default": has_default,
                "default": default_expr
            }

        t_record = {
            "table_name": model_name,
            "source_file": rel_path,
            "orm": "prisma",
            "columns": columns,
            "primary_key": pk_cols,
            "foreign_keys": fk_cols,
            "indexes": indexes
        }
        t_record["table_sig"] = compute_table_sig(t_record)
        tables[model_name] = t_record

    return tables


def parse_drizzle_tables(content: str, rel_path: str) -> Dict[str, Dict[str, Any]]:
    tables: Dict[str, Dict[str, Any]] = {}
    col_re = re.compile(
        r"([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(serial|integer|bigint|text|varchar|boolean|timestamp|jsonb|json|uuid|numeric|real)\s*\(([^)]*)\)([^\n,]*)"
    )

    for m in DRIZZLE_TABLE_BLOCK_RE.finditer(content):
        _, _, sql_table_name, body = m.group(1), m.group(2), m.group(3), m.group(4)
        columns: Dict[str, Dict[str, Any]] = {}
        pk_cols: List[str] = []
        fk_cols: List[str] = []
        indexes: List[str] = []

        for cm in col_re.finditer(body):
            prop_name, col_fn, _, modifiers = cm.group(1), cm.group(2), cm.group(3), cm.group(4)
            nullable = ".notNull()" not in modifiers and ".primaryKey()" not in modifiers
            has_default = ".default" in modifiers or col_fn == "serial"
            if ".primaryKey()" in modifiers:
                pk_cols.append(prop_name)
            if ".references(" in modifiers or prop_name.endswith("_id") or prop_name.endswith("Id"):
                fk_cols.append(prop_name)
            if ".unique()" in modifiers:
                indexes.append(f"UNIQUE({prop_name})")

            columns[prop_name] = {
                "type": col_fn.upper(),
                "nullable": nullable,
                "has_default": has_default,
                "default": "CURRENT_TIMESTAMP" if "defaultNow" in modifiers else None
            }

        t_record = {
            "table_name": sql_table_name,
            "source_file": rel_path,
            "orm": "drizzle",
            "columns": columns,
            "primary_key": pk_cols,
            "foreign_keys": fk_cols,
            "indexes": indexes
        }
        t_record["table_sig"] = compute_table_sig(t_record)
        tables[sql_table_name] = t_record

    return tables


def parse_raw_sql_tables(content: str, rel_path: str) -> Dict[str, Dict[str, Any]]:
    tables: Dict[str, Dict[str, Any]] = {}
    clean_content = strip_sql_comments_preserve_lines(content)
    index_names_in_file = re.findall(
        r"CREATE\s+(?:UNIQUE\s+)?INDEX\s+(?:CONCURRENTLY\s+)?(?:IF\s+NOT\s+EXISTS\s+)?[`\"']?[A-Za-z0-9_]+[`\"']?\s+ON\s+[`\"']?([A-Za-z0-9_.]+)[`\"']?\s*\(([^)]+)\)",
        clean_content,
        flags=re.IGNORECASE
    )

    for m in SQL_CREATE_TABLE_BLOCK_RE.finditer(clean_content):
        table_name = m.group(1)
        body = m.group(2)
        columns: Dict[str, Dict[str, Any]] = {}
        pk_cols: List[str] = []
        fk_cols: List[str] = []
        indexes: List[str] = []

        for tbl_idx, idx_cols in index_names_in_file:
            if tbl_idx.lower() == table_name.lower():
                indexes.append(f"INDEX({idx_cols.strip()})")

        for raw_line in body.splitlines():
            line = raw_line.strip().rstrip(",")
            if not line:
                continue
            upper_line = line.upper()
            if upper_line.startswith("PRIMARY KEY"):
                m_pk = re.search(r"\(([^)]+)\)", line)
                if m_pk:
                    pk_cols.extend([c.strip().strip('`"') for c in m_pk.group(1).split(",")])
                continue
            if upper_line.startswith(("CONSTRAINT", "FOREIGN KEY", "UNIQUE", "INDEX", "KEY", "CHECK")):
                if "FOREIGN KEY" in upper_line:
                    m_fk = re.search(r"FOREIGN\s+KEY\s*\(([^)]+)\)", line, re.IGNORECASE)
                    if m_fk:
                        fk_cols.extend([c.strip().strip('`"') for c in m_fk.group(1).split(",")])
                if "UNIQUE" in upper_line or "INDEX" in upper_line:
                    indexes.append(line[:80])
                continue

            parts = line.split()
            if len(parts) < 2:
                continue
            col_name = parts[0].strip('`"')
            col_type = parts[1].upper()
            nullable = "NOT NULL" not in upper_line and "PRIMARY KEY" not in upper_line
            has_default = "DEFAULT " in upper_line or "SERIAL" in col_type or "AUTOINCREMENT" in upper_line
            default_val = None
            m_def = re.search(r"\bDEFAULT\s+([^\s,]+)", line, re.IGNORECASE)
            if m_def:
                default_val = m_def.group(1)

            if "PRIMARY KEY" in upper_line:
                pk_cols.append(col_name)
            if "REFERENCES" in upper_line or col_name.endswith("_id"):
                fk_cols.append(col_name)

            columns[col_name] = {
                "type": col_type,
                "nullable": nullable,
                "has_default": has_default,
                "default": default_val
            }

        t_record = {
            "table_name": table_name,
            "source_file": rel_path,
            "orm": "sql_ddl",
            "columns": columns,
            "primary_key": pk_cols,
            "foreign_keys": fk_cols,
            "indexes": indexes
        }
        t_record["table_sig"] = compute_table_sig(t_record)
        tables[table_name] = t_record

    return tables


def parse_python_orm_models(content: str, rel_path: str) -> Dict[str, Dict[str, Any]]:
    tables: Dict[str, Dict[str, Any]] = {}
    try:
        tree = ast.parse(content, filename=rel_path)
    except SyntaxError:
        return tables

    orm_bases = {"Base", "Model", "DeclarativeBase", "SQLModel", "db.Model"}
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            base_names = []
            for b in node.bases:
                if isinstance(b, ast.Name):
                    base_names.append(b.id)
                elif isinstance(b, ast.Attribute):
                    base_names.append(f"{getattr(b.value, 'id', '')}.{b.attr}".strip("."))
            if not (set(base_names) & orm_bases):
                continue

            table_name = node.name.lower() + "s"
            columns: Dict[str, Dict[str, Any]] = {}
            pk_cols: List[str] = []
            fk_cols: List[str] = []
            indexes: List[str] = []

            for item in node.body:
                col_name: Optional[str] = None
                value_node: Optional[ast.AST] = None

                if isinstance(item, ast.Assign):
                    for t in item.targets:
                        if isinstance(t, ast.Name) and t.id == "__tablename__":
                            if isinstance(item.value, ast.Constant) and isinstance(item.value.value, str):
                                table_name = item.value.value
                        elif isinstance(t, ast.Name) and not t.id.startswith("_"):
                            col_name = t.id
                            value_node = item.value
                elif isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
                    if not item.target.id.startswith("_") and item.value is not None:
                        col_name = item.target.id
                        value_node = item.value

                if not col_name or not isinstance(value_node, ast.Call):
                    continue

                fn_dump = ast.dump(value_node.func)
                args_dump = " ".join(ast.dump(a) for a in value_node.args)
                if not any(k in fn_dump or k in args_dump for k in ("Column", "mapped_column", "Field", "CharField", "IntegerField", "ForeignKey")):
                    continue

                kw_constants: Dict[str, Any] = {}
                kw_names: Set[str] = set()
                for kw in value_node.keywords:
                    if kw.arg:
                        kw_names.add(kw.arg)
                        if isinstance(kw.value, ast.Constant):
                            kw_constants[kw.arg] = kw.value.value

                is_pk = bool(kw_constants.get("primary_key", False))
                is_nullable = bool(kw_constants.get("nullable", True)) and not is_pk
                has_def = ("default" in kw_names) or ("server_default" in kw_names)
                default_const = kw_constants.get("default")

                if is_pk:
                    pk_cols.append(col_name)
                if "ForeignKey" in args_dump or "foreign_key" in kw_names or col_name.endswith("_id"):
                    fk_cols.append(col_name)
                if bool(kw_constants.get("index", False)) or bool(kw_constants.get("unique", False)):
                    indexes.append(f"INDEX({col_name})")

                columns[col_name] = {
                    "type": "TEXT",
                    "nullable": is_nullable,
                    "has_default": has_def,
                    "default": repr(default_const) if default_const is not None else None
                }

            if columns:
                t_record = {
                    "table_name": table_name,
                    "source_file": rel_path,
                    "orm": "python_orm",
                    "columns": columns,
                    "primary_key": pk_cols,
                    "foreign_keys": fk_cols,
                    "indexes": indexes
                }
                t_record["table_sig"] = compute_table_sig(t_record)
                tables[table_name] = t_record

    return tables


def discover_all_tables(root: Path, all_files: List[str], dialect: str) -> Dict[str, Dict[str, Any]]:
    discovered: Dict[str, Dict[str, Any]] = {}
    for rel_path in all_files:
        fpath = root / rel_path
        if not fpath.exists() or fpath.stat().st_size > 2 * 1024 * 1024:
            continue
        content = fpath.read_text(encoding="utf-8", errors="replace")
        ext = fpath.suffix.lower()

        if ext == ".prisma":
            discovered.update(parse_prisma_models(content, rel_path, dialect))
        elif ext == ".sql":
            discovered.update(parse_raw_sql_tables(content, rel_path))
        elif ext in {".ts", ".js", ".mjs"} and any(k in content for k in ("pgTable", "mysqlTable", "sqliteTable")):
            discovered.update(parse_drizzle_tables(content, rel_path))
        elif ext == ".py":
            discovered.update(parse_python_orm_models(content, rel_path))

    return discovered


# ============================================================================
# SCHEMA DELTA CALCULATOR & SQL COMPILER
# ============================================================================
def compute_schema_delta(
    prev_tables: Dict[str, Dict[str, Any]],
    curr_tables: Dict[str, Dict[str, Any]]
) -> Dict[str, Any]:
    prev_names = set(prev_tables.keys())
    curr_names = set(curr_tables.keys())

    added_tables = sorted(curr_names - prev_names)
    removed_tables = sorted(prev_names - curr_names)
    modified_tables: Dict[str, Any] = {}

    for tname in sorted(prev_names & curr_names):
        p_tbl = prev_tables[tname]
        c_tbl = curr_tables[tname]
        if p_tbl.get("table_sig") == c_tbl.get("table_sig"):
            continue

        p_cols = p_tbl.get("columns", {})
        c_cols = c_tbl.get("columns", {})
        added_cols = sorted(set(c_cols.keys()) - set(p_cols.keys()))
        removed_cols = sorted(set(p_cols.keys()) - set(c_cols.keys()))
        altered_cols = [
            col for col in sorted(set(p_cols.keys()) & set(c_cols.keys()))
            if p_cols[col] != c_cols[col]
        ]

        if added_cols or removed_cols or altered_cols:
            modified_tables[tname] = {
                "source_file": c_tbl.get("source_file"),
                "added_columns": {col: c_cols[col] for col in added_cols},
                "removed_columns": {col: p_cols[col] for col in removed_cols},
                "altered_columns": {
                    col: {"from": p_cols[col], "to": c_cols[col]}
                    for col in altered_cols
                }
            }

    has_changes = bool(added_tables or removed_tables or modified_tables)
    return {
        "has_changes": has_changes,
        "added_tables": added_tables,
        "removed_tables": removed_tables,
        "modified_tables": modified_tables
    }


def compile_executable_sql(
    curr_tables: Dict[str, Dict[str, Any]],
    delta: Dict[str, Any],
    dialect: str,
    migration_name: str
) -> Dict[str, str]:
    """
    Compiles idempotent UP and DOWN (Rollback) SQL statements from schema delta
    (or full schema initialization if baseline is empty).
    """
    up_lines: List[str] = [
        "-- ============================================================================",
        f"-- Sentinel Mexico :: Executable Database Migration ({dialect.upper()})",
        f"-- Migration: {migration_name} | Generated: {utc_now_iso()}",
        "-- ============================================================================",
        "BEGIN;",
        ""
    ]
    down_lines: List[str] = [
        "-- ============================================================================",
        f"-- [DOWN / ROLLBACK] Safe Reversal Script ({dialect.upper()})",
        "-- ============================================================================",
        "-- BEGIN;"
    ]

    target_added_tables = delta.get("added_tables", [])
    if not delta.get("has_changes") and curr_tables:
        # If no delta vs ledger yet, compile full idempotent CREATE TABLE baseline
        target_added_tables = sorted(curr_tables.keys())

    # 1. Added Tables
    for tname in target_added_tables:
        t_info = curr_tables[tname]
        cols = t_info.get("columns", {})
        pks = t_info.get("primary_key", [])
        fks = t_info.get("foreign_keys", [])

        col_defs: List[str] = []
        for cname, cmeta in cols.items():
            ctype = cmeta.get("type", "TEXT")
            null_clause = "" if cmeta.get("nullable", True) else " NOT NULL"
            def_val = cmeta.get("default")
            def_clause = f" DEFAULT {def_val}" if def_val and def_val != "AUTOINCREMENT" else ""
            pk_inline = " PRIMARY KEY" if (len(pks) == 1 and cname == pks[0]) else ""
            col_defs.append(f"    {cname} {ctype}{pk_inline}{null_clause}{def_clause}")

        if len(pks) > 1:
            col_defs.append(f"    PRIMARY KEY ({', '.join(pks)})")

        up_lines.append(f"CREATE TABLE IF NOT EXISTS {tname} (")
        up_lines.append(",\n".join(col_defs))
        up_lines.append(");")

        # Auto-generate Foreign Key performance indexes
        for fk in fks:
            idx_name = f"idx_{tname}_{fk}"
            if dialect == "postgresql":
                up_lines.append(f"CREATE INDEX IF NOT EXISTS {idx_name} ON {tname} ({fk});")
            else:
                up_lines.append(f"CREATE INDEX {idx_name} ON {tname} ({fk});")
        up_lines.append("")
        down_lines.append(f"-- DROP TABLE IF EXISTS {tname};")

    # 2. Modified Tables (Added / Altered / Removed Columns)
    for tname, mod in delta.get("modified_tables", {}).items():
        for cname, cmeta in mod.get("added_columns", {}).items():
            ctype = cmeta.get("type", "TEXT")
            null_clause = "" if cmeta.get("nullable", True) else " NOT NULL"
            def_val = cmeta.get("default")
            if not cmeta.get("nullable", True) and not def_val:
                # Zero-downtime safety fallback default comment
                def_clause = " /* WARNING: Add DEFAULT value for existing rows */"
            else:
                def_clause = f" DEFAULT {def_val}" if def_val else ""

            if dialect == "postgresql":
                up_lines.append(f"ALTER TABLE {tname} ADD COLUMN IF NOT EXISTS {cname} {ctype}{null_clause}{def_clause};")
            else:
                up_lines.append(f"ALTER TABLE {tname} ADD COLUMN {cname} {ctype}{null_clause}{def_clause};")
            down_lines.append(f"-- ALTER TABLE {tname} DROP COLUMN IF EXISTS {cname};")

        for cname, alt in mod.get("altered_columns", {}).items():
            new_type = alt["to"].get("type", "TEXT")
            old_type = alt["from"].get("type", "TEXT")
            if dialect == "postgresql":
                up_lines.append(f"ALTER TABLE {tname} ALTER COLUMN {cname} TYPE {new_type};")
                down_lines.append(f"-- ALTER TABLE {tname} ALTER COLUMN {cname} TYPE {old_type};")
            else:
                up_lines.append(f"ALTER TABLE {tname} MODIFY COLUMN {cname} {new_type};")
                down_lines.append(f"-- ALTER TABLE {tname} MODIFY COLUMN {cname} {old_type};")

        for cname, old_meta in mod.get("removed_columns", {}).items():
            old_type = old_meta.get("type", "TEXT")
            up_lines.append(f"-- [DESTRUCTIVE GUARD: Confirm before uncommenting] ALTER TABLE {tname} DROP COLUMN {cname};")
            down_lines.append(f"-- ALTER TABLE {tname} ADD COLUMN {cname} {old_type};")
        up_lines.append("")

    # 3. Removed Tables (Gated behind comment for safety)
    for tname in delta.get("removed_tables", []):
        up_lines.append(f"-- [DESTRUCTIVE GUARD: Confirm before uncommenting] DROP TABLE IF EXISTS {tname};")
        down_lines.append(f"-- [RESTORE TABLE {tname} FROM BACKUP]")

    up_lines.append("COMMIT;")
    down_lines.append("-- COMMIT;")

    up_sql = "\n".join(up_lines)
    down_sql = "\n".join(down_lines)
    combined_md = (
        f"### 🗄️ SQL Ejecutable de Migración (`{dialect}` | `{migration_name}`)\n\n"
        f"```sql\n{up_sql}\n\n{down_sql}\n```"
    )
    return {
        "up_sql": up_sql,
        "down_sql": down_sql,
        "delivery_markdown": combined_md
    }


# ============================================================================
# 10-RULE DATABASE SECURITY & ZERO-DOWNTIME AUDITOR
# ============================================================================
def run_db_security_and_ddl_audit(
    root: Path,
    all_files: List[str],
    tables: Dict[str, Dict[str, Any]],
    delta: Dict[str, Any],
    dialect: str = "postgresql"
) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []
    tables_by_lower: Dict[str, Dict[str, Any]] = {k.lower(): v for k, v in tables.items()}

    # A. Structural Table & Schema Findings
    for tname, tinfo in tables.items():
        src_file = tinfo.get("source_file", "schema")
        pks = tinfo.get("primary_key", [])
        fks = tinfo.get("foreign_keys", [])
        indexes_str = " ".join(tinfo.get("indexes", [])).lower()
        cols = tinfo.get("columns", {})

        # Rule 1: Missing Primary Key
        if not pks and "id" not in cols:
            findings.append({
                "rule_code": "DB_MISSING_PRIMARY_KEY",
                "severity": "HIGH",
                "file": src_file,
                "table": tname,
                "detail": f"Table/Model `{tname}` is defined without a Primary Key (`PRIMARY KEY` / `@id`).",
                "remediation": f"Add an explicit primary key column (e.g. `id UUID PRIMARY KEY` or `id BIGSERIAL PRIMARY KEY`) to `{tname}`."
            })

        # Rule 2: Plaintext credential or PII column name
        for cname in cols:
            if cname.lower() in PLAINTEXT_SENSITIVE_COL_NAMES:
                findings.append({
                    "rule_code": "DB_PLAINTEXT_CREDENTIAL_OR_PII_COLUMN",
                    "severity": "HIGH",
                    "file": src_file,
                    "table": tname,
                    "detail": f"Column `{tname}.{cname}` suggests storing a raw password or sensitive PII in plaintext.",
                    "remediation": f"Store cryptographic hashes (`password_hash`) or field-level encrypted values (`encrypted_{cname}`) instead."
                })

        # Rule 3: Unindexed Foreign Keys (causes JOIN bottlenecks and lock contention)
        for fk in fks:
            if fk.lower() not in indexes_str and fk not in pks:
                findings.append({
                    "rule_code": "DB_UNINDEXED_FOREIGN_KEY",
                    "severity": "MEDIUM",
                    "file": src_file,
                    "table": tname,
                    "detail": f"Foreign key column `{tname}.{fk}` has no declared index.",
                    "remediation": f"Create an index on `{tname}({fk})` to prevent full-table scans and parent-delete lock contention."
                })

    # B. Delta Zero-Downtime Findings (Adding NOT NULL column to existing table without DEFAULT)
    for tname, mod in delta.get("modified_tables", {}).items():
        for cname, cmeta in mod.get("added_columns", {}).items():
            if not cmeta.get("nullable", True) and not cmeta.get("has_default", False):
                findings.append({
                    "rule_code": "DB_NOT_NULL_WITHOUT_DEFAULT",
                    "severity": "HIGH",
                    "file": mod.get("source_file", "schema"),
                    "table": tname,
                    "detail": f"Adding non-nullable column `{tname}.{cname}` (`NOT NULL`) without a `DEFAULT` value will fail on existing production rows.",
                    "remediation": "Provide a safe `DEFAULT` value or use a 3-step Expand-Backfill-Contract migration (add nullable -> backfill -> set NOT NULL)."
                })

    if delta.get("removed_tables") or any(m.get("removed_columns") for m in delta.get("modified_tables", {}).values()):
        findings.append({
            "rule_code": "DB_DESTRUCTIVE_SCHEMA_DROP_DETECTED",
            "severity": "CRITICAL",
            "file": ".agent/db-schema-ledger.json",
            "table": ",".join(delta.get("removed_tables", [])) or "modified_table",
            "detail": "Schema diff removes existing table(s) or column(s). Data loss risk in production.",
            "remediation": "Pause execution and request explicit human approval before running DROP TABLE or DROP COLUMN."
        })

    # C. Code & Raw SQL File Scanning
    for rel_path in all_files:
        fpath = root / rel_path
        if not fpath.exists() or fpath.stat().st_size > 2 * 1024 * 1024:
            continue
        content = fpath.read_text(encoding="utf-8", errors="replace")

        # Rule 4: Hardcoded DB Connection URIs with credentials
        for m in HARDCODED_DB_URI_RE.finditer(content):
            user_part = m.group(2)
            host_part = m.group(4)
            if host_part not in {"localhost", "127.0.0.1", "host"} and "user:password" not in m.group(0).lower():
                line_num = content[:m.start()].count("\n") + 1
                findings.append({
                    "rule_code": "DB_HARDCODED_CONNECTION_URI",
                    "severity": "CRITICAL",
                    "file": rel_path,
                    "line": line_num,
                    "detail": f"Hardcoded database connection string (`{m.group(1)}://{user_part}:***@...`) detected in source code.",
                    "remediation": "Move connection URI strictly to `DATABASE_URL` in `.env` and document placeholder in `.env.example`."
                })

        # Rule 5: Raw SQL string interpolation / SQLi sink
        for m in RAW_SQL_INTERPOLATION_RE.finditer(content):
            line_num = content[:m.start()].count("\n") + 1
            findings.append({
                "rule_code": "DB_RAW_SQL_INTERPOLATION",
                "severity": "CRITICAL",
                "file": rel_path,
                "line": line_num,
                "detail": "Dynamic SQL query constructed via string interpolation or concatenation (CWE-89 SQL Injection).",
                "remediation": "Use parameterized queries (`$1`, `?`, `:param`) or prepared ORM bindings."
            })

        if fpath.suffix.lower() == ".sql":
            clean_sql = strip_sql_comments_preserve_lines(content)

            # Rule 6: Destructive DDL in SQL file (comment-stripped)
            for m in DESTRUCTIVE_DDL_RE.finditer(clean_sql):
                line_num = clean_sql[:m.start()].count("\n") + 1
                findings.append({
                    "rule_code": "DB_DESTRUCTIVE_DDL_UNAPPROVED",
                    "severity": "CRITICAL",
                    "file": rel_path,
                    "line": line_num,
                    "detail": f"Destructive SQL statement `{m.group(0)}` detected in `{rel_path}`.",
                    "remediation": "Confirm database backup and obtain explicit human approval before executing destructive DDL."
                })

            # Rule 7: ALTER TABLE ADD COLUMN NOT NULL without DEFAULT in raw SQL
            for m in ADD_NOT_NULL_NO_DEFAULT_RE.finditer(clean_sql):
                line_num = clean_sql[:m.start()].count("\n") + 1
                findings.append({
                    "rule_code": "DB_NOT_NULL_WITHOUT_DEFAULT",
                    "severity": "HIGH",
                    "file": rel_path,
                    "line": line_num,
                    "detail": f"Raw SQL adds `NOT NULL` column `{m.group(1)}` without a `DEFAULT` clause.",
                    "remediation": "Add a `DEFAULT` clause or populate existing rows before setting `NOT NULL`."
                })

            # Rule 8: DELETE or UPDATE without WHERE clause
            for m in SQL_MUTATION_STMT_RE.finditer(clean_sql):
                stmt = m.group(0)
                if not re.search(r"\bWHERE\b", stmt, re.IGNORECASE):
                    line_num = clean_sql[:m.start()].count("\n") + 1
                    findings.append({
                        "rule_code": "DB_DELETE_OR_UPDATE_WITHOUT_WHERE",
                        "severity": "HIGH",
                        "file": rel_path,
                        "line": line_num,
                        "detail": "Unbounded `DELETE FROM` or `UPDATE` statement without a `WHERE` clause.",
                        "remediation": "Add an explicit `WHERE` filter to prevent full-table data wipe."
                    })

            # Rule 9: Soft delete (deleted_at) or multi-tenant (tenant_id) filter gap in DML queries
            for m in SQL_DML_STMT_RE.finditer(clean_sql):
                raw_tbl = (m.group(1) or m.group(2) or m.group(3) or "").split(".")[-1].lower()
                tinfo = tables_by_lower.get(raw_tbl)
                if not tinfo:
                    continue
                cols_lower = {c.lower() for c in tinfo.get("columns", {})}
                stmt_lower = m.group(0).lower()
                missing_filters = [
                    guard_col for guard_col in ("deleted_at", "tenant_id")
                    if guard_col in cols_lower and not re.search(rf"\b{guard_col}\b", stmt_lower)
                ]
                if missing_filters:
                    line_num = clean_sql[:m.start()].count("\n") + 1
                    findings.append({
                        "rule_code": "DB_SOFT_DELETE_OR_TENANT_FILTER_GAP",
                        "severity": "MEDIUM",
                        "file": rel_path,
                        "table": tinfo.get("table_name", raw_tbl),
                        "line": line_num,
                        "detail": f"SQL statement on `{tinfo.get('table_name', raw_tbl)}` omits isolation/lifecycle filter(s): {', '.join(missing_filters)}.",
                        "remediation": f"Include `{', '.join(missing_filters)}` in the `WHERE` predicate (or enforce RLS)."
                    })

            # Rule 10: Non-concurrent or non-idempotent CREATE INDEX
            for m in SQL_CREATE_INDEX_RE.finditer(clean_sql):
                stmt_upper = m.group(0).upper()
                missing_if_not_exists = "IF NOT EXISTS" not in stmt_upper
                missing_concurrently = (dialect == "postgresql") and ("CONCURRENTLY" not in stmt_upper)
                if missing_if_not_exists or missing_concurrently:
                    line_num = clean_sql[:m.start()].count("\n") + 1
                    findings.append({
                        "rule_code": "DB_NON_CONCURRENT_INDEX_ON_LARGE_TABLE",
                        "severity": "LOW",
                        "file": rel_path,
                        "line": line_num,
                        "detail": "CREATE INDEX statement lacks `CONCURRENTLY` (PostgreSQL) and/or `IF NOT EXISTS` guard.",
                        "remediation": (
                            "Use `CREATE INDEX CONCURRENTLY IF NOT EXISTS ...` (outside transaction blocks) in PostgreSQL."
                            if dialect == "postgresql"
                            else "Add `IF NOT EXISTS` to make index creation idempotent."
                        )
                    })

    return findings


def execute_db_audit_and_compile(
    root: Path,
    explicit_dialect: Optional[str] = None,
    compile_sql_flag: bool = False,
    migration_name: str = "schema_sync",
    snapshot_baseline: bool = False
) -> Tuple[Dict[str, Any], int]:
    ledger = load_db_ledger(root)
    all_files = collect_project_files(root)
    dialect = explicit_dialect or detect_project_dialect(root, all_files)

    curr_tables = discover_all_tables(root, all_files, dialect)
    prev_tables = ledger.get("tables", {})

    delta = compute_schema_delta(prev_tables, curr_tables)
    findings = run_db_security_and_ddl_audit(root, all_files, curr_tables, delta, dialect=dialect)

    compiled_sql_bundle: Optional[Dict[str, str]] = None
    migration_file_saved: Optional[str] = None

    if compile_sql_flag or delta["has_changes"]:
        clean_mig_name = re.sub(r"[^a-zA-Z0-9_]", "_", migration_name.strip().lower())
        compiled_sql_bundle = compile_executable_sql(curr_tables, delta, dialect, clean_mig_name)
        mig_dir = root / ".agent" / "migrations"
        mig_dir.mkdir(parents=True, exist_ok=True)
        ts_prefix = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        mig_path = mig_dir / f"{ts_prefix}_{clean_mig_name}.sql"
        mig_path.write_text(
            compiled_sql_bundle["up_sql"] + "\n\n" + compiled_sql_bundle["down_sql"] + "\n",
            encoding="utf-8"
        )
        migration_file_saved = mig_path.relative_to(root).as_posix()

    crit_high = [f for f in findings if f.get("severity") in {"CRITICAL", "HIGH"}]
    gate_verdict = "BLOCKED" if crit_high else ("PASSED_WITH_WARNINGS" if findings else "PASSED")

    now_iso = utc_now_iso()
    if snapshot_baseline or not prev_tables or gate_verdict != "BLOCKED":
        ledger["tables"] = curr_tables

    ledger["dialect"] = dialect
    ledger["db_gate"] = gate_verdict
    ledger["last_audited_at"] = now_iso
    ledger["schema_changed"] = delta["has_changes"]
    ledger["last_delta"] = delta
    if compiled_sql_bundle:
        ledger["latest_compiled_sql"] = {
            "migration_file": migration_file_saved,
            "up_sql": compiled_sql_bundle["up_sql"],
            "down_sql": compiled_sql_bundle["down_sql"],
            "delivery_markdown": compiled_sql_bundle["delivery_markdown"]
        }
    ledger["findings"] = findings[:30]
    ledger.setdefault("history", []).append({
        "timestamp": now_iso,
        "event": "DB_AUDIT",
        "dialect": dialect,
        "tables_count": len(curr_tables),
        "schema_changed": delta["has_changes"],
        "db_gate": gate_verdict
    })
    save_db_ledger(root, ledger)

    response_payload: Dict[str, Any] = {
        "repository": root.name,
        "audited_at": now_iso,
        "dialect": dialect,
        "db_gate": gate_verdict,
        "tables_discovered": len(curr_tables),
        "schema_changed": delta["has_changes"],
        "delta_summary": {
            "added_tables": delta["added_tables"],
            "removed_tables": delta["removed_tables"],
            "modified_tables": list(delta["modified_tables"].keys())
        },
        "findings_count": len(findings),
        "critical_or_high_count": len(crit_high),
        "findings": findings[:25],
        "mandatory_agent_directive": (
            "SCHEMA CHANGE DETECTED: You MUST include the complete executable `up_sql` and `down_sql` "
            "inside a ```sql block in your final response to the user (Clarity Override active)."
            if (delta["has_changes"] or compile_sql_flag) else
            "No structural schema diff detected."
        )
    }
    if compiled_sql_bundle:
        response_payload["migration_file"] = migration_file_saved
        response_payload["executable_sql"] = compiled_sql_bundle

    return response_payload, (1 if crit_high else 0)


def register_verified_query(root: Path, query_id: str, sql_template: str, description: str) -> Dict[str, Any]:
    """Stores a reusable parameterized query skill in .agent/db-schema-ledger.json."""
    if RAW_SQL_INTERPOLATION_RE.search(sql_template):
        return {
            "status": "error",
            "detail": "Query rejected: contains unparameterized string interpolation."
        }
    ledger = load_db_ledger(root)
    clean_id = re.sub(r"[^a-zA-Z0-9_\-]", "_", query_id.strip())
    ledger.setdefault("verified_queries", {})[clean_id] = {
        "query_id": clean_id,
        "description": description,
        "sql_template": sql_template.strip(),
        "registered_at": utc_now_iso()
    }
    save_db_ledger(root, ledger)
    return {
        "status": "query_registered",
        "query_id": clean_id,
        "total_verified_queries": len(ledger["verified_queries"])
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Database & SQL Migration Governor — Schema Diff, Zero-Downtime DDL Firewall & Executable SQL Compiler"
    )
    parser.add_argument("--root", type=str, default=".", help="Project root directory")
    parser.add_argument("--audit", action="store_true", help="Discover ORM/SQL tables, diff vs ledger, and run 10 DB security rules")
    parser.add_argument("--compile-sql", action="store_true", help="Compile idempotent UP + DOWN executable SQL from schema delta")
    parser.add_argument("--dialect", choices=["postgresql", "mysql", "sqlite"], help="Target SQL dialect (auto-detected if omitted)")
    parser.add_argument("--name", type=str, default="schema_sync", help="Migration label for --compile-sql")
    parser.add_argument("--snapshot-schema", action="store_true", help="Baseline current tables into .agent/db-schema-ledger.json")
    parser.add_argument("--register-query", action="store_true", help="Register a reusable parameterized query template in the ledger")
    parser.add_argument("--id", type=str, help="Query identifier for --register-query")
    parser.add_argument("--sql", type=str, help="Parameterized SQL statement for --register-query")
    parser.add_argument("--desc", type=str, default="Verified parameterized query", help="Description for --register-query")
    parser.add_argument("--status", action="store_true", help="Display current .agent/db-schema-ledger.json summary")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not root.exists():
        print(json.dumps({"error": f"Root directory not found: {root}"}), file=sys.stderr)
        return 1

    if args.status:
        ledger = load_db_ledger(root)
        print(json.dumps({
            "repository": ledger.get("repository"),
            "dialect": ledger.get("dialect"),
            "db_gate": ledger.get("db_gate"),
            "last_audited_at": ledger.get("last_audited_at"),
            "tables_tracked": len(ledger.get("tables", {})),
            "verified_queries_count": len(ledger.get("verified_queries", {})),
            "schema_changed": ledger.get("schema_changed")
        }, indent=2))
        return 0

    if args.register_query:
        if not args.id or not args.sql:
            print(json.dumps({"error": "--register-query requires --id <name> and --sql \"<parameterized_sql>\""}), file=sys.stderr)
            return 1
        res = register_verified_query(root, args.id, args.sql, args.desc)
        print(json.dumps(res, indent=2))
        return 0 if res.get("status") == "query_registered" else 1

    if args.audit or args.compile_sql or args.snapshot_schema:
        payload, code = execute_db_audit_and_compile(
            root=root,
            explicit_dialect=args.dialect,
            compile_sql_flag=args.compile_sql,
            migration_name=args.name,
            snapshot_baseline=args.snapshot_schema
        )
        print(json.dumps(payload, indent=2))
        return code

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
