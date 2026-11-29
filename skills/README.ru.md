# Sentinel Mexico · Каталог Skills

> 🌐 **Language / Idioma / Langue / Язык / 语言:** [English](README.md) | [Español](README.es.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [中文](README.zh.md)

В этом каталоге размещены официальные **Agent Skills**, созданные командой **Sentinel Mexico** по открытому стандарту [agentskills.io](https://agentskills.io/specification). Каждая skill располагается в собственном подкаталоге (`skills/<skill-name>/`) и синхронизируется с главным реестром [`../catalog.json`](../catalog.json).

---

## Зарегистрированные Skills (17 активных Skills)

| Skill | Категория | Версия | Статус | Документация | Описание |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`api-mcp-cli-architect`](api-mcp-cli-architect/README.ru.md) | `arquitectura` | `1.2.0` | `active` | [`SKILL.md`](api-mcp-cli-architect/SKILL.md) | Мультиязычный гексагональный транспортный архитектор (`--lang python\|ts\|js\|go\|rust`), безопасный генератор каркасов, 21-правильный аудитор протоколов, проверка документации `/llms.txt`/`.md` (`--reach-doc`) и поиск отсутствующих MCP-клиентов (`--check-mcp-reach`). |
| [`artisan-web-design`](artisan-web-design/README.ru.md) | `diseno` | `1.2.0` | `active` | [`SKILL.md`](artisan-web-design/SKILL.md) | Единая система веб-дизайна anti-AI-slop с опциональными архетипами (`--archetype custom`, `--brand-override`), свободой выбора UI-библиотек и шрифтов, OKLCH/современными веб-API, 19-сигнальным фильтром, слайдами HTML 16:9 и защищённым от Zip-Bomb/Zip-Slip конвертером `.pptx`. |
| [`backend-core-governor`](backend-core-governor/README.ru.md) | `arquitectura` | `1.1.0` | `active` | [`SKILL.md`](backend-core-governor/SKILL.md) | Мультиязычный контроллер ядра бэкенда (Python, TS/JS, Go, Rust, C#, Java, Kotlin, Dart, Swift, Elixir, C/C++, Zig) с выбираемым `--arch-style`, 100 % паритетом `.env.example`, очисткой моков и `.agent/backend-ledger.json`. |
| [`cluster-sync-governor`](cluster-sync-governor/README.ru.md) | `gobernanza` | `1.1.0` | `active` | [`SKILL.md`](cluster-sync-governor/SKILL.md) | Сверка версий каталога кластера (`--reconcile-catalog --auto-fix`), аудитор многоязычной документации (`--verify-bilingual-docs`) и детектор семантических коллизий триггеров (`--audit-triggers`). |
| [`db-migration-governor`](db-migration-governor/README.ru.md) | `arquitectura` | `1.1.0` | `active` | [`SKILL.md`](db-migration-governor/SKILL.md) | Мультидвижковый контроллер SQL и NoSQL схем (`--dialect`) с выбираемыми политиками (`--id-strategy`, `--delete-policy`, `--tenancy-policy`) из `.agent/project-blueprint.json`, zero-downtime DDL-щитом и компилятором `UP`/`ROLLBACK`. |
| [`git-push-governor`](git-push-governor/README.ru.md) | `gobernanza` | `2.1.0` | `active` | [`SKILL.md`](git-push-governor/SKILL.md) | Интерактивный координатор Git push и регистронезависимый идемпотентный синхронизатор двойных журналов изменений (`CHANGELOG.md`/`CHANGELOG-dev.md`), связанный с `.agent/semver-ledger.json`. |
| [`i18n-governor`](i18n-governor/README.ru.md) | `localizacion` | `2.1.0` | `active` | [`SKILL.md`](i18n-governor/SKILL.md) | Универсальный контроллер интернационализации с любым `--source-locale`, белым списком `custom_brand_terms` из `.agent/project-blueprint.json`, каталогом из 51 языка + BCP-47 в `/locale/` и 100 % проверкой паритета. |
| [`project-architect-governor`](project-architect-governor/README.ru.md) | `arquitectura` | `2.1.0` | `active` | [`SKILL.md`](project-architect-governor/SKILL.md) | Мультиустройственный архитектор проектов и интервьюер `grill-me` на базе `.agent/project-blueprint.json`: выбираемый `brand_profile`, полиглотный стек, опциональные `enabled_capabilities` и регистронезависимые корневые файлы. |
| [`readme-generator`](readme-generator/README.ru.md) | `documentacion` | `2.1.0` | `active` | [`SKILL.md`](readme-generator/SKILL.md) | Полиглотный генератор `README.md`, динамически определяющий автора, бренд и лицензию из `.agent/project-blueprint.json` и `LICENSE`, с бейджами Shields.io `for-the-badge`, циклом в 5 изменений и `--verify`. |
| [`sec-perf-governor`](sec-perf-governor/README.ru.md) | `seguridad` | `1.1.0` | `active` | [`SKILL.md`](sec-perf-governor/SKILL.md) | Полиглотный аудитор безопасности и производительности (28 расширений) с контекстными профилями выполнения (`--runtime-context`), аддитивным реестром (`.agent/sec-perf-ledger.json`), трёхсостоянными вердиктами, UX-инвариантом и ручным подтверждением. |
| [`semver-governor`](semver-governor/README.ru.md) | `gobernanza` | `2.1.0` | `active` | [`SKILL.md`](semver-governor/SKILL.md) | Полиглотный движок SemVer 2.0.0 (`pyproject.toml`, `Cargo.toml`, `pubspec.yaml`, `composer.json`, `version.txt`, `.agent/semver-ledger.json`) без принудительного `package.json`, анализ влияния `git diff` и атомарный откат. |
| [`seo-aeo-geo-content-architect`](seo-aeo-geo-content-architect/README.ru.md) | `contenido` | `1.1.0` | `active` | [`SKILL.md`](seo-aeo-geo-content-architect/SKILL.md) | Архитектор SEO, AEO и GEO-контента с политикой видимости для ИИ (`--visibility-policy`), профилем тона (`--tone-profile`), проверкой RAG-чанкинга, правилами GEO-bench, E-E-A-T 2.0, валидатором JSON-LD `@graph` и управлением `robots.txt`/`llms.txt`. |
| [`spec-lock-governor`](spec-lock-governor/README.ru.md) | `gobernanza` | `1.1.0` | `active` | [`SKILL.md`](spec-lock-governor/SKILL.md) | Детерминированная заморозка функций, фиксатор AST/полиглотных контрактов, ADR (`--record-adr`), компилятор передачи контекста между сессиями (`.agent/CONTEXT_HANDOFF.md`) и щит плоскости управления. |
| [`theme-style-governor`](theme-style-governor/README.ru.md) | `diseno` | `2.2.0` | `active` | [`SKILL.md`](theme-style-governor/SKILL.md) | Универсальная визуальная архитектура (`styles/` или `themes/`) с выбираемой `--theme-policy` (`dual-os\|dark-only\|light-only\|multi-theme`), контрастом WCAG AA, сканером жёстко заданных стилей, защитой адаптивности и 60fps Zero-CLS анимацией (`--scan-motion`). |
| [`token-economy-governor`](token-economy-governor/README.ru.md) | `gobernanza` | `1.4.0` | `active` | [`SKILL.md`](token-economy-governor/SKILL.md) | Двунаправленный контроллер токенов, строящий DSM-карты, постоянный AST CodeLedger с точечным срезом символов (`--codeledger-sync`, `--inspect-ledger`, `--read-symbol`), карантинное делегирование скриптов SHA-256 (`--register-script`, `--delegate-script`), `--handoff`/`--resume` и `--turn-summary`. |
| [`version-sync`](version-sync/README.ru.md) | `automatizacion` | `2.1.0` | `active` | [`SKILL.md`](version-sync/SKILL.md) | Универсальный полиглотный синхронизатор версий, связанный с `.agent/semver-ledger.json`, `pubspec.yaml`, `pyproject.toml`, `Cargo.toml`, `composer.json` и `version.txt`, защищающий исторические журналы изменений и lock-файлы. |
| [`vibe-verify-governor`](vibe-verify-governor/README.ru.md) | `calidad` | `1.4.0` | `active` | [`SKILL.md`](vibe-verify-governor/SKILL.md) | Шлюз runtime-верификации `shell=False`, фильтр anti-slop, строгая 3-фазная дисциплина `ub-mode` (`--ub-gate`, `CRAP < 10`, `--mutate-check`), полиглотный TDD (Python, TS/JS, Go, Rust), корневая Smoke Build-проверка, гибкий E2E (Playwright, Cypress, `--e2e-cmd`) и автоматический предохранитель. |

---

## Доступные категории

Допустимые категории определены в [`../catalog.json`](../catalog.json):

| ID (`category`) | Название | Назначение |
| :--- | :--- | :--- |
| `arquitectura` | Архитектура | Архитектура проектов и мультиязычный скаффолдинг |
| `automatizacion` | Автоматизация | Автоматизация рабочих процессов и рутинных задач |
| `calidad` | Качество | Тестирование, QA, линтинг и код-ревью |
| `contenido` | Контент, SEO/AEO и GEO | Архитектура контента, органический поиск, системы ответов и цитируемость в LLM |
| `diseno` | Дизайн и Frontend | Арт-дирекшн, дизайн-системы, ручной UI и современная веб-платформа |
| `documentacion` | Документация | Техническая документация, журналы изменений и руководства |
| `gobernanza` | Управление (Governance) | Стандарты, версионирование, Git-процессы и внутренний аудит |
| `localizacion` | Интернационализация и локализация | Многоязычный i18n, словари `/locale/`, паритет ключей и запрет хардкода строк |
| `operaciones` | Операции (Ops) | DevOps, развёртывание, наблюдаемость и инфраструктура |
| `seguridad` | Безопасность | Аудит, усиление защиты и лучшие практики безопасности |

---

## Структура Skill

```text
skills/<skill-name>/
├── SKILL.md           # Обязательно: YAML frontmatter контракт и рабочий процесс (<500 строк)
├── README.md          # Обязательно: основная документация на английском языке
├── README.es.md       # Обязательно: зеркало документации на испанском языке
├── README.fr.md       # Обязательно: зеркало документации на французском языке
├── README.ru.md       # Обязательно: зеркало документации на русском языке
├── README.zh.md       # Обязательно: зеркало документации на упрощённом китайском языке
├── scripts/           # Опционально: детерминированные скрипты на stdlib (Python, Bash, Node.js)
├── references/        # Опционально: технические руководства и спецификации по запросу
└── assets/            # Опционально: шаблоны, JSON-пресеты и статические ресурсы
```

---

## Как добавить новую Skill

1. Скопируйте базовый шаблон в новый каталог в формате `kebab-case`:
   ```bash
   cp -r templates/skill-template skills/<skill-name>
   ```
2. Отредактируйте `skills/<skill-name>/SKILL.md`, `README.md` и многоязычные зеркала (`README.es.md`, `README.fr.md`, `README.ru.md`, `README.zh.md`):
   - Убедитесь, что поле `name` во frontmatter точно совпадает с `<skill-name>`.
   - Задайте чёткое описание `description` (`<= 1024` символов) и удерживайте размер файла менее `500` строк.
   - Укажите `license: MIT` и `Sentinel Mexico` в метаданных автора.
3. Зарегистрируйте skill в [`../catalog.json`](../catalog.json) внутри `"skills"` в соответствии со схемой [`../catalog.schema.json`](../catalog.schema.json).
4. Добавьте строку в таблицы файлов [`README.md`](README.md), [`README.es.md`](README.es.md), [`README.fr.md`](README.fr.md), [`README.ru.md`](README.ru.md), [`README.zh.md`](README.zh.md) и в корневые `README*.md`.

---

[← Вернуться к корневой документации репозитория](../README.ru.md)
