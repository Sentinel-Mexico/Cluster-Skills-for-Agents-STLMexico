# Token Economy Governor (`token-economy-governor`)

[![Version](https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge)](SKILL.md)
[![Standard](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge)](https://agentskills.io)
[![Category](https://img.shields.io/badge/Category-gobernanza-0EA5E9?style=for-the-badge)](../README.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../../LICENSE)

> 🌐 **Language / Idioma:** [English](README.md) | [Español](README.es.md)

Bidirectional input and output token budget governor (`v1.0.0`) powered by incremental topological dependency indexing, recoverable command-output digesting, and dense output profiles.

---

## Overview

`token-economy-governor` eliminates blind full-repository scanning and verbose command-output bloat. Using `economy_engine.py`, it constructs and incrementally patches `.agent/TOPOLOGY_MATRIX.md` and `.agent/topology-index.json` in $O(\Delta)$ per changed file, stores noisy stdout logs inside a recoverable local vault (`--exec-digest` / `--restore`), compacts instruction files (`--shrink-doc`), and shapes agent responses (`--profile`).

---

## Key Capabilities

- **Incremental Topology Mind Map (`--ensure`, `--sync`):** Detects modified files via fast content/tree signatures and updates cross-file symbol dependency maps in $O(\Delta)$.
- **Targeted Subgraph Querying (`--query`):** Extracts only direct callers/callees at controlled `--depth` around a target file before editing.
- **Recoverable Command Digest Vault (`--exec-digest`, `--restore`):** Captures verbose test/build logs in full on disk while returning concise token-bounded summaries to the agent.
- **Instruction Compaction (`--shrink-doc`):** Audits and streamlines markdown contracts to reduce recurring input context cost.
- **Output Syntax Profiles (`--profile`):** Enforces concise telegraphic reporting formats for engineering workflows.

---

## Directory Structure

```text
token-economy-governor/
├── SKILL.md                      # Canonical skill contract & bidirectional rules
├── README.md                     # Primary English documentation
├── README.es.md                  # Spanish mirror documentation
├── scripts/
│   └── economy_engine.py         # Incremental DSM topology, vault & compaction engine
└── references/
    └── REFERENCE.md              # Topology schema, vault protocol & output profiles
```

---

## Usage & CLI Commands

```bash
# 1. Ensure or incrementally synchronize repository topology map
python3 skills/token-economy-governor/scripts/economy_engine.py --root . --ensure
python3 skills/token-economy-governor/scripts/economy_engine.py --root . --sync

# 2. Query dependency subgraph for a specific module
python3 skills/token-economy-governor/scripts/economy_engine.py --root . --query --target scripts/install-skill.sh --depth 2

# 3. Execute noisy command through the recoverable digest vault
python3 skills/token-economy-governor/scripts/economy_engine.py --root . --exec-digest "bash ./scripts/validate-skills.sh"

# 4. Inspect compacted doc recommendations or output profiles
python3 skills/token-economy-governor/scripts/economy_engine.py --profile
```

---

## Installation

```bash
./scripts/install-skill.sh --skill token-economy-governor --providers universal,antigravity,claude-code --scope project --method symlink --force
```

---

[← Skills Catalog](../README.md) · [Cluster Root](../../README.md) · [Contract (`SKILL.md`)](SKILL.md)
