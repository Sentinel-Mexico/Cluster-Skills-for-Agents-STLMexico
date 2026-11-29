# Spec Lock Governor (`spec-lock-governor`)

[![Version](https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge)](SKILL.md)
[![Standard](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge)](https://agentskills.io)
[![Category](https://img.shields.io/badge/Category-gobernanza-0EA5E9?style=for-the-badge)](../README.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../../LICENSE)

> 🌐 **Language / Idioma:** [English](README.md) | [Español](README.es.md)

Deterministic feature-freeze, AST/polyglot contract invariant locker, and control-plane shield (`v1.0.0`) preventing session amnesia and silent regressions during vibecoding workflows.

---

## Overview

`spec-lock-governor` freezes user-approved modules inside `.agent/spec-locks.json`. Under `interface` locks, agents can refactor internals or add new capabilities while being deterministically blocked from deleting public functions/classes, shrinking signatures, dropping HTTP routes or CLI flags, or breaking custom regex invariants. Under `strict` locks and `--shield-control-plane`, SHA-256 hashes guard critical files and agent instructions against unauthorized tampering.

---

## Key Capabilities

- **Interface Contract Freezing (`--lock --mode interface`):** Extracts public AST signatures (Python, TS/JS, Go, Rust, Shell), JSON keys, HTTP endpoints, and CLI `--flags` while verifying Liskov-safe backward compatibility.
- **Immutable Strict Locks (`--lock --mode strict`):** Enforces byte-for-byte SHA-256 immutability on approved files.
- **Regex Semantic Invariants (`--must-contain`, `--must-not-contain`):** Anchors critical patterns (e.g., `@require_auth`) on protected modules.
- **Control-Plane Shield (`--shield-control-plane`):** Auto-locks `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `.windsurfrules`, `catalog.schema.json`, and `scripts/validate-skills.sh`.
- **Pre-Flight Advisories & Post-Edit Gate (`--pre-flight`, `--verify`):** Cross-references `.agent/topology-index.json` 1-hop dependents before edits and blocks regressions before `vibe-verify-governor` or `semver-governor`.
- **Human-Gated Evolution (`--refresh-lock`, `--unlock`):** Requires explicit human approval with documented `--reason` before altering or releasing locked contracts.
- **24-Hour Self-Update Gate:** Includes [`scripts/check_update.py`](scripts/check_update.py) with local caching and silent offline fallback.

---

## Directory Structure

```text
spec-lock-governor/
├── SKILL.md                      # Canonical skill contract & human-gated unlock rules
├── README.md                     # Primary English documentation
├── README.es.md                  # Spanish mirror documentation
├── scripts/
│   ├── check_update.py           # 24h cached update check gate
│   └── spec_lock_engine.py       # Contract locker, AST verifier & control-plane shield
├── assets/                       # Local update cache & runtime assets directory
└── references/
    └── REFERENCE.md              # Signature compatibility arithmetic & error code catalog
```

---

## Usage & CLI Commands

```bash
# 0. Check for skill updates (Stage 0)
python3 skills/spec-lock-governor/scripts/check_update.py --soft

# 1. Shield repository control-plane files & freeze feature contracts
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --shield-control-plane
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . \
  --lock --feature "core-engine" --mode interface --files src/service.py --must-contain "@require_auth"

# 2. Check active lock constraints before editing
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --pre-flight src/service.py

# 3. Verify working tree against all active locks & inspect ledger
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --verify
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --status

# 4. Evolve or release a lock only after explicit user authorization
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --refresh-lock "core-engine" --reason "Approved param update"
```

---

## Installation

```bash
./scripts/install-skill.sh --skill spec-lock-governor --providers universal,antigravity,claude-code --scope project --method symlink --force
```

---

[← Skills Catalog](../README.md) · [Cluster Root](../../README.md) · [Contract (`SKILL.md`)](SKILL.md)
