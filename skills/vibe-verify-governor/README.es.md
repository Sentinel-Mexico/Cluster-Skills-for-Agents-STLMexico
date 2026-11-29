# Gobernador de Verificación Runtime (`vibe-verify-governor`)

[![Version](https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge)](SKILL.md)
[![Standard](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge)](https://agentskills.io)
[![Category](https://img.shields.io/badge/Category-calidad-0EA5E9?style=for-the-badge)](../README.es.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../../LICENSE)

> 🌐 **Language / Idioma:** [English](README.md) | [Español](README.es.md)

Compuerta determinista de verificación en tiempo de ejecución, cortafuegos anti-slop/alucinaciones, compilación por radio de impacto y *circuit breaker* con rollback atómico (`v1.0.0`) para flujos de vibecoding.

---

## Resumen

`vibe-verify-governor` cierra la brecha entre las *Domain Skills* de implementación y `semver-governor`. Antes de aceptar un entregable o iniciar un release, crea snapshots sombra no destructivos (`--snapshot`), escanea truncamientos del LLM, conflictos Git, debuggers olvidados y secretos de alta entropía (`--audit-slop`), valida compilación en archivos modificados y dependientes entrantes desde `.agent/topology-index.json` (`--verify`), ejecuta suites de pruebas con timeout y bóveda `.agent/recovery-vault/` (`--test-cmd`), y abre un *circuit breaker* ante bucles repetitivos de error.

---

## Capacidades Clave

- **Snapshots Sombra Pre-Flight (`--snapshot`):** Registra checkpoints inmutables vía `git stash create` en `.agent/verify-ledger.json` sin ensuciar el historial de ramas.
- **Cortafuegos Anti-Slop y Seguridad (`--audit-slop`):** Bloquea comentarios truncados con elipsis, stubs inconclusos, marcadores de conflicto, `debugger`/`breakpoint()`, imports rotos y credenciales de alta entropía ($H \ge 3.65$).
- **Compilación Políglota y Radio de Impacto (`--verify`):** Cruza dependientes `in<-` en `.agent/topology-index.json` y verifica sintaxis/tipos en Python (`ast` + `py_compile`), JSON (`json.loads`), Bash (`bash -n`), JS (`node --check`), TypeScript (`tsc --noEmit`) y Rust (`cargo check`).
- **Ejecutor Aislado con Timeout (`--test-cmd`, `--timeout`):** Filtra comandos destructivos, limpia secretos de entorno, aplica límite de tiempo y archiva logs crudos en `.agent/recovery-vault/`.
- **Circuit Breaker Anti-Espiral (`--rollback`, `--reset-circuit`):** Pasa a estado `OPEN` tras 2 huellas idénticas seguidas o 3 fallos consecutivos, obligando a restaurar snapshot o documentar causa raíz.
- **Compuerta de Auto-Actualización (24 h):** Incluye [`scripts/check_update.py`](scripts/check_update.py) con caché local y fallback offline silencioso.

---

## Estructura de Archivos

```text
vibe-verify-governor/
├── SKILL.md                      # Contrato canónico YAML y protocolo de verificación
├── README.md                     # Documentación principal en inglés
├── README.es.md                  # Espejo de documentación en español
├── scripts/
│   ├── check_update.py           # Compuerta de verificación de versión (24 h)
│   └── verify_engine.py          # Motor de cortafuegos, compilación, sandbox y circuit breaker
├── assets/                       # Directorio de caché local y recursos runtime
└── references/
    └── REFERENCE.md              # Especificación formal, máquina de estados y reglas de seguridad
```

---

## Uso y Comandos CLI

```bash
# 0. Verificar actualizaciones de la skill (Etapa 0)
python3 skills/vibe-verify-governor/scripts/check_update.py --soft

# 1. Crear snapshot sombra no destructivo previo a ediciones
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --snapshot "pre-feature-checkpoint"

# 2. Ejecutar únicamente el cortafuegos estático anti-slop y secretos
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --audit-slop

# 3. Verificación completa: compilación, radio de impacto y pruebas con timeout
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --verify --test-cmd "bash ./scripts/validate-skills.sh"

# 4. Consultar ledger, revertir al último snapshot o reiniciar circuit breaker
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --status
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --rollback
python3 skills/vibe-verify-governor/scripts/verify_engine.py --root . --reset-circuit --reason "Causa raíz resuelta"
```

---

## Instalación

```bash
./scripts/install-skill.sh --skill vibe-verify-governor --providers universal,antigravity,claude-code --scope project --method symlink --force
```

---

[← Catálogo de Skills](../README.es.md) · [Raíz del Clúster](../../README.es.md) · [Contrato (`SKILL.md`)](SKILL.md)
