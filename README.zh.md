# Sentinel Mexico · 官方 Agent Skills 集群

[![Version](https://img.shields.io/badge/version-2.20.0-blue?style=for-the-badge)](package.json)
[![AgentSkills](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge&logo=sparkles&logoColor=white)](https://agentskills.io)
[![NodeJS](https://img.shields.io/badge/Node.js-v20+-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Bash](https://img.shields.io/badge/Shell-Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)](LICENSE)

> 🌐 **Language / Idioma / Langue / Язык / 语言:** [English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [中文](README.zh.md)

由 **Sentinel Mexico** 基于开放标准 [agentskills.io](https://agentskills.io) 打造的官方 **Agent Skills** 集群。本仓库为跨 30+ AI 编程运行时提供 *Code-as-Skill* 确定性能力，涵盖精工网页设计、SEO/AEO/GEO 内容架构、Token 预算治理、SemVer 自动化发布、多清单版本同步、i18n 对齐与规范化项目文档。

---

## 概览

当 AI 编程代理被迫在多轮推理中手动处理重复解析、版本计算、多语言对齐或 UI 质量门禁时，不仅浪费上下文 Token，还极易产生漂移。本集群将精炼的 `SKILL.md` 契约（<500 行）与零外部依赖的 Python 3 确定性引擎（`scripts/`）以及按需加载的技术参考手册（`references/`）相结合，从根本上解决该问题。

目录中的每项 skill 都遵循渐进式披露、确定性 JSON 裁决以及基于 [`catalog.json`](catalog.json) 与 [`catalog.schema.json`](catalog.schema.json) 的严格架构校验，使 Sentinel Mexico 内外团队都能在 Antigravity、Claude Code、Cursor、Codex、Gemini CLI、GitHub Copilot 和 Windsurf 中快速部署标准化工作流。

---

## 核心特性

- ***Code-as-Skill* 确定性：** 繁重的检查、AST/正则扫描、SemVer 版本计算和 JSON-LD 验证全部在 Python 3 标准库脚本中执行，避免消耗昂贵的 LLM 推理循环。
- **机器可读注册表：** 所有 skills 和分类均记录在 [`catalog.json`](catalog.json) 中，通过 [`catalog.schema.json`](catalog.schema.json) 验证，并在 [`skills/README.zh.md`](skills/README.zh.md) 中建立索引。
- **24 小时更新检查门禁：** 治理类 skills 内置确定性的 `check_update.py` 运行器，支持本地缓存与离线静默回退。
- **跨平台一键部署：** [`scripts/install-skill.sh`](scripts/install-skill.sh) 可通过软链接或复制将 skills 部署到 40+ 工具目标路径，并自动对 `.agents/skills/` 去重。
- **规范 Skills 目录（17 项活跃 Skill）：**

| Skill | 分类 | 版本 | 用途 |
| :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](skills/api-mcp-cli-architect/README.zh.md) ([SKILL](skills/api-mcp-cli-architect/SKILL.md)) | `arquitectura` | `1.2.0` | 多语言六边形传输脚手架（`--lang python\|ts\|js\|go\|rust`）、21 项安全审计器、`/llms.txt`/`.md` 文档可达性检测（`--reach-doc`）及缺失 MCP 客户端发现（`--check-mcp-reach`）。 |
| [`artisan-web-design`](skills/artisan-web-design/README.zh.md) ([SKILL](skills/artisan-web-design/SKILL.md)) | `diseno` | `1.2.0` | 反 AI 模板化网页设计，支持可选原型（`--archetype custom`、`--brand-override`）、UI 库/字体自由、OKLCH/现代 Web API、16:9 HTML 演示文稿及防 Zip-Bomb/Zip-Slip 的 `.pptx` 转换器。 |
| [`backend-core-governor`](skills/backend-core-governor/README.zh.md) ([SKILL](skills/backend-core-governor/SKILL.md)) | `arquitectura` | `1.1.0` | 多语言后端核心治理器（Python、TS/JS、Go、Rust、C#、Java、Kotlin、Dart、Swift、Elixir、C/C++、Zig），支持可选 `--arch-style`、`.env.example` 对齐、反 Mock 清理与 `.agent/backend-ledger.json`。 |
| [`cluster-sync-governor`](skills/cluster-sync-governor/README.zh.md) ([SKILL](skills/cluster-sync-governor/SKILL.md)) | `gobernanza` | `1.1.0` | 集群目录版本对账（`--reconcile-catalog --auto-fix`）、多语言 README 文档对齐审计（`--verify-bilingual-docs`）及语义触发冲突检查器（`--audit-triggers`）。 |
| [`db-migration-governor`](skills/db-migration-governor/README.zh.md) ([SKILL](skills/db-migration-governor/SKILL.md)) | `arquitectura` | `1.1.0` | 多引擎 SQL 与 NoSQL 模式治理器（`--dialect`），通过 `.agent/project-blueprint.json` 选择 `--id-strategy`、`--delete-policy` 与 `--tenancy-policy`，内置零停机 DDL 防火墙与可执行的 `UP`/`ROLLBACK` 方案。 |
| [`git-push-governor`](skills/git-push-governor/README.zh.md) ([SKILL](skills/git-push-governor/SKILL.md)) | `gobernanza` | `2.1.0` | 交互式 Git 推送协调器与大小写不敏感的双变更日志（`CHANGELOG.md`/`CHANGELOG-dev.md`）幂等同步器，联动 `.agent/semver-ledger.json`。 |
| [`i18n-governor`](skills/i18n-governor/README.zh.md) ([SKILL](skills/i18n-governor/SKILL.md)) | `localizacion` | `2.1.0` | 通用国际化治理器：支持任意 `--source-locale`、`.agent/project-blueprint.json` `custom_brand_terms` 白名单、51 种语言 + BCP-47 目录、`/locale/` 规范化及 100% 对齐审计。 |
| [`project-architect-governor`](skills/project-architect-governor/README.zh.md) ([SKILL](skills/project-architect-governor/SKILL.md)) | `arquitectura` | `2.1.0` | 多端项目架构师与 `grill-me` 访谈器，由 `.agent/project-blueprint.json` 驱动，支持可选 `brand_profile`、多语言 `tech_stack`、按需 `enabled_capabilities` 与大小写不敏感的根目录文档。 |
| [`readme-generator`](skills/readme-generator/README.zh.md) ([SKILL](skills/readme-generator/SKILL.md)) | `documentacion` | `2.1.0` | 多语言 README 生成器，从 `.agent/project-blueprint.json` 和 `LICENSE` 动态解析作者、品牌与许可证，集成 `for-the-badge` Shields.io、5 次变更节奏与 `--verify`。 |
| [`sec-perf-governor`](skills/sec-perf-governor/README.zh.md) ([SKILL](skills/sec-perf-governor/SKILL.md)) | `seguridad` | `1.1.0` | 多语言安全与性能治理器（28 种扩展名），具备上下文感知运行画像（`--runtime-context`）、增量台账（`.agent/sec-perf-ledger.json`）、三态裁决、UX 不变量与审批门禁。 |
| [`semver-governor`](skills/semver-governor/README.zh.md) ([SKILL](skills/semver-governor/SKILL.md)) | `gobernanza` | `2.1.0` | 多语言 SemVer 2.0.0 引擎（`pyproject.toml`、`Cargo.toml`、`pubspec.yaml`、`composer.json`、`version.txt`、`.agent/semver-ledger.json`），无需强制 `package.json`，具备 `git diff` 影响分析与回滚。 |
| [`seo-aeo-geo-content-architect`](skills/seo-aeo-geo-content-architect/README.zh.md) ([SKILL](skills/seo-aeo-geo-content-architect/SKILL.md)) | `contenido` | `1.1.0` | SEO、AEO 与 GEO 内容架构师，支持可选 AI 可见性（`--visibility-policy`）、`--tone-profile`、RAG 分块检查、GEO-bench 密度规则、JSON-LD `@graph` 校验器与 `robots.txt`/`llms.txt` 治理。 |
| [`spec-lock-governor`](skills/spec-lock-governor/README.zh.md) ([SKILL](skills/spec-lock-governor/SKILL.md)) | `gobernanza` | `1.1.0` | 功能冻结、AST/多语言契约不变量锁定、ADR 决策记录（`--record-adr`）、跨会话交接编译器（`.agent/CONTEXT_HANDOFF.md`）与控制平面护盾。 |
| [`theme-style-governor`](skills/theme-style-governor/README.zh.md) ([SKILL](skills/theme-style-governor/SKILL.md)) | `diseno` | `2.2.0` | 通用视觉架构（`styles/` 或 `themes/`），支持可选 `--theme-policy`（`dual-os\|dark-only\|light-only\|multi-theme`）、WCAG AA 对比度、零硬编码与响应式扫描以及 60fps Zero-CLS 动效（`--scan-motion`）。 |
| [`token-economy-governor`](skills/token-economy-governor/README.zh.md) ([SKILL](skills/token-economy-governor/SKILL.md)) | `gobernanza` | `1.4.0` | 双向 Token 治理器，用于增量 DSM 拓扑图、持久化 AST CodeLedger 与 `--read-symbol`、SHA-256 隔离脚本委派、`--handoff`/`--resume` 与 `--turn-summary`。 |
| [`version-sync`](skills/version-sync/README.zh.md) ([SKILL](skills/version-sync/SKILL.md)) | `automatizacion` | `2.1.0` | 通用多语言版本同步器，连接 `.agent/semver-ledger.json`、`pubspec.yaml`、`pyproject.toml`、`Cargo.toml`、`composer.json` 和 `version.txt`，同时保护历史变更日志与 lockfile。 |
| [`vibe-verify-governor`](skills/vibe-verify-governor/README.zh.md) ([SKILL](skills/vibe-verify-governor/SKILL.md)) | `calidad` | `1.4.0` | `shell=False` 运行时验证门禁、Anti-Slop 防火墙、严格 `ub-mode`（`--ub-gate`、`CRAP < 10`、`--mutate-check`）、多语言 TDD（Python、TS/JS、Go、Rust）、`--smoke-build`、灵活 E2E（Playwright、Cypress、`--e2e-cmd`）与熔断器。 |

---

## 架构与安全

```mermaid
flowchart TD
    Agent["AI 编程代理 (Antigravity / Claude Code / Cursor)"] --> TokenGov["token-economy-governor (DSM 拓扑与 CodeLedger)"]
    TokenGov --> ArchGov["project-architect-governor (.agent/project-blueprint.json)"]
    ArchGov --> SpecLock["spec-lock-governor (契约冻结与防回归)"]
    SpecLock --> Domain["领域构建器 (artisan-web-design / theme-style-governor / backend-core / db-migration / api-mcp-cli / seo-aeo-geo / i18n)"]
    Domain --> Verify["vibe-verify-governor (shell=False 门禁与熔断器)"]
    Domain --> SecPerf["sec-perf-governor (增量安全与性能审计)"]
    Verify --> Semver["semver-governor (.agent/semver-ledger.json)"]
    SecPerf --> Semver
    Semver --> Sync["version-sync (--verify / --sync)"]
    Semver --> Readme["readme-generator (5 次变更节奏与 --verify)"]
    Sync --> Push["git-push-governor (原子提交与推送)"]
    Readme --> Push
    ClusterSync["cluster-sync-governor (--reconcile-catalog 与 --audit-triggers)"] -. "17 项 Skill 对齐与触发防护" .-> Catalog["catalog.json 与 skills/*/SKILL.md"]
    Validate["scripts/validate-skills.sh"] -. "Schema 与行数门禁" .-> Catalog
```

- **零外部依赖：** 所有脚本均仅运行于 Python 3 标准库与 POSIX Bash，彻底消除运行时第三方供应链风险。
- **零凭据硬编码与文件保护：** 自动化引擎会自动跳过 `.git/`、`node_modules/`、lockfile 和历史变更日志以防止破坏性编辑，同时过滤二进制文件（`\x00`）与超大文件（`>2 MB`）。
- **验证门禁：** [`scripts/validate-skills.sh`](scripts/validate-skills.sh) 强制校验 `<500` 行上限、`kebab-case` 命名一致、`MIT` 许可证声明、单层子目录深度以及与 [`catalog.schema.json`](catalog.schema.json) 的 JSON Schema 一致性。

---

## 仓库结构

```text
Cluster-Skills-for-Agents-STLMexico/
├── scripts/
│   ├── install-skill.sh
│   └── validate-skills.sh
├── skills/
│   ├── api-mcp-cli-architect/
│   ├── artisan-web-design/
│   ├── backend-core-governor/
│   ├── cluster-sync-governor/
│   ├── db-migration-governor/
│   ├── git-push-governor/
│   ├── i18n-governor/
│   ├── project-architect-governor/
│   ├── readme-generator/
│   ├── sec-perf-governor/
│   ├── semver-governor/
│   ├── seo-aeo-geo-content-architect/
│   ├── spec-lock-governor/
│   ├── theme-style-governor/
│   ├── token-economy-governor/
│   ├── version-sync/
│   ├── vibe-verify-governor/
│   ├── README.md
│   ├── README.es.md
│   ├── README.fr.md
│   ├── README.ru.md
│   └── README.zh.md
├── templates/
│   └── skill-template/
├── catalog.json
├── catalog.schema.json
├── CHANGELOG.md
├── LICENSE
├── package.json
├── README.md
├── README.es.md
├── README.fr.md
├── README.ru.md
├── README.zh.md
└── version.txt
```

---

## 快速开始与安装

### 前置条件
- `Python 3.10+`
- `Git` CLI
- `Bash`（Linux/macOS/WSL）或 Node.js（`npx skills`）用于远程安装

### 本地验证与部署

```bash
# 1. 克隆 Sentinel Mexico 官方集群仓库
git clone https://github.com/Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico.git
cd Cluster-Skills-for-Agents-STLMexico

# 2. 校验所有 SKILL.md 契约与 catalog.json Schema
bash ./scripts/validate-skills.sh

# 3. 通过软链接将指定 skill（或 'all'）安装到项目目标目录
./scripts/install-skill.sh \
  --skill all \
  --providers universal,antigravity,claude-code \
  --scope project \
  --method symlink \
  --force
```

### 远程直接安装

```bash
# 项目级范围
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <skill-name>

# 全局用户级范围
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <skill-name> -g
```

### 各工具目标路径

| 提供方 | 项目级路径 | 用户级路径 |
| :--- | :--- | :--- |
| **Universal (`.agents`)** | `.agents/skills/<skill-name>/` | `~/.config/agents/skills/<skill-name>/` |
| **Antigravity** | `.agent/skills/<skill-name>/` | `~/.gemini/antigravity/skills/<skill-name>/` |
| **Claude Code** | `.claude/skills/<skill-name>/` | `~/.claude/skills/<skill-name>/` |
| **Cursor** | `.agents/skills/<skill-name>/` | `~/.cursor/skills/<skill-name>/` |

---

## 技术栈

| 层级 | 技术选型 |
| :--- | :--- |
| **Skill 规范** | `agentskills.io` YAML Frontmatter + Markdown 契约 |
| **确定性引擎** | Python 3.10+（标准库：`ast`、`re`、`json`、`urllib`、`hashlib`、`subprocess`） |
| **自动化与脚本工具** | POSIX Bash（`install-skill.sh`、`validate-skills.sh`） |
| **元数据与 Schema** | JSON Schema Draft 2020-12（`catalog.schema.json`）、`package.json`、`version.txt` |
| **图表与徽章** | Mermaid（`flowchart`）、Shields.io（`style=for-the-badge`） |

---

## 文档与变更日志

- **英文主文档：** [`README.md`](README.md)
- **多语言镜像：** [`README.es.md`](README.es.md) · [`README.fr.md`](README.fr.md) · [`README.ru.md`](README.ru.md)
- **Skills 目录索引：** [`skills/README.zh.md`](skills/README.zh.md)
- **机器注册表与 Schema：** [`catalog.json`](catalog.json) 与 [`catalog.schema.json`](catalog.schema.json)
- **Skill 基础模板：** [`templates/skill-template/SKILL.md`](templates/skill-template/SKILL.md)
- **发布历史：** [`CHANGELOG.md`](CHANGELOG.md)

---

## 贡献指南

1. 从规范模板初始化新的 skill：
   ```bash
   cp -r templates/skill-template skills/<my-skill-name>
   ```
2. 将 `SKILL.md` 控制在 `500` 行以内，保持 `name` 与 `kebab-case` 目录名一致，将 `author` 署名设为 `Sentinel Mexico`，并将详尽手册放入 `references/`。
3. 在 [`catalog.json`](catalog.json) 与 [`skills/README.zh.md`](skills/README.zh.md) 中注册该 skill。
4. 在向 `main` 提交 Pull Request 前运行 `bash ./scripts/validate-skills.sh`。

---

## 许可证

本项目基于 **MIT 许可证** 开源 — 完整条款请参阅 [`LICENSE`](LICENSE)。由 **Sentinel Mexico** 维护。
