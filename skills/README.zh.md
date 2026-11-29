# Sentinel Mexico · Skills 目录

> 🌐 **Language / Idioma / Langue / Язык / 语言:** [English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [中文](README.zh.md)

本目录收录由 **Sentinel Mexico** 团队基于开放标准 [agentskills.io](https://agentskills.io/specification) 构建的官方 **Agent Skills**。每项 skill 均位于独立的子目录（`skills/<skill-name>/`）中，并与主注册表 [`../catalog.json`](../catalog.json) 保持同步。

---

## 已注册 Skills（17 项活跃 Skill）

| Skill | 分类 | 版本 | 状态 | 文档 | 描述 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](api-mcp-cli-architect/README.zh.md) | `arquitectura` | `1.2.0` | `active` | [`SKILL.md`](api-mcp-cli-architect/SKILL.md) | 多语言六边形传输架构师（`--lang python\|ts\|js\|go\|rust`）、安全优先脚手架、21 项协议安全审计器、外部 `/llms.txt`/`.md` 文档可达性检测（`--reach-doc`）以及缺失 MCP 客户端发现（`--check-mcp-reach`）。 |
| [`artisan-web-design`](artisan-web-design/README.zh.md) | `diseno` | `1.2.0` | `active` | [`SKILL.md`](artisan-web-design/SKILL.md) | 反 AI 模板化网页设计系统：支持可选美学原型（`--archetype custom`、`--brand-override`）、UI 库与字体自由选择、OKLCH/现代 Web API、19 项反套路信号防火墙、16:9 HTML 幻灯片及防 Zip-Bomb/Zip-Slip 的 `.pptx` 转换器。 |
| [`backend-core-governor`](backend-core-governor/README.zh.md) | `arquitectura` | `1.1.0` | `active` | [`SKILL.md`](backend-core-governor/SKILL.md) | 多语言后端核心治理器（Python、TS/JS、Go、Rust、C#、Java、Kotlin、Dart、Swift、Elixir、C/C++、Zig），支持可选 `--arch-style`、100% `.env.example` 对齐、反 Mock 清理及 `.agent/backend-ledger.json` 握手。 |
| [`cluster-sync-governor`](cluster-sync-governor/README.zh.md) | `gobernanza` | `1.1.0` | `active` | [`SKILL.md`](cluster-sync-governor/SKILL.md) | 集群目录版本对账（`--reconcile-catalog --auto-fix`）、多语言 README 文档一致性审计（`--verify-bilingual-docs`）以及语义触发冲突检测器（`--audit-triggers`）。 |
| [`db-migration-governor`](db-migration-governor/README.zh.md) | `arquitectura` | `1.1.0` | `active` | [`SKILL.md`](db-migration-governor/SKILL.md) | 多引擎 SQL 与 NoSQL 模式治理器（`--dialect`），从 `.agent/project-blueprint.json` 读取 `--id-strategy`、`--delete-policy` 与 `--tenancy-policy` 策略，提供零停机 DDL 防火墙与可执行的 `UP`/`ROLLBACK` 编译。 |
| [`git-push-governor`](git-push-governor/README.zh.md) | `gobernanza` | `2.1.0` | `active` | [`SKILL.md`](git-push-governor/SKILL.md) | 交互式 Git 推送协调器与大小写不敏感的双变更日志（`CHANGELOG.md`/`CHANGELOG-dev.md`）幂等同步器，并与 `.agent/semver-ledger.json` 联动。 |
| [`i18n-governor`](i18n-governor/README.zh.md) | `localizacion` | `2.1.0` | `active` | [`SKILL.md`](i18n-governor/SKILL.md) | 通用国际化治理器：支持任意 `--source-locale`、`.agent/project-blueprint.json` `custom_brand_terms` 白名单、51 种语言 + BCP-47 目录、`/locale/` 规范化及 100% 键对齐审计。 |
| [`project-architect-governor`](project-architect-governor/README.zh.md) | `arquitectura` | `2.1.0` | `active` | [`SKILL.md`](project-architect-governor/SKILL.md) | 多端项目架构师与 `grill-me` 访谈引导器，由 `.agent/project-blueprint.json` 驱动，支持可选 `brand_profile`、多语言 `tech_stack`、按需 `enabled_capabilities` 与大小写不敏感的根目录文件解析。 |
| [`readme-generator`](readme-generator/README.zh.md) | `documentacion` | `2.1.0` | `active` | [`SKILL.md`](readme-generator/SKILL.md) | 多语言 `README.md` 生成器，动态从 `.agent/project-blueprint.json` 与 `LICENSE` 解析作者、品牌和许可证，集成 `for-the-badge` Shields.io 徽章、5 次变更触发节奏与 `--verify` 校验。 |
| [`sec-perf-governor`](sec-perf-governor/README.zh.md) | `seguridad` | `1.1.0` | `active` | [`SKILL.md`](sec-perf-governor/SKILL.md) | 多语言安全与性能治理器（28 种扩展名），支持上下文感知运行画像（`--runtime-context`）、增量台账（`.agent/sec-perf-ledger.json`）、三态对抗裁决、UX 不变量及人工审批门禁。 |
| [`semver-governor`](semver-governor/README.zh.md) | `gobernanza` | `2.1.0` | `active` | [`SKILL.md`](semver-governor/SKILL.md) | 多语言 SemVer 2.0.0 引擎（`pyproject.toml`、`Cargo.toml`、`pubspec.yaml`、`composer.json`、`version.txt`、`.agent/semver-ledger.json`），无需强制 `package.json`，具备 `git diff` 影响分析与原子回滚。 |
| [`seo-aeo-geo-content-architect`](seo-aeo-geo-content-architect/README.zh.md) | `contenido` | `1.1.0` | `active` | [`SKILL.md`](seo-aeo-geo-content-architect/SKILL.md) | SEO、AEO 与 GEO 内容架构师，支持可选 AI 可见性策略（`--visibility-policy`）、语调画像（`--tone-profile`）、RAG 分块检查、GEO-bench 密度规则、E-E-A-T 2.0、JSON-LD `@graph` 校验器及 `robots.txt`/`llms.txt` 治理。 |
| [`spec-lock-governor`](spec-lock-governor/README.zh.md) | `gobernanza` | `1.1.0` | `active` | [`SKILL.md`](spec-lock-governor/SKILL.md) | 确定性功能冻结、AST/多语言契约不变量锁定、ADR 决策记录（`--record-adr`）、跨会话交接编译器（`.agent/CONTEXT_HANDOFF.md`）与控制平面护盾。 |
| [`theme-style-governor`](theme-style-governor/README.zh.md) | `diseno` | `2.2.0` | `active` | [`SKILL.md`](theme-style-governor/SKILL.md) | 通用视觉架构（`styles/` 或 `themes/`），支持可选 `--theme-policy`（`dual-os\|dark-only\|light-only\|multi-theme`）、WCAG AA 对比度、零硬编码扫描、响应式护盾与 60fps Zero-CLS 动效门禁（`--scan-motion`）。 |
| [`token-economy-governor`](token-economy-governor/README.zh.md) | `gobernanza` | `1.4.0` | `active` | [`SKILL.md`](token-economy-governor/SKILL.md) | 双向 Token 预算治理器：构建 DSM 拓扑图、持久化 AST CodeLedger 与精准符号切片（`--codeledger-sync`、`--inspect-ledger`、`--read-symbol`）、SHA-256 隔离脚本委派（`--register-script`、`--delegate-script`）、`--handoff`/`--resume` 与 `--turn-summary`。 |
| [`version-sync`](version-sync/README.zh.md) | `automatizacion` | `2.1.0` | `active` | [`SKILL.md`](version-sync/SKILL.md) | 通用多语言版本同步器，对接 `.agent/semver-ledger.json`、`pubspec.yaml`、`pyproject.toml`、`Cargo.toml`、`composer.json` 和 `version.txt`，并保护历史变更日志与 lockfile。 |
| [`vibe-verify-governor`](vibe-verify-governor/README.zh.md) | `calidad` | `1.4.0` | `active` | [`SKILL.md`](vibe-verify-governor/SKILL.md) | `shell=False` 运行时验证门禁、Anti-Slop 防火墙、严格三阶段 `ub-mode`（`--ub-gate`、`CRAP < 10`、`--mutate-check`）、多语言 TDD（Python、TS/JS、Go、Rust）、根目录 Smoke Build、灵活 E2E（Playwright、Cypress、`--e2e-cmd`）与熔断器。 |

---

## 可用分类

有效分类定义于 [`../catalog.json`](../catalog.json)：

| ID (`category`) | 名称 | 用途 |
| :--- | :--- | :--- |
| `arquitectura` | 架构 | 项目架构与多端脚手架 |
| `automatizacion` | 自动化 | 工作流自动化与重复任务执行 |
| `calidad` | 质量 | 测试、QA、代码规范检查与代码审查 |
| `contenido` | 内容、SEO/AEO 与 GEO | 内容架构、自然搜索、答案引擎与大模型可引用性 |
| `diseno` | 设计与前端 | 视觉艺术指导、设计系统、手工定制 UI 与现代 Web 平台 |
| `documentacion` | 文档 | 技术文档、变更日志与指南 |
| `gobernanza` | 治理 | 规范标准、版本控制、Git 工作流与内部合规 |
| `localizacion` | 国际化与本地化 | 多语言 i18n、`/locale/` 词典、键对齐与零硬编码策略 |
| `operaciones` | 运维 | DevOps、部署、可观测性与基础设施 |
| `seguridad` | 安全 | 安全审计、加固与最佳实践 |

---

## Skill 目录结构

```text
skills/<skill-name>/
├── SKILL.md           # 必需：YAML frontmatter 契约与执行流程（<500 行）
├── README.md          # 必需：英文主文档
├── README.es.md       # 必需：西班牙语镜像文档
├── README.fr.md       # 必需：法语镜像文档
├── README.ru.md       # 必需：俄语镜像文档
├── README.zh.md       # 必需：简体中文镜像文档
├── scripts/           # 可选：无外部依赖的标准库确定性脚本（Python、Bash、Node.js）
├── references/        # 可选：按需加载的技术手册与规范
└── assets/            # 可选：模板、JSON 预设或静态资源
```

---

## 如何添加新的 Skill

1. 将基础模板复制到新的 `kebab-case` 目录：
   ```bash
   cp -r templates/skill-template skills/<skill-name>
   ```
2. 编辑 `skills/<skill-name>/SKILL.md`、`README.md` 以及多语言镜像（`README.es.md`、`README.fr.md`、`README.ru.md`、`README.zh.md`）：
   - 确保 YAML frontmatter 中的 `name` 与 `<skill-name>` 完全一致。
   - 将 `description` 编写为清晰的触发契约（`<= 1024` 字符）并将文件控制在 `500` 行以内。
   - 在元数据中声明 `license: MIT` 与 `Sentinel Mexico`。
3. 按照 [`../catalog.schema.json`](../catalog.schema.json) 规范将 skill 注册到 [`../catalog.json`](../catalog.json) 的 `"skills"` 中。
4. 在 [`README.md`](README.md)、[`README.es.md`](README.es.md)、[`README.fr.md`](README.fr.md)、[`README.ru.md`](README.ru.md)、[`README.zh.md`](README.zh.md) 以及根目录的 `README*.md` 中添加对应行。

---

[← 返回仓库根目录文档](../README.zh.md)
