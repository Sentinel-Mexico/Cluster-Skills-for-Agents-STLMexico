# Vibe Verify Governor (`vibe-verify-governor`)

[![Version](https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge)](SKILL.md)
[![Standard](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge)](https://agentskills.io)
[![Category](https://img.shields.io/badge/Category-calidad-0EA5E9?style=for-the-badge)](../README.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../../LICENSE)

> 🌐 **Language / Idioma:** [English](README.md) | [Español](README.es.md)

Deterministic runtime verification gate, anti-hallucination code firewall, blast-radius syntax/type compiler, and circuit-breaker rollback governor (`v1.0.0`) for high-velocity vibecoding workflows.

---

## Overview

`vibe-verify-governor` closes the gap between implementation Domain Skills and `semver-governor`. Before any release or completion claim is accepted, it takes non-destructive Git shadow snapshots (`--snapshot`), scans edited files for AI-truncated placeholders, merge conflicts, debuggers, and high-entropy secrets (`--audit-slop`), compiles both modified files and their 1-hop inbound dependents from `.agent/topology-index.json` (`--verify`), executes timeout-guarded test suites archived in `.agent/recovery-vault/` (`--test-cmd`), and trips an `OPEN` circuit breaker whenever bug-fix loops repeat.

---

## Key Capabilities

- **Pre-Flight Shadow Snapshots (`--snapshot`):** Records immutable `git stash create` checkpoints in `.agent/verify-ledger.json` without mutating branch history.
- **Anti-Slop & Security Firewall (`--audit-slop`):** Blocks lazy LLM ellipsis truncation, unimplemented agent stubs, Git conflict markers, leftover `debugger`/`breakpoint()` calls, broken local imports, and high-entropy credentials ($H \ge 3.65$).
- **Blast-Radius Polyglot Verification (`--verify`):** Cross-references `.agent/topology-index.json` (`in<-` dependents) and validates Python (`ast` + `py_compile`), JSON (`json.loads`), POSIX Bash (`bash -n`), Node JS (`node --check`), TypeScript (`tsc --noEmit`), and Rust (`cargo check`).
- **Sandboxed Test Runner (`--test-cmd`, `--timeout`):** Filters destructive shell commands, strips sensitive env vars, enforces strict timeouts, and archives raw logs in `.agent/recovery-vault/`.
- **Anti-Death-Spiral Circuit Breaker (`--rollback`, `--reset-circuit`):** Automatically opens after 2 identical consecutive error fingerprints or 3 consecutive failures, forcing snapshot rollback or root-cause analysis.
- **24-Hour Self-Update Gate:** Includes [`scripts/check_update.py`](scripts/check_update.py) with local caching and offline fallback.

---

## Directory Structure

```text
vibe-verify-governor/
├── SKILL.md                      # Canonical skill contract & verification protocol
├── README.md                     # Primary English documentation
├── README.es.md                  # Spanish mirror documentation
├── scripts/
│   ├── check_update.py           # 24h cached update check gate
│   └── verify_engine.py          # Deterministic firewall, compiler, sandbox & circuit breaker
├── assets/                       # Local update cache & runtime assets directory
└── references/
    └── REFERENCE.md              # Formal contract, circuit breaker & security specification
```

---

## Usage & CLI Commands

```bash
# 0. Check for skill updates (Stage 0)
python3 skills/vibe-verify-governor/scripts/check_update.py --soft

# 1. Capture a non-destructive pre-edit snapshot
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --snapshot "pre-feature-checkpoint"

# 2. Run static anti-slop & secret firewall only
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --audit-slop

# 3. Run full polyglot compile + blast-radius + sandboxed test gate
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --verify --test-cmd "bash ./scripts/validate-skills.sh"

# 4. Roll back to last clean snapshot or inspect/reset circuit breaker
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --status
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --rollback
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --reset-circuit --reason "Root cause resolved"
```

---

## Installation

```bash
./scripts/install-skill.sh --skill vibe-verify-governor --providers universal,antigravity,claude-code --scope project --method symlink --force
```

---

[← Skills Catalog](../README.md) · [Cluster Root](../../README.md) · [Contract (`SKILL.md`)](SKILL.md)
