---
name: spec-lock-governor
description: Deterministic feature-freeze, public-contract invariant locker, and anti-regression guardrail for vibecoding workflows. Locks AST function signatures, exported classes, API routes, CLI flags, regex invariants, and agent control-plane files inside .agent/spec-locks.json so subsequent prompt iterations never break or delete previously approved features.
license: MIT
compatibility: Claude Code, Antigravity, Cursor, Codex, Gemini CLI, GitHub Copilot, Windsurf (Python 3.10+, Git CLI)
metadata:
  author: Sentinel Mexico
  version: "1.0.0"
  repository: "https://github.com/Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico"
  skill-origin: "skills/spec-lock-governor"
  category: gobernanza
allowed-tools: Bash(python3:*) Bash(git:*) Read Write
---

# Spec Lock Governor (Contract Freezing & Anti-Regression Shield)

Prevent context amnesia and silent feature regressions across multi-turn vibecoding sessions. Once a user approves a feature, module, API contract, or architectural boundary, freeze its structural contract in `.agent/spec-locks.json`. Before and after subsequent edits, enforce deterministic contract verification so new features never cannibalize working code.

---

## Governing Invariants (Non-Negotiables)

1. **Pre-Flight Inspection Before Editing:** Before modifying existing files in an active project, run `spec_lock_engine.py --root . --pre-flight <files...>` to check whether any target file (or its 1-hop inbound dependents in `.agent/topology-index.json`) carries an active `interface` or `strict` lock.
2. **Contract Preservation (`interface` lock):** When editing a file governed by an `interface` lock, you may optimize internal implementation lines, fix bugs, or add **new** functions/routes, but you are **strictly forbidden** from:
   - Deleting any locked public function, class, method, or exported symbol.
   - Removing required positional/keyword parameters or reducing the minimum arity of a locked function signature.
   - Deleting or renaming locked HTTP endpoints (`GET`, `POST`, `PUT`, `DELETE`, `PATCH`) or CLI flags.
   - Violating any registered `must_contain` or `must_not_contain` regex invariant.
3. **Zero Edits on `strict` Locks & Control-Plane Files:** Files locked with `--mode strict` and agent control-plane configurations (`CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `.github/copilot-instructions.md`, `catalog.schema.json`, `scripts/validate-skills.sh`) cannot be modified without explicit human authorization and an `--unlock` or `--refresh-lock` operation.
4. **Human-Gated Unlocking Only:** Never run `--unlock` or `--refresh-lock` autonomously to bypass a verification failure. If a user's new request genuinely requires breaking a locked contract, explain the conflict and ask for explicit confirmation first.

---

## Stage 0: Version Freshness Gate (24-Hour Cache)

At session start, verify whether an updated version of `spec-lock-governor` is available in the official Sentinel Mexico cluster:

```bash
python3 skills/spec-lock-governor/scripts/check_update.py --soft
```
*(Adjust the script prefix if executing from `.agents/skills/` or `.agent/skills/`).*

---

## Stage 1: Locking Approved Features & Contracts (`--lock`)

Whenever the user confirms a feature works ("login is ready", "lock the billing service", "freeze the database schema"), anchor its contract in `.agent/spec-locks.json`:

```bash
# 1. Interface Contract Lock (Default): freezes public AST signatures, exports, routes, and CLI flags
#    while allowing internal bugfixes and additive changes
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . \
  --lock --feature "auth-session-flow" --mode interface \
  --files src/auth/service.py src/auth/routes.py \
  --must-contain "@require_auth"

# 2. Strict Byte-Level Lock: freezes exact SHA-256 file hash (zero edits allowed)
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . \
  --lock --feature "core-schema-v1" --mode strict \
  --files catalog.schema.json

# 3. Enable Control-Plane Shield: auto-locks agent harness & governance files present in repo
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --shield-control-plane
```

---

## Stage 2: Pre-Flight Impact Check Before New Vibecoding Edits (`--pre-flight`)

Before modifying existing files to fulfill a new prompt, query their lock constraints:

```bash
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . \
  --pre-flight src/auth/service.py
```
- Returns all locked symbols, required signatures, routes, and invariants on the target files, plus any locked 1-hop inbound dependents from `.agent/topology-index.json`.

---

## Stage 3: Post-Edit Contract Verification Gate (`--verify`)

After applying code changes (and before running `semver-governor` or `git-push-governor`), verify that zero locked contracts were violated:

```bash
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --verify
```

### Deterministic Error Codes Emitted by `--verify`:
- **`STRICT_HASH_MISMATCH` (`CRITICAL`)**: A file locked in `strict` mode was modified or deleted.
- **`CONTROL_PLANE_TAMPERED` (`CRITICAL`)**: An agent configuration or governance file (`CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `catalog.schema.json`) was altered without authorization.
- **`LOCKED_FILE_DELETED` (`CRITICAL`)**: A file protected by an `interface` lock was removed.
- **`SYMBOL_DELETED` (`HIGH`)**: A locked public function, class, or exported variable was removed.
- **`SIGNATURE_BROKEN` (`HIGH`)**: Required parameters were removed or minimum arity changed on a locked function/method.
- **`ROUTE_OR_FLAG_REMOVED` (`HIGH`)**: A locked HTTP endpoint or CLI flag (`--flag`) disappeared.
- **`INVARIANT_VIOLATED` (`HIGH`)**: A `must_contain` pattern was removed or a `must_not_contain` pattern was introduced.

---

## Stage 4: Human-Approved Contract Evolution (`--refresh-lock` / `--unlock`)

If `--verify` fails with exit code `1`:
1. **Unintentional Regression:** Restore the broken signature, route, or symbol immediately so the existing contract remains satisfied alongside your new changes.
2. **Intentional Breaking Change Requested by User:** Present the exact contract violation to the user and ask for confirmation. Only after explicit human approval, update or release the lock:
   ```bash
   # Re-baseline an interface lock after a user-approved breaking change
   python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . \
     --refresh-lock "auth-session-flow" --reason "User approved adding mandatory tenant_id param"

   # Completely remove a feature lock
   python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . \
     --unlock "auth-session-flow" --reason "User requested deprecating legacy auth module"
   ```

---

## Quick CLI Reference

| Command | Action |
| :--- | :--- |
| `spec_lock_engine.py --root . --status` | Show active feature locks, protected symbols count, and gate status |
| `spec_lock_engine.py --root . --shield-control-plane` | Auto-lock workspace control-plane files (`AGENTS.md`, `CLAUDE.md`, schemas) |
| `spec_lock_engine.py --root . --lock --feature "<id>" --files ...` | Freeze public contracts (`interface`) or SHA-256 hash (`strict`) |
| `spec_lock_engine.py --root . --pre-flight <files...>` | Inspect locked symbols & invariants before editing files |
| `spec_lock_engine.py --root . --verify` | Verify working tree against all active locks in `.agent/spec-locks.json` |
| `spec_lock_engine.py --root . --refresh-lock "<id>" --reason "..."` | Re-snapshot a feature lock after human-approved contract evolution |
| `spec_lock_engine.py --root . --unlock "<id>" --reason "..."` | Remove a feature lock after explicit human authorization |

Consult `references/REFERENCE.md` for AST signature compatibility mathematics, ContractSkill error localization, and `.agent/spec-locks.json` schema details.
