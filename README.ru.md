# Sentinel Mexico · Официальный кластер Agent Skills

[![Version](https://img.shields.io/badge/version-2.20.0-blue?style=for-the-badge)](package.json)
[![AgentSkills](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge&logo=sparkles&logoColor=white)](https://agentskills.io)
[![NodeJS](https://img.shields.io/badge/Node.js-v20+-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Bash](https://img.shields.io/badge/Shell-Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)](LICENSE)

> 🌐 **Language / Idioma / Langue / Язык / 语言:** [English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [中文](README.zh.md)

Официальный кластер **Agent Skills** от **Sentinel Mexico**, разработанный по открытому стандарту [agentskills.io](https://agentskills.io). Этот репозиторий предоставляет детерминированные возможности формата *Code-as-Skill* для ремесленного веб-дизайна, архитектуры контента SEO/AEO/GEO, управления бюджетом токенов, автоматизации релизов SemVer, синхронизации нескольких манифестов, паритета i18n и институциональной документации в более чем 30 средах ИИ-агентов.

---

## Обзор

Современные ИИ-агенты программирования тратят токены контекста и допускают рассинхронизацию, когда рассуждают вручную о рутинном парсинге, расчёте версий, проверке переводов или контроле качества UI. Этот кластер решает задачу, объединяя компактные контракты `SKILL.md` (<500 строк) с детерминированными движками на Python 3 без внешних зависимостей (`scripts/`) и справочными руководствами по запросу (`references/`).

Каждая skill в каталоге следует принципу постепенного раскрытия, выдаёт детерминированные JSON-вердикты и проходит строгую проверку схемы через [`catalog.json`](catalog.json) и [`catalog.schema.json`](catalog.schema.json), позволяя командам внутри и за пределами Sentinel Mexico развёртывать стандартизованные процессы в Antigravity, Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot и Windsurf.

---

## Ключевые возможности

- **Детерминизм *Code-as-Skill*:** Тяжёлые инспекции, AST/regex-сканирования, расчёты SemVer и валидации JSON-LD выполняются скриптами стандартной библиотеки Python 3 вместо многошаговых циклов рассуждений LLM.
- **Машиночитаемый реестр:** Все skills и категории отслеживаются в [`catalog.json`](catalog.json), валидируются по [`catalog.schema.json`](catalog.schema.json) и индексируются в [`skills/README.ru.md`](skills/README.ru.md).
- **24-часовой шлюз обновления:** Управляющие skills включают детерминированные скрипты `check_update.py` с локальным кэшированием и тихим офлайн-режимом.
- **Кроссплатформенное развёртывание:** [`scripts/install-skill.sh`](scripts/install-skill.sh) устанавливает skills через символьные ссылки или копирование более чем в 40 целевых сред с автоматической дедупликацией `.agents/skills/`.
- **Канонический каталог Skills (17 активных Skills):**

| Skill | Категория | Версия | Назначение |
| :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](skills/api-mcp-cli-architect/README.ru.md) ([SKILL](skills/api-mcp-cli-architect/SKILL.md)) | `arquitectura` | `1.2.0` | Полиглотный гексагональный генератор транспортов (`--lang python\|ts\|js\|go\|rust`), аудитор безопасности по 21 правилу, проверка `/llms.txt`/`.md` (`--reach-doc`) и поиск недостающих MCP-клиентов (`--check-mcp-reach`). |
| [`artisan-web-design`](skills/artisan-web-design/README.ru.md) ([SKILL](skills/artisan-web-design/SKILL.md)) | `diseno` | `1.2.0` | Веб-дизайн anti-AI-slop с опциональными архетипами (`--archetype custom`, `--brand-override`), свободой выбора UI-библиотек и шрифтов, OKLCH/современными веб-API, слайдами HTML 16:9 и защищённым от Zip-Bomb/Zip-Slip конвертером `.pptx`. |
| [`backend-core-governor`](skills/backend-core-governor/README.ru.md) ([SKILL](skills/backend-core-governor/SKILL.md)) | `arquitectura` | `1.1.0` | Полиглотный контроллер ядра бэкенда (Python, TS/JS, Go, Rust, C#, Java, Kotlin, Dart, Swift, Elixir, C/C++, Zig) с выбираемым `--arch-style`, паритетом `.env.example`, очисткой моков и `.agent/backend-ledger.json`. |
| [`cluster-sync-governor`](skills/cluster-sync-governor/README.ru.md) ([SKILL](skills/cluster-sync-governor/SKILL.md)) | `gobernanza` | `1.1.0` | Сверка версий каталога (`--reconcile-catalog --auto-fix`), аудитор многоязычных README (`--verify-bilingual-docs`) и детектор семантических коллизий триггеров (`--audit-triggers`). |
| [`db-migration-governor`](skills/db-migration-governor/README.ru.md) ([SKILL](skills/db-migration-governor/SKILL.md)) | `arquitectura` | `1.1.0` | Мультидвижковый контроллер SQL и NoSQL схем (`--dialect`) с `--id-strategy`, `--delete-policy` и `--tenancy-policy` через `.agent/project-blueprint.json`, zero-downtime DDL-щитом и исполняемыми планами `UP`/`ROLLBACK`. |
| [`git-push-governor`](skills/git-push-governor/README.ru.md) ([SKILL](skills/git-push-governor/SKILL.md)) | `gobernanza` | `2.1.0` | Интерактивный координатор Git push и регистронезависимый идемпотентный синхронизатор двойных журналов (`CHANGELOG.md`/`CHANGELOG-dev.md`), связанный с `.agent/semver-ledger.json`. |
| [`i18n-governor`](skills/i18n-governor/README.ru.md) ([SKILL](skills/i18n-governor/SKILL.md)) | `localizacion` | `2.1.0` | Универсальный контроллер i18n с любым `--source-locale`, белым списком `custom_brand_terms` из `.agent/project-blueprint.json`, каталогом из 51 языка + BCP-47, нормализацией `/locale/` и 100 % проверкой паритета. |
| [`project-architect-governor`](skills/project-architect-governor/README.ru.md) ([SKILL](skills/project-architect-governor/SKILL.md)) | `arquitectura` | `2.1.0` | Мультиустройственный архитектор проектов и интервьюер `grill-me` под управлением `.agent/project-blueprint.json` с выбираемым `brand_profile`, полиглотным `tech_stack`, опциональными `enabled_capabilities` и регистронезависимыми документами. |
| [`readme-generator`](skills/readme-generator/README.ru.md) ([SKILL](skills/readme-generator/SKILL.md)) | `documentacion` | `2.1.0` | Полиглотный генератор README, динамически определяющий автора, бренд и лицензию из `.agent/project-blueprint.json` и `LICENSE`, с `for-the-badge` Shields.io, ритмом 5 изменений и `--verify`. |
| [`sec-perf-governor`](skills/sec-perf-governor/README.ru.md) ([SKILL](skills/sec-perf-governor/SKILL.md)) | `seguridad` | `1.1.0` | Полиглотный контроллер безопасности и производительности (28 расширений) с контекстными профилями (`--runtime-context`), аддитивным реестром (`.agent/sec-perf-ledger.json`), трёхсостоянными вердиктами, UX-инвариантом и шлюзом одобрения. |
| [`semver-governor`](skills/semver-governor/README.ru.md) ([SKILL](skills/semver-governor/SKILL.md)) | `gobernanza` | `2.1.0` | Полиглотный движок SemVer 2.0.0 (`pyproject.toml`, `Cargo.toml`, `pubspec.yaml`, `composer.json`, `version.txt`, `.agent/semver-ledger.json`) без принуждения `package.json`, анализом `git diff` и откатом. |
| [`seo-aeo-geo-content-architect`](skills/seo-aeo-geo-content-architect/README.ru.md) ([SKILL](skills/seo-aeo-geo-content-architect/SKILL.md)) | `contenido` | `1.1.0` | Архитектор SEO, AEO и GEO-контента с выбором видимости для ИИ (`--visibility-policy`), `--tone-profile`, проверками RAG-чанкинга, правилами GEO-bench, валидатором JSON-LD `@graph` и политиками `robots.txt`/`llms.txt`. |
| [`spec-lock-governor`](skills/spec-lock-governor/README.ru.md) ([SKILL](skills/spec-lock-governor/SKILL.md)) | `gobernanza` | `1.1.0` | Заморозка функциональности, фиксация AST/полиглотных контрактов, ADR (`--record-adr`), компилятор передачи контекста (`.agent/CONTEXT_HANDOFF.md`) и щит плоскости управления. |
| [`theme-style-governor`](skills/theme-style-governor/README.ru.md) ([SKILL](skills/theme-style-governor/SKILL.md)) | `diseno` | `2.2.0` | Универсальная визуальная архитектура (`styles/` или `themes/`) с выбираемой `--theme-policy` (`dual-os\|dark-only\|light-only\|multi-theme`), контрастом WCAG AA, сканерами жёстко заданных стилей/адаптивности и 60fps Zero-CLS анимацией (`--scan-motion`). |
| [`token-economy-governor`](skills/token-economy-governor/README.ru.md) ([SKILL](skills/token-economy-governor/SKILL.md)) | `gobernanza` | `1.4.0` | Двунаправленный контроллер токенов для инкрементальных DSM-карт, постоянного AST CodeLedger и `--read-symbol`, карантинного делегирования скриптов SHA-256, `--handoff`/`--resume` и `--turn-summary`. |
| [`version-sync`](skills/version-sync/README.ru.md) ([SKILL](skills/version-sync/SKILL.md)) | `automatizacion` | `2.1.0` | Универсальный полиглотный синхронизатор версий, подключённый к `.agent/semver-ledger.json`, `pubspec.yaml`, `pyproject.toml`, `Cargo.toml`, `composer.json` и `version.txt`, защищающий исторические журналы и lock-файлы. |
| [`vibe-verify-governor`](skills/vibe-verify-governor/README.ru.md) ([SKILL](skills/vibe-verify-governor/SKILL.md)) | `calidad` | `1.4.0` | Шлюз runtime-верификации `shell=False`, фильтр anti-slop, строгий `ub-mode` (`--ub-gate`, `CRAP < 10`, `--mutate-check`), полиглотный TDD (Python, TS/JS, Go, Rust), `--smoke-build`, гибкий E2E (Playwright, Cypress, `--e2e-cmd`) и предохранитель. |

---

## Архитектура и безопасность

```mermaid
flowchart TD
    Agent["ИИ-агент кода (Antigravity / Claude Code / Cursor)"] --> TokenGov["token-economy-governor (Топология DSM и CodeLedger)"]
    TokenGov --> ArchGov["project-architect-governor (.agent/project-blueprint.json)"]
    ArchGov --> SpecLock["spec-lock-governor (Фиксация контрактов и анти-регрессия)"]
    SpecLock --> Domain["Доменные билдеры (artisan-web-design / theme-style-governor / backend-core / db-migration / api-mcp-cli / seo-aeo-geo / i18n)"]
    Domain --> Verify["vibe-verify-governor (Шлюз shell=False и предохранитель)"]
    Domain --> SecPerf["sec-perf-governor (Аддитивный аудит безопасности и перформанса)"]
    Verify --> Semver["semver-governor (.agent/semver-ledger.json)"]
    SecPerf --> Semver
    Semver --> Sync["version-sync (--verify / --sync)"]
    Semver --> Readme["readme-generator (Ритм 5 изменений и --verify)"]
    Sync --> Push["git-push-governor (Атомарный коммит и Push)"]
    Readme --> Push
    ClusterSync["cluster-sync-governor (--reconcile-catalog и --audit-triggers)"] -. "Паритет 17 Skills и щит триггеров" .-> Catalog["catalog.json и skills/*/SKILL.md"]
    Validate["scripts/validate-skills.sh"] -. "Схема и лимит строк" .-> Catalog
```

- **Ноль внешних зависимостей:** Все скрипты выполняются исключительно на стандартной библиотеке Python 3 и POSIX Bash, устраняя риски сторонних цепочек поставок.
- **Никаких зашитых секретов и защита файлов:** Движки исключают `.git/`, `node_modules/`, lock-файлы и исторические журналы из деструктивных правок, фильтруя бинарные файлы (`\x00`) и крупные артефакты (`>2 MB`).
- **Шлюз валидации:** [`scripts/validate-skills.sh`](scripts/validate-skills.sh) проверяет лимит `<500` строк, соответствие имён `kebab-case`, лицензию `MIT`, одноуровневую глубину подкаталогов и соответствие JSON Schema [`catalog.schema.json`](catalog.schema.json).

---

## Структура репозитория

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

## Начало работы и установка

### Предварительные требования
- `Python 3.10+`
- `Git` CLI
- `Bash` (Linux/macOS/WSL) или Node.js (`npx skills`) для удалённой установки

### Локальная проверка и развёртывание

```bash
# 1. Клонировать официальный кластер Sentinel Mexico
git clone https://github.com/Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico.git
cd Cluster-Skills-for-Agents-STLMexico

# 2. Проверить все контракты SKILL.md и схему catalog.json
bash ./scripts/validate-skills.sh

# 3. Установить нужную skill (или 'all') через символьную ссылку в целевые пути проекта
./scripts/install-skill.sh \
  --skill all \
  --providers universal,antigravity,claude-code \
  --scope project \
  --method symlink \
  --force
```

### Прямая удалённая установка

```bash
# Уровень проекта
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <skill-name>

# Глобальный уровень пользователя
npx skills add Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico --skill <skill-name> -g
```

### Целевые пути провайдеров

| Провайдер | Область проекта | Область пользователя |
| :--- | :--- | :--- |
| **Universal (`.agents`)** | `.agents/skills/<skill-name>/` | `~/.config/agents/skills/<skill-name>/` |
| **Antigravity** | `.agent/skills/<skill-name>/` | `~/.gemini/antigravity/skills/<skill-name>/` |
| **Claude Code** | `.claude/skills/<skill-name>/` | `~/.claude/skills/<skill-name>/` |
| **Cursor** | `.agents/skills/<skill-name>/` | `~/.cursor/skills/<skill-name>/` |

---

## Технологический стек

| Слой | Технологии |
| :--- | :--- |
| **Спецификация Skills** | `agentskills.io` YAML Frontmatter + Markdown-контракты |
| **Детерминированные движки** | Python 3.10+ (Стандартная библиотека: `ast`, `re`, `json`, `urllib`, `hashlib`, `subprocess`) |
| **Автоматизация и инструменты** | POSIX Bash (`install-skill.sh`, `validate-skills.sh`) |
| **Метаданные и схемы** | JSON Schema Draft 2020-12 (`catalog.schema.json`), `package.json`, `version.txt` |
| **Диаграммы и бейджи** | Mermaid (`flowchart`), Shields.io (`style=for-the-badge`) |

---

## Документация и журналы изменений

- **Основная версия на английском:** [`README.md`](README.md)
- **Многоязычные зеркала:** [`README.es.md`](README.es.md) · [`README.fr.md`](README.fr.md) · [`README.zh.md`](README.zh.md)
- **Индекс Skills:** [`skills/README.ru.md`](skills/README.ru.md)
- **Мастер-реестр и схема:** [`catalog.json`](catalog.json) и [`catalog.schema.json`](catalog.schema.json)
- **Базовый шаблон Skill:** [`templates/skill-template/SKILL.md`](templates/skill-template/SKILL.md)
- **История релизов:** [`CHANGELOG.md`](CHANGELOG.md)

---

## Участие в разработке

1. Создайте заготовку новой skill из канонического шаблона:
   ```bash
   cp -r templates/skill-template skills/<my-skill-name>
   ```
2. Удерживайте размер `SKILL.md` менее `500` строк, приведите `name` в соответствие с именем каталога в `kebab-case`, укажите `Sentinel Mexico` в `author` и выносите подробные руководства в `references/`.
3. Зарегистрируйте skill в [`catalog.json`](catalog.json) и [`skills/README.ru.md`](skills/README.ru.md).
4. Запустите `bash ./scripts/validate-skills.sh` перед открытием Pull Request в `main`.

---

## Лицензия

Проект распространяется по **лицензии MIT** — полные условия приведены в [`LICENSE`](LICENSE). Поддерживается командой **Sentinel Mexico**.
