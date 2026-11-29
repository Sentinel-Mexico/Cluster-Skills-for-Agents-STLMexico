# Historial de cambios

Todos los cambios relevantes de este repositorio se documentan en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y el proyecto sigue [Versionado Semántico (SemVer)](https://semver.org/lang/es/).

## [2.20.0] - 2026-11-29 (MINOR)

### Agregado
- **Documentación Multilingüe en 5 Idiomas (EN / ES / FR / RU / ZH — 95 archivos):**
  - Creados `57` nuevos espejos traducidos (`README.fr.md`, `README.ru.md`, `README.zh.md`) cubriendo la raíz del repositorio ([`README.fr.md`](README.fr.md), [`README.ru.md`](README.ru.md), [`README.zh.md`](README.zh.md)), el catálogo ([`skills/README.fr.md`](skills/README.fr.md), [`skills/README.ru.md`](skills/README.ru.md), [`skills/README.zh.md`](skills/README.zh.md)) y las 17 skills individuales en `skills/*/`.
  - Actualizada la barra selectora de 5 idiomas en los `38` archivos `README.md` / `README.es.md` existentes con enlaces localizados consistentes entre idiomas.

### Cambiado
- **`cluster-sync-governor` (`--verify-bilingual-docs`):** Ampliada la verificación automática en `cluster_sync_engine.py` para auditar paridad de tablas, badges de versión y selectores/enlaces localizados en los 5 idiomas (`95` documentos totales).
- **Versión del cluster (`2.19.0` → `2.20.0`):** Bump SemVer `minor` propagado en `package.json`, `version.txt`, `catalog.json` y los 5 READMEs raíz.

## [2.19.0] - 2026-11-29 (MINOR)

### Agregado
- **`db-migration-governor` (`1.0.0` → `1.1.0`)**: Ampliación de `--dialect` a 12 motores SQL y NoSQL (`postgresql`, `mysql`, `mariadb`, `sqlite`, `mssql`, `oracle`, `cockroachdb`, `mongodb`, `dynamodb`, `firestore`, `redis`, `custom`) y políticas seleccionables desde `.agent/project-blueprint.json` o CLI (`--id-strategy`, `--delete-policy`, `--tenancy-policy`), desactivando `DB_SOFT_DELETE_OR_TENANT_FILTER_GAP` en proyectos `hard-delete` o `single-tenant`.
- **`backend-core-governor` (`1.0.0` → `1.1.0`)**: Cobertura políglota ampliada (`.cs`, `.java`, `.kt/.kts`, `.swift`, `.dart`, `.ex/.exs`, `.c/.cpp/.h/.hpp`, `.zig`), detección de variables `.env` por ecosistema y selector `--arch-style` conectado con `.agent/project-blueprint.json` y `.agent/backend-ledger.json`.
- **`seo-aeo-geo-content-architect` (`1.0.0` → `1.1.0`)**: Políticas `--visibility-policy` (`public-growth`, `selective-ai`, `private-noindex`), `--tone-profile` (`brand-custom`, `conversational`, `storytelling`, `editorial`, `academic`, `geo-strict`) y `--block-ai-bots` con soporte de `.agent/project-blueprint.json`.
- **`sec-perf-governor` (`1.0.0` → `1.1.0`)**: Cobertura ampliada a 28 extensiones y perfil de ejecución `--runtime-context` (`auto`, `web-server`, `cli`, `library`, `worker`) que suprime falsos positivos de `SYNC_IO_IN_RUNTIME` en inicialización top-level de CLI/librerías manteniéndolos activos dentro de bucles y bloques `async`.
- **`cluster-sync-governor` (`1.0.0` → `1.1.0`)**: Incorporado `--verify-bilingual-docs` en `cluster_sync_engine.py` para auditar paridad EN/ES de tablas, badges y enlaces localizados entre raíz, índice de skills y los 17 directorios de skills.

### Corregido
- **`README.es.md`**: Corregidos los enlaces en español que apuntaban a `skills/README.md` hacia [`skills/README.es.md`](skills/README.es.md) y sincronizadas las versiones y descripciones en `catalog.json`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md` (`v2.19.0`).

## [2.18.0] - 2026-11-29 (MINOR)
### Resumen
- User-Choice Agnosticism, security hardening (shell=False & PPTX Zip-Bomb/Zip-Slip), polyglot scaffolds/tests, and cluster-sync-governor v1.0.0

### Cambios Detallados
- **Archivos/Módulos añadidos (1):** `skills/cluster-sync-governor/`
- **Archivos actualizados (51):** `EADME.es.md, README.md, catalog.json, package.json, skills/README.es.md, skills/README.md`

## [2.17.0] - 2026-11-29

### Agregado
- **`artisan-web-design` (`1.0.0` → `1.1.0`)**: Absorción determinista de **`frontend-slides`** dentro de `design_engine.py` (100% Python 3.10+ stdlib, cero dependencias externas):
  - **Presentaciones HTML5 Nativas 16:9 (`--scaffold-slides`) y Conversor PowerPoint `.pptx` (`--convert-pptx`)**: Escenario fijo `1920x1080` con escalado proporcional (`--slide-scale`), paleta perceptual `oklch()` claro/oscuro, `document.startViewTransition()`, atajos de teclado (`Arrows`/`Space`, `G` vista cuadrícula, `F` pantalla completa, `S` notas del presentador), exportación PDF (`@media print` `1920px 1080px`) y extracción de diapositivas/notas/medios desde `.pptx` vía `zipfile` + `xml.etree.ElementTree`.
  - **Auditoría Cognitiva de Slides (`--lint-slides`)**: Verifica el escenario `1920x1080`, ausencia de scripts CDN externos, reglas `@media print` y límite de densidad cognitiva (`<= 80` palabras recomendadas, techo duro `115` palabras por slide).

### Cambiado
- **Especificación y documentación bilingüe de `artisan-web-design`**: Añadido Stage 7 (`frontend-slides` Mode) en `SKILL.md`, `LOCAL_VERSION = "1.1.0"` en `scripts/check_update.py`, alias `--root` en `design_engine.py`, así como `catalog.json`, `skills/artisan-web-design/README.md`, `skills/artisan-web-design/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.16.0` → `2.17.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.16.0] - 2026-11-29

### Agregado
- **`vibe-verify-governor` (`1.2.0` → `1.3.0`)**: Absorción determinista completa de la disciplina estricta en 3 fases **`ub-mode`** dentro de `verify_engine.py` (100% Python 3.10+ stdlib):
  - **Compuerta Estricta `ub-mode` (`--ub-gate`), Edición Mínima (`--audit-minimal-edit`) y Fuerza de Aserciones (`--audit-assertions`)**: Exige `CRAP < 10` y `DRY = 0`, detecta reescrituras completas no quirúrgicas (`>65%` de reemplazo en archivos `>=100` líneas) y bloquea tests huecos o tautológicos (`assert True`, `assert 1 == 1`, `expect(true).toBe(true)`), registrando `ub_mode_gate` en `.agent/verify-ledger.json`.
  - **Pruebas de Mutación Ligera (`--mutate-check <FILE> --test-cmd "<CMD>"`)**: Invierte operadores de comparación/booleanos de uno en uno verificando la tasa de eliminación de mutantes (`>=80%`) con restauración incondicional byte a byte.

### Cambiado
- **Dogfooding `CRAP < 10` y documentación bilingüe de `vibe-verify-governor`**: Refactorizado `scripts/check_update.py` (`LOCAL_VERSION = "1.3.0"`, `max_crap_observed: 6.0 < 10.0`), añadido Stage 2.7 y tabla CLI en `SKILL.md`, así como `catalog.json`, `skills/vibe-verify-governor/README.md`, `skills/vibe-verify-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.15.0` → `2.16.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.15.0] - 2026-11-29

### Agregado
- **`token-economy-governor` (`1.3.0` → `1.4.0`)**: Motor determinista completo de **Persistent CodeLedger & Surgical Symbol Slicer** en `.agent/codeledger.json` (100% Python 3.10+ stdlib):
  - **Indexación AST y Políglota (`--codeledger-sync` y `--inspect-ledger <FILE>`)**: Registra `node_sig` SHA-256 de 16 caracteres, rangos de líneas activos vía `git diff -U0`, notas arquitectónicas (`--record-touch`) y mapa exacto de rangos `L_start-L_end` por función/clase/método (AST Python + extractor balanceado TS/JS/Go/Rust/Sh), con guardia anti-relectura y migración automática desde `.agent/session-codeledger.json`.
  - **Extractor Quirúrgico de Símbolos (`--read-symbol <FILE>:<SYMBOL|Lstart-Lend>`)**: Extrae únicamente la función, clase, método o rango de líneas solicitado con numeración y métrica `token_savings_ratio` (>90% de ahorro en archivos extensos).

### Cambiado
- **Contrato y documentación bilingüe de `token-economy-governor`**: Sección 1.5 actualizada en `SKILL.md`, `LOCAL_VERSION = "1.4.0"` en `scripts/check_update.py`, lectura dual en `compile_session_handoff()`, así como `catalog.json`, `skills/token-economy-governor/README.md`, `skills/token-economy-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.14.0` → `2.15.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.14.0] - 2026-11-29

### Agregado
- **`token-economy-governor` (`1.2.0` → `1.3.0`)**: Motor completo y blindado de delegación local de scripts (`local-script-delegation`) en `.agent/auto-scripts/` (100% Python 3.10+ stdlib):
  - **Compuerta de Cuarentena Firmada SHA-256 (`--register-script` y `--list-scripts`)**: Auditoría AST/léxica que bloquea exfiltración de red (`urllib`/`requests`/`socket`/`curl`, salvo `--allow-net`), banners/hooks de *self-poisoning*, `shell=True`/`os.system`/`eval`/`exec`, manipulación de dotfiles/plano de control y errores de sintaxis, registrando `script_sig` en `.agent/auto-scripts-registry.json` con verificación viva de integridad.
  - **Ejecución en Sandbox Efímero Sanitizado (`--delegate-script`, `--script-args`)**: Re-audita ante cualquier alteración en disco, bloquea *path traversal*, limpia variables de entorno con secretos (`allowlist` + `WORKSPACE_ROOT`), archiva salida completa en `.agent/recovery-vault/auto-script-<id>.log` y retorna únicamente el resultado limpio (`<120` tokens).

### Cambiado
- **Contrato y documentación bilingüe de `token-economy-governor`**: Protocolo formal de 3 pasos en la sección 1.6 de `SKILL.md`, actualizada `LOCAL_VERSION = "1.3.0"` en `scripts/check_update.py`, así como `catalog.json`, `skills/token-economy-governor/README.md`, `skills/token-economy-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.13.0` → `2.14.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.13.0] - 2026-11-29

### Agregado
- **`vibe-verify-governor` (`1.1.0` → `1.2.0`)**: Absorción determinista de las capacidades de `tdd-qa-governor` dentro de `verify_engine.py` (100% Python 3.10+ stdlib):
  - **Ciclo TDD y Scaffolding de Pruebas Unitarias (`--audit-tdd` y `--scaffold-test <FILE>`)**: Audita el emparejamiento entre módulos de producción y archivos de prueba (`test_<name>.py`, `<name>.test.ts`, `<name>.spec.tsx`) más cobertura de símbolos públicos (`TDD_PAIRING_GAP`), y genera stubs deterministas `unittest` o `vitest`.
  - **Root-Deployable Smoke Build (`--smoke-build`) y Playwright E2E (`--scaffold-e2e`, `--e2e`)**: Ejecuta compilaciones y builds desde la raíz `/` (`npx tsc --noEmit` + `npm run build` / `validate-skills.sh` / Cargo / Go / `compileall`) y pruebas Playwright E2E atrapando `console.error`, `pageerror` y HTTP `>= 500`, archivando salidas en `.agent/recovery-vault/` e integrándose al *Circuit Breaker* mediante `--verify --smoke-build --audit-tdd --e2e`.

### Cambiado
- **Compuerta y documentación bilingüe de `vibe-verify-governor`**: Añadido Stage 2.6 y tabla CLI en `SKILL.md`, actualizada `LOCAL_VERSION = "1.2.0"` en `scripts/check_update.py`, así como `catalog.json`, `skills/vibe-verify-governor/README.md`, `skills/vibe-verify-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.12.0` → `2.13.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.13.0] - 2026-11-29

### Agregado
- **`vibe-verify-governor` (`1.1.0` → `1.2.0`)**: Absorción determinista de las capacidades de `tdd-qa-governor` dentro de `verify_engine.py` (100% Python 3.10+ stdlib):
  - **Ciclo TDD y Scaffolding de Pruebas Unitarias (`--audit-tdd` y `--scaffold-test <FILE>`)**: Audita el emparejamiento entre módulos de producción y archivos de prueba (`test_<name>.py`, `<name>.test.ts`, `<name>.spec.tsx`) más cobertura de símbolos públicos (`TDD_PAIRING_GAP`), y genera stubs deterministas `unittest` o `vitest`.
  - **Root-Deployable Smoke Build (`--smoke-build`) y Playwright E2E (`--scaffold-e2e`, `--e2e`)**: Ejecuta compilaciones y builds desde la raíz `/` (`npx tsc --noEmit` + `npm run build` / `validate-skills.sh` / Cargo / Go / `compileall`) y pruebas Playwright E2E atrapando `console.error`, `pageerror` y HTTP `>= 500`, archivando salidas en `.agent/recovery-vault/` e integrándose al *Circuit Breaker* mediante `--verify --smoke-build --audit-tdd --e2e`.

### Cambiado
- **Compuerta y documentación bilingüe de `vibe-verify-governor`**: Añadido Stage 2.6 y tabla CLI en `SKILL.md`, actualizada `LOCAL_VERSION = "1.2.0"` en `scripts/check_update.py`, así como `catalog.json`, `skills/vibe-verify-governor/README.md`, `skills/vibe-verify-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.12.0` → `2.13.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.12.0] - 2026-11-29

### Agregado
- **`theme-style-governor` (`2.0.0` → `2.1.0`)**: Escudo de fluidez UX a 60fps y Zero-CLS 100% agnóstico a librería UI y dirección estética (sin imponer Material Design ni lenguajes visuales fijos):
  - **Tokens de Física 60fps y Escudo Anti-Glitch (`tokens/motion-elevation.json` & `utilities/animations.css`)**: Añadidos tokens universales (`duration.smooth: 280ms`, `duration.slow: 350ms`, `easing.out`, `easing.in`, `scale.press: 0.97`, `scale.hover_subtle: 1.015`) y utilidades regeneradas en cada `--compile` (`.gpu-layer`, `.motion-enter` con `@starting-style`, respuesta táctil `.btn:active`/`.press-scale:active`, `.skeleton-box` + `@keyframes sentinel-shimmer` con `contain: layout paint` y `@media (prefers-reduced-motion: reduce)`).
  - **Escáner Determinista 60fps (`--scan-motion`, integrado en `--audit`)**: Detecta `transition_all_glitch`, `non_compositor_layout_animation`, `sluggish_transition_duration`, `robotic_linear_spatial_easing` y `unreserved_image_cls_pop_in`.

### Cambiado
- **Especificación, presets y documentación bilingüe de `theme-style-governor`**: Incorporado el Invariante 6 en `SKILL.md`, secciones 4 y 5 en `references/REFERENCE.md`, versión `"2.1.0"` en `assets/themes-presets.json`, `scripts/check_update.py`, `catalog.json`, `skills/theme-style-governor/README.md`, `skills/theme-style-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.11.0` → `2.12.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.12.0] - 2026-11-29

### Agregado
- **`theme-style-governor` (`2.0.0` → `2.1.0`)**: Escudo de fluidez UX a 60fps y Zero-CLS 100% agnóstico a librería UI y dirección estética (sin imponer Material Design ni lenguajes visuales fijos):
  - **Tokens de Física 60fps y Escudo Anti-Glitch (`tokens/motion-elevation.json` & `utilities/animations.css`)**: Añadidos tokens universales (`duration.smooth: 280ms`, `duration.slow: 350ms`, `easing.out`, `easing.in`, `scale.press: 0.97`, `scale.hover_subtle: 1.015`) y utilidades regeneradas en cada `--compile` (`.gpu-layer`, `.motion-enter` con `@starting-style`, respuesta táctil `.btn:active`/`.press-scale:active`, `.skeleton-box` + `@keyframes sentinel-shimmer` con `contain: layout paint` y `@media (prefers-reduced-motion: reduce)`).
  - **Escáner Determinista 60fps (`--scan-motion`, integrado en `--audit`)**: Detecta `transition_all_glitch`, `non_compositor_layout_animation`, `sluggish_transition_duration`, `robotic_linear_spatial_easing` y `unreserved_image_cls_pop_in`.

### Cambiado
- **Especificación, presets y documentación bilingüe de `theme-style-governor`**: Incorporado el Invariante 6 en `SKILL.md`, secciones 4 y 5 en `references/REFERENCE.md`, versión `"2.1.0"` en `assets/themes-presets.json`, `scripts/check_update.py`, `catalog.json`, `skills/theme-style-governor/README.md`, `skills/theme-style-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.11.0` → `2.12.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.11.0] - 2026-11-29

### Agregado
- **`vibe-verify-governor` (`1.0.0` → `1.1.0`)**: Auditoría determinista de código limpio, complejidad ciclomática, índice CRAP y duplicación DRY integrada en el flujo de verificación:
  - **Clean Code & CRAP < 10 Gate (`--audit-clean` y `--verify --audit-clean`)**: Calcula complejidad ciclomática de McCabe (`CC <= 10`), índice `CRAP < 10` con detección heurística de pruebas (`detect_repo_test_mentions`), profundidad de anidamiento (`> 4`), longitud de función (`> 65` líneas), aridad de parámetros (`> 6`) y código inalcanzable (`DEAD_UNREACHABLE_CODE`) vía AST en Python y análisis léxico políglota (TS/JS/Go/Rust).
  - **Detector DRY (`DRY_DUPLICATE_CODE_BLOCK`)**: Identifica bloques duplicados de 8 líneas normalizadas por ventana deslizante sin dependencias externas (100% Python 3.10+ stdlib).

### Cambiado
- **Compuerta y documentación bilingüe de `vibe-verify-governor`**: Actualizada `LOCAL_VERSION = "1.1.0"` en `scripts/check_update.py`, así como `catalog.json`, `skills/vibe-verify-governor/README.md`, `skills/vibe-verify-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.10.0` → `2.11.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.11.0] - 2026-11-29

### Agregado
- **`vibe-verify-governor` (`1.0.0` → `1.1.0`)**: Auditoría determinista de código limpio, complejidad ciclomática, índice CRAP y duplicación DRY integrada en el flujo de verificación:
  - **Clean Code & CRAP < 10 Gate (`--audit-clean` y `--verify --audit-clean`)**: Calcula complejidad ciclomática de McCabe (`CC <= 10`), índice `CRAP < 10` con detección heurística de pruebas (`detect_repo_test_mentions`), profundidad de anidamiento (`> 4`), longitud de función (`> 65` líneas), aridad de parámetros (`> 6`) y código inalcanzable (`DEAD_UNREACHABLE_CODE`) vía AST en Python y análisis léxico políglota (TS/JS/Go/Rust).
  - **Detector DRY (`DRY_DUPLICATE_CODE_BLOCK`)**: Identifica bloques duplicados de 8 líneas normalizadas por ventana deslizante sin dependencias externas (100% Python 3.10+ stdlib).

### Cambiado
- **Compuerta y documentación bilingüe de `vibe-verify-governor`**: Actualizada `LOCAL_VERSION = "1.1.0"` en `scripts/check_update.py`, así como `catalog.json`, `skills/vibe-verify-governor/README.md`, `skills/vibe-verify-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.10.0` → `2.11.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.10.0] - 2026-11-29

### Agregado
- **`token-economy-governor` (`1.1.0` → `1.2.0`)**: Compilador determinista de relevo entre sesiones y reanudación criptográfica por agotamiento de cuota o ventana de contexto:
  - **Cross-Agent Handoff Compiler (`--handoff`)**: Genera `.agent/HANDOFF.md` (`<300` tokens) y `.agent/handoff-state.json` consolidando jerarquía `L1` (`session-codeledger.json` + último puntero `.agent/recovery-vault/`), `L2` (estado de compuertas `.agent/*-ledger.json`) y `L3` (ADRs `ACCEPTED` y `feature_locks`), con redacción automática de credenciales y tokens ABCT (`stl_agt_*`, `stl_*`, `Bearer`, `ghp_*`, `sk-*` → `[REDACTED_CREDENTIAL]`).
  - **Cryptographic Resume & Drift Detector (`--resume`)**: Calcula y verifica `tree_sig` (`HEAD` + archivos modificados/no rastreados) al iniciar una nueva sesión o cambiar de runtime, alertando si hubo cambios manuales externos fuera de sesión.

### Cambiado
- **Compuerta y documentación bilingüe de `token-economy-governor`**: Actualizada `LOCAL_VERSION = "1.2.0"` en `scripts/check_update.py`, así como `catalog.json`, `skills/token-economy-governor/README.md`, `skills/token-economy-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.9.0` → `2.10.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.10.0] - 2026-11-29

### Agregado
- **`token-economy-governor` (`1.1.0` → `1.2.0`)**: Compilador determinista de relevo entre sesiones y reanudación criptográfica por agotamiento de cuota o ventana de contexto:
  - **Cross-Agent Handoff Compiler (`--handoff`)**: Genera `.agent/HANDOFF.md` (`<300` tokens) y `.agent/handoff-state.json` consolidando jerarquía `L1` (`session-codeledger.json` + último puntero `.agent/recovery-vault/`), `L2` (estado de compuertas `.agent/*-ledger.json`) y `L3` (ADRs `ACCEPTED` y `feature_locks`), con redacción automática de credenciales y tokens ABCT (`stl_agt_*`, `stl_*`, `Bearer`, `ghp_*`, `sk-*` → `[REDACTED_CREDENTIAL]`).
  - **Cryptographic Resume & Drift Detector (`--resume`)**: Calcula y verifica `tree_sig` (`HEAD` + archivos modificados/no rastreados) al iniciar una nueva sesión o cambiar de runtime, alertando si hubo cambios manuales externos fuera de sesión.

### Cambiado
- **Compuerta y documentación bilingüe de `token-economy-governor`**: Actualizada `LOCAL_VERSION = "1.2.0"` en `scripts/check_update.py`, así como `catalog.json`, `skills/token-economy-governor/README.md`, `skills/token-economy-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.9.0` → `2.10.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.9.0] - 2026-11-29

### Agregado
- **`api-mcp-cli-architect` (`1.0.0` → `1.1.0`)**: Nuevas capacidades deterministas para consulta externa segura y descubrimiento de capacidades MCP:
  - **Enrutamiento y Sanitización de Documentación Externa (`--reach-doc`)**: Bloqueo SSRF (`localhost`, `127.0.0.1`, `169.254.169.254`, rangos privados), prioridad `.md` / `/llms.txt`, soporte de token ABCT en `docs.bysentinel.dev` (`--abct-token` / `SENTINEL_ABCT_TOKEN`), eliminación de scripts/estilos/comentarios HTML/Unicode RTL y neutralización de *Indirect Prompt Injection* (`[REDACTED_PROMPT_INJECTION_VECTOR]`) con respaldo en `.agent/recovery-vault/reach-<hash>.md`.
  - **Descubrimiento Guiado de Clientes MCP Faltantes (`--check-mcp-reach --intent`)**: Inspección de `.mcp.json` y emisión de 6 arquetipos `SAFE_MCP_ARCHETYPES` pre-blindados (`@pinned`, sin `sh -c`, secretos vía `${ENV_VAR}`).

### Cambiado
- **Compuerta y documentación bilingüe de `api-mcp-cli-architect`**: Actualizada `LOCAL_VERSION = "1.1.0"` en `scripts/check_update.py`, así como `catalog.json`, `skills/api-mcp-cli-architect/README.md`, `skills/api-mcp-cli-architect/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.8.0` → `2.9.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.9.0] - 2026-11-29

### Agregado
- **`api-mcp-cli-architect` (`1.0.0` → `1.1.0`)**: Nuevas capacidades deterministas para consulta externa segura y descubrimiento de capacidades MCP:
  - **Enrutamiento y Sanitización de Documentación Externa (`--reach-doc`)**: Bloqueo SSRF (`localhost`, `127.0.0.1`, `169.254.169.254`, rangos privados), prioridad `.md` / `/llms.txt`, soporte de token ABCT en `docs.bysentinel.dev` (`--abct-token` / `SENTINEL_ABCT_TOKEN`), eliminación de scripts/estilos/comentarios HTML/Unicode RTL y neutralización de *Indirect Prompt Injection* (`[REDACTED_PROMPT_INJECTION_VECTOR]`) con respaldo en `.agent/recovery-vault/reach-<hash>.md`.
  - **Descubrimiento Guiado de Clientes MCP Faltantes (`--check-mcp-reach --intent`)**: Inspección de `.mcp.json` y emisión de 6 arquetipos `SAFE_MCP_ARCHETYPES` pre-blindados (`@pinned`, sin `sh -c`, secretos vía `${ENV_VAR}`).

### Cambiado
- **Compuerta y documentación bilingüe de `api-mcp-cli-architect`**: Actualizada `LOCAL_VERSION = "1.1.0"` en `scripts/check_update.py`, así como `catalog.json`, `skills/api-mcp-cli-architect/README.md`, `skills/api-mcp-cli-architect/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.8.0` → `2.9.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.8.0] - 2026-11-29

### Agregado
- **`spec-lock-governor` (`1.0.0` → `1.1.0`)**: Nuevas capacidades deterministas para gobernanza arquitectónica y continuidad entre sesiones:
  - **Registros de Decisiones Arquitectónicas (ADRs)**: Comandos `--record-adr`, `--list-adrs` y `--supersede-adr` almacenados en `.agent/spec-locks.json`, con exposición automática de ADRs `ACCEPTED` en `run_pre_flight_check()` (`--pre-flight`).
  - **Compilador de Handoff entre Sesiones (`--compile-handoff`)**: Genera `.agent/CONTEXT_HANDOFF.md` (`<250` tokens) consolidando rama Git, archivos modificados, ADRs vigentes, `feature_locks`, compuertas `.agent/*.json` y siguientes pasos.

### Cambiado
- **Compuerta y documentación bilingüe de `spec-lock-governor`**: Actualizada `LOCAL_VERSION = "1.1.0"` en `scripts/check_update.py`, así como `catalog.json`, `skills/spec-lock-governor/README.md`, `skills/spec-lock-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.7.0` → `2.8.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.7.0] - 2026-11-29

### Agregado
- **`token-economy-governor` (`1.0.0` → `1.1.0`)**: Nuevas capacidades deterministas para economía bidireccional de tokens:
  - **Session CodeLedger (`--record-touch`, `--session-ledger`)**: Memoria de archivos leídos/modificados por sesión en `.agent/session-codeledger.json` con firma SHA-256 `node_sig` y bandera `"re_read_needed": false` para evitar relecturas redundantes.
  - **Delegación Mecánica de Scripts (`--delegate-script`)**: Ejecución confinada en `.agent/auto-scripts/` (timeout `60s`) con respaldo completo en `.agent/recovery-vault/` y retorno de digest JSON compacto.
  - **Cierre *Unslop* (`--turn-summary`)**: Resumen ultracompacto con `git status --porcelain`, `git diff --stat` y perfil activo para cerrar turnos basándose en hechos de terminal y rutas tocadas.
  - **Compuerta de Actualización (`scripts/check_update.py`)**: Script estándar con caché de 24 h en `assets/`.

### Cambiado
- **Automatic Clarity Override en `token-economy-governor`**: Añadidas excepciones explícitas para entregar sin truncamiento bloques SQL (`UP` + `DOWN`) exigidos por `db-migration-governor` y tablas de aprobación humana exigidas por `sec-perf-governor`, conservando intactas todas las firmas y flags bloqueados por `spec-lock-governor`.
- **Catálogo y documentación bilingüe**: Actualizada la versión de `token-economy-governor` a `1.1.0` en `catalog.json`, `skills/token-economy-governor/README.md`, `skills/token-economy-governor/README.es.md`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`.
- **Versión del cluster (`2.6.0` → `2.7.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz.

## [2.6.0] - 2026-11-29

### Agregado
- **Nueva skill `db-migration-governor` (`v1.0.0`)**: Auditor determinista de esquemas ORM/SQL, cortafuegos DDL *zero-downtime* de 10 reglas y compilador obligatorio de migraciones SQL ejecutables (`UP` + `ROLLBACK`) mediante `.agent/db-schema-ledger.json`:
  - **Descubrimiento políglota y diff `O(Delta)`**: Parsers para `schema.prisma`, Drizzle (`pgTable`/`mysqlTable`/`sqliteTable`), Python ORMs (SQLAlchemy/Django/SQLModel) y `.sql` crudo sin quemar ventana de contexto.
  - **Compilador multi-dialecto (`--compile-sql`)**: Emite scripts idempotentes y transaccionales (`postgresql`, `mysql`, `sqlite`) en `.agent/migrations/` junto con `delivery_markdown` para garantizar *Clarity Override* en la respuesta final al usuario.
  - **Cortafuegos de 10 reglas + Registro de consultas (`--register-query`)**: Bloquea `DROP`/`TRUNCATE` sin aprobación, URIs con credenciales hardcodeadas, interpolación SQL (`CWE-89`), `ADD COLUMN ... NOT NULL` sin `DEFAULT`, columnas `password`/PII en texto plano, tablas sin llave primaria, `DELETE`/`UPDATE` sin `WHERE`, llaves foráneas sin índice, omisiones de `deleted_at`/`tenant_id` e índices sin `CONCURRENTLY`/`IF NOT EXISTS`.
  - Documentación bilingüe (`README.md`, `README.es.md`), referencia técnica (`references/REFERENCE.md`), verificador de actualizaciones (`scripts/check_update.py`) y symlinks locales instalados.

### Cambiado
- **Catálogo del cluster (`15` → `16` skills activas)**: Registrada `db-migration-governor` en `catalog.json`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`, incluyendo `db-migration` en los diagramas Mermaid de arquitectura.
- **Compatibilidad interna en `api-mcp-cli-architect`**: Añadidos `db_migration_engine.py` y `cluster_sync_engine.py` a `SELF_ENGINE_FILES` en `skills/api-mcp-cli-architect/scripts/interface_engine.py` para evitar falsos positivos sobre literales regex DDL.
- **Versión del cluster (`2.5.0` → `2.6.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz manteniendo sin cambios las versiones individuales de las skills.

## [2.5.0] - 2026-11-29

### Agregado
- **Nueva skill `api-mcp-cli-architect` (`v1.0.0`)**: Arquitecto hexagonal determinista de transportes, scaffolder seguro (`--scaffold-suite` / `--scaffold` en Python y TypeScript) y auditor de protocolo de 21 reglas con *Risk Score* (`0–100`) en `.agent/interface-ledger.json` y *handshake* con `.agent/backend-ledger.json`:
  - **7 reglas API (`API_*`)**: Guardias de autenticación en mutaciones, filtrado anti-SSRF/metadata (`169.254.169.254`), validación de esquema, bloqueo de CORS comodín con credenciales, sobres de error RFC 9457 (`application/problem+json`), controladores delgados y límites de tasa/payload.
  - **8 reglas MCP (`MCP_*`)**: Pureza JSON-RPC 2.0 en `stdio` (`stderr` exclusivo), firewall anti-AutoMalTool y contrabando Unicode/RTL, bloqueo de *Tool Shadowing* (`AML.T0086`), protección de `.mcp.json` (`CVE-2025-6514`, paquetes sin versión fija, secretos literales), aislamiento HTTP y limpieza de efectos secundarios.
  - **6 reglas CLI (`CLI_*`)**: Prohibición de `shell=True`, sanitización de entorno en subprocesos (`build_sanitized_env`), confinamiento al workspace y plano de control, `--dry-run`/`--confirm`, `--timeout` y salida `--json` pura en `stdout`.
  - Documentación bilingüe (`README.md`, `README.es.md`), referencia técnica (`references/REFERENCE.md`), verificador de actualizaciones (`scripts/check_update.py`) y symlinks locales instalados.

### Cambiado
- **Catálogo del cluster (`14` → `15` skills activas)**: Registrada `api-mcp-cli-architect` en `catalog.json`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`, incluyendo `api-mcp-cli` en los diagramas Mermaid de arquitectura.
- **Versión del cluster (`2.4.0` → `2.5.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz manteniendo sin cambios las versiones individuales de las skills.

## [2.4.0] - 2026-11-29

### Agregado
- **Nueva skill `spec-lock-governor` (`v1.0.0`)**: Gobernanza determinista de congelamiento de contratos e invariantes anti-regresión en sesiones de vibecoding:
  - Extracción AST/léxica de contratos públicos en modo `--mode interface` (exportaciones, firmas, rutas HTTP y flags CLI) y bloqueo byte-a-byte SHA-256 en `--mode strict`.
  - Invariantes semánticos personalizados (`--must-contain` / `--must-not-contain`) e historial persistente en `.agent/spec-locks.json`.
  - Escudo automático del plano de control (`--shield-control-plane`) para `CLAUDE.md`, `AGENTS.md`, `catalog.schema.json` y `scripts/validate-skills.sh`.
  - Documentación bilingüe (`README.md`, `README.es.md`), referencia técnica (`references/REFERENCE.md`), verificador de actualizaciones (`scripts/check_update.py`) e instalación mediante enlaces simbólicos locales.

### Cambiado
- **Catálogo del cluster (`13` → `14` skills activas)**: Registrada `spec-lock-governor` en `catalog.json`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md`, incluyendo el nodo `SpecLock` en los diagramas Mermaid de arquitectura.
- **Versión del cluster (`2.3.0` → `2.4.0`)**: Bump SemVer `minor` aplicado en `package.json`, `version.txt`, `catalog.json` y badges raíz manteniendo sin cambios las versiones individuales de las skills.

## [2.3.0] - 2026-11-29

### Añadido
- Integración de la skill oficial `backend-core-governor` (`v1.0.0`) en `skills/backend-core-governor/` (`backend_engine.py`, `check_update.py`, `REFERENCE.md` y documentación bilingüe `README.md`/`README.es.md`) para auditar paridad 100% contra `.env.example` (`--audit-env`, `--sync-env-example`), bloquear secretos en prefijos públicos de cliente, purgar mocks temporales de vibecoding (`--audit-mocks`), validar migraciones/DDL y resiliencia HTTP por AST Python (`--audit-data`), y exportar `.agent/backend-ledger.json` para handshake con constructores API, MCP y CLI.

### Cambiado
- Actualización del catálogo maestro en `catalog.json`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md` de `12` a `13` skills activas, incorporando `backend-core` dentro del nodo de Domain Skills en el diagrama Mermaid.
- Bump SemVer `minor` de `2.2.0` a `2.3.0` en `package.json`, `version.txt`, `catalog.json` (`cluster.version`) y badges principales de `README.md` / `README.es.md`.

## [2.3.0] - 2026-11-29

### Añadido
- Integración de la skill oficial `backend-core-governor` (`v1.0.0`) en `skills/backend-core-governor/` (`backend_engine.py`, `check_update.py`, `REFERENCE.md` y documentación bilingüe `README.md`/`README.es.md`) para auditar paridad 100% contra `.env.example` (`--audit-env`, `--sync-env-example`), bloquear secretos en prefijos públicos de cliente, purgar mocks temporales de vibecoding (`--audit-mocks`), validar migraciones/DDL y resiliencia HTTP por AST Python (`--audit-data`), y exportar `.agent/backend-ledger.json` para handshake con constructores API, MCP y CLI.

### Cambiado
- Actualización del catálogo maestro en `catalog.json`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md` de `12` a `13` skills activas, incorporando `backend-core` dentro del nodo de Domain Skills en el diagrama Mermaid.
- Bump SemVer `minor` de `2.2.0` a `2.3.0` en `package.json`, `version.txt`, `catalog.json` (`cluster.version`) y badges principales de `README.md` / `README.es.md`.

## [2.2.0] - 2026-11-29

### Añadido
- Integración de la skill oficial `vibe-verify-governor` (`v1.0.0`) en `skills/vibe-verify-governor/` (`verify_engine.py`, `check_update.py`, `REFERENCE.md` y documentación bilingüe `README.md`/`README.es.md`) con snapshots sombra en Git (`--snapshot`), cortafuegos anti-slop/secretos (`--audit-slop`), compilación políglota por radio de impacto vía `.agent/topology-index.json` (`--verify`), ejecutor con timeout/bóveda `.agent/recovery-vault/` (`--test-cmd`) y *circuit breaker* con rollback atómico (`.agent/verify-ledger.json`).
- Integración de la skill oficial `sec-perf-governor` (`v1.0.0`) en `skills/sec-perf-governor/` (`sec_perf_engine.py`, `check_update.py`, `REFERENCE.md` y documentación bilingüe `README.md`/`README.es.md`) con cobertura aditiva SHA-256 en `.agent/sec-perf-ledger.json`, 10 clases de auditoría OWASP/CWE/AI-LLM y rendimiento (`RESOURCE-EXHAUSTION-*`), veredictos adversariales tri-estado (`confirmed`, `needs_validation`, `rejected`), invariante estético UX y compuerta humana previa a parches.

### Cambiado
- Actualización del catálogo maestro en `catalog.json`, `skills/README.md`, `skills/README.es.md`, `README.md` y `README.es.md` de `10` a `12` skills activas, incorporando ambos gobernadores antes de `semver-governor` en el diagrama Mermaid de arquitectura.
- Bump SemVer `minor` de `2.1.1` a `2.2.0` en `package.json`, `version.txt`, `catalog.json` (`cluster.version`) y badges principales de `README.md` / `README.es.md`.

## [2.1.1] - 2026-11-29

### Añadido
- Estandarización bilingüe de todos los README del repositorio (inglés como `README.md` principal + espejo en español `README.es.md`) en el catálogo `skills/` (`skills/README.md` y `skills/README.es.md`) y en las 10 skills activas (`artisan-web-design`, `git-push-governor`, `i18n-governor`, `project-architect-governor`, `readme-generator`, `semver-governor`, `seo-aeo-geo-content-architect`, `theme-style-governor`, `token-economy-governor` y `version-sync`).

### Cambiado
- Actualización de enlaces en `README.md` y `README.es.md` raíz hacia los respectivos pares `README.md` / `README.es.md` del catálogo y de cada skill.
- Bump SemVer `patch` de `2.1.0` a `2.1.1` en `package.json`, `version.txt`, `catalog.json` (`cluster.version`) y badges de portada.

## [2.1.0] - 2026-11-29

### Añadido
- Integración de la skill canónica universal `theme-style-governor` (`v2.0.0`) en `skills/theme-style-governor/` (`assets/themes-presets.json` exclusivo `light`/`dark` con auto-detección del sistema operativo `system`, 7 subcarpetas dentro de `/styles/` o `/themes/`, blindaje `layouts/responsive.css`, escáneres `--scan-hardcoded` y `--scan-responsive`, auditor `--audit` con paridad 100% + WCAG AA y compilador `--compile`).
- Integración de la skill canónica universal `project-architect-governor` (`v2.0.0`, sucesora de `project-init`) en `skills/project-architect-governor/` (`assets/repo-templates.json` con 6 plantillas de proyecto y 5 overlays de dispositivos `phone`/`tablet`/`desktop`/`tv`/`watch`, motor `architect_engine.py` con `--inspect`, `--grill-tree`, `--scaffold`, `--doctor` y handshake automático con `i18n-governor` y `theme-style-governor`).

### Cambiado
- Actualización del catálogo maestro en `catalog.json`, `skills/README.md`, `README.md` y `README.es.md` de `8` a `10` skills activas.
- Bump SemVer de `2.0.0` a `2.1.0` en `package.json`, `version.txt`, `catalog.json` (`cluster.version`) y badges de `README.md` / `README.es.md`.

## [2.0.0] - 2026-11-29

### Añadido
- Reinicio limpio del repositorio como cluster oficial de skills del equipo de **Sentinel México** estableciendo la versión base en `2.0.0`.
- Integración de la super-skill canónica `artisan-web-design` (`v1.0.0`) en `skills/artisan-web-design/` con runner `check_update.py`, motor determinista `design_engine.py` (`--deal`, `--init-contracts`, `--lint`, `--guide`), 18 arquetipos en `assets/archetypes.json`, tokens `OKLCH`/`light-dark()` en `assets/tokens-base.css` y 5 manuales de referencia.
- Integración de la skill canónica `seo-aeo-geo-content-architect` (`v1.0.0`) en `skills/seo-aeo-geo-content-architect/` con runner `check_update.py`, motor determinista `seo_geo_aeo_engine.py` (`--lint`, `--validate-schema`, `--governance`), plantillas JSON-LD `@graph` y 3 manuales de referencia.
- Integración de la skill canónica `token-economy-governor` (`v1.0.0`) en `skills/token-economy-governor/` con motor `economy_engine.py` (índice topológico incremental `O(Delta)`, matriz DSM, subgrafos `--query`, bóveda `--exec-digest`/`--restore`, compactación `--shrink-doc` y perfiles `--profile`).
- Integración de la skill empresarial `semver-governor` (`v2.0.0`) en `skills/semver-governor/` con `check_update.py` y `semver_bump.py` (análisis heurístico de impacto en `git diff`, soporte políglota multi-manifiesto, graduación de hito `>= 1.0.0`, ledger anti-inflación, pre-releases, reclasificación y rollback atómico).
- Integración de la skill empresarial `git-push-governor` (`v2.0.0`) en `skills/git-push-governor/` con `check_update.py` y `push_governor.py` (descubrimiento de ramas, lectura/cierre de `.agent/semver-ledger.json`, changelogs duales idempotentes, hooks pre-push y sincronización multi-rama).
- Integración de la skill empresarial `version-sync` (`v2.0.0`) en `skills/version-sync/` con `check_update.py` y `sync_version.py` (resolución dual vía `.agent/semver-ledger.json`, escáner agnóstico con escudo de changelogs/lockfiles, auditor `--verify` y rollback atómico).
- Integración de la skill empresarial `readme-generator` (`v2.0.0`) en `skills/readme-generator/` con `check_update.py` y `readme_engine.py` (selector interactivo ES/EN/Bilingüe y 3 módulos opcionales, +25 badges `for-the-badge`, bloques `SENTINEL:CUSTOM`, cadencia de 5 cambios y auditor `--verify`).
- Integración de la skill universal `i18n-governor` (`v2.0.0`) en `skills/i18n-governor/` con catálogo oficial de 51 idiomas (`assets/languages-51.json`), `check_update.py` y `i18n_manager.py` (configuración en `.agent/i18n-config.json`, normalización a `/locale/`, escáner `--scan-hardcoded`, extracción `--get-diff`, parches `--apply-patch` y auditoría de paridad 100%).
- Scripts oficiales de repositorio en `scripts/validate-skills.sh` y `scripts/install-skill.sh`.
- Catálogo estructurado en `catalog.json` validado mediante `catalog.schema.json` e indexado en `skills/README.md`.
- Definición de 10 categorías iniciales para el equipo: `arquitectura`, `automatizacion`, `calidad`, `contenido`, `diseno`, `documentacion`, `gobernanza`, `localizacion`, `operaciones` y `seguridad`.
- Plantilla base `templates/skill-template/SKILL.md` en español conforme al estándar `agentskills.io`.
- Documentación principal en español en `README.md` y licencia MIT en `LICENSE`.
- Generación bilingüe espejo mediante `readme-generator` (`v2.0.0`): `README.md` primario en inglés y `README.es.md` en español con arquitectura Mermaid, badges `for-the-badge` y enlaces verificados.
