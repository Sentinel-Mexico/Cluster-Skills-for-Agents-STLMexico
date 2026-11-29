# Gobernador de Contratos y Bloqueo de Specs (`spec-lock-governor`)

[![Version](https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge)](SKILL.md)
[![Standard](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge)](https://agentskills.io)
[![Category](https://img.shields.io/badge/Category-gobernanza-0EA5E9?style=for-the-badge)](../README.es.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../../LICENSE)

> 🌐 **Language / Idioma:** [English](README.md) | [Español](README.es.md)

Gobernador determinista de congelamiento de funcionalidades, invariantes de contrato AST/políglota y escudo del plano de control (`v1.0.0`) para evitar amnesia de sesión y regresiones durante vibecoding.

---

## Resumen

`spec-lock-governor` congela módulos aprobados por el usuario dentro de `.agent/spec-locks.json`. Bajo bloqueos `interface`, permite optimizar la implementación interna o añadir nuevas funciones, pero bloquea determinísticamente la eliminación de símbolos públicos, ruptura de firmas, borrado de rutas HTTP o flags CLI e incumplimiento de aserciones regex. Con bloqueos `strict` y `--shield-control-plane`, protege archivos críticos mediante hash SHA-256.

---

## Capacidades Clave

- **Congelamiento de Contratos (`--lock --mode interface`):** Extrae firmas AST públicas (Python, TS/JS, Go, Rust, Shell), claves JSON, endpoints HTTP y flags CLI verificando compatibilidad hacia atrás.
- **Bloqueo Estricto Inmutable (`--lock --mode strict`):** Garantiza inmutabilidad byte a byte mediante SHA-256.
- **Invariantes Semánticos Regex (`--must-contain`, `--must-not-contain`):** Ancla patrones obligatorios o prohibidos sobre archivos protegidos.
- **Escudo del Plano de Control (`--shield-control-plane`):** Protege automáticamente `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `.windsurfrules`, `catalog.schema.json` y `scripts/validate-skills.sh`.
- **Pre-Flight y Verificación Post-Edición (`--pre-flight`, `--verify`):** Consulta restricciones y dependientes a 1 salto en `.agent/topology-index.json` antes de editar y bloquea regresiones antes de `vibe-verify-governor` y `semver-governor`.
- **Evolución con Aprobación Humana (`--refresh-lock`, `--unlock`):** Requiere autorización explícita y motivo documentado `--reason` para modificar o liberar un bloqueo.
- **Compuerta de Auto-Actualización (24 h):** Incluye [`scripts/check_update.py`](scripts/check_update.py) con caché local y fallback offline silencioso.

---

## Estructura de Archivos

```text
spec-lock-governor/
├── SKILL.md                      # Contrato canónico YAML y reglas de desbloqueo
├── README.md                     # Documentación principal en inglés
├── README.es.md                  # Espejo de documentación en español
├── scripts/
│   ├── check_update.py           # Compuerta de verificación de versión (24 h)
│   └── spec_lock_engine.py       # Motor de congelamiento, verificación AST y escudo
├── assets/                       # Directorio de caché local y recursos runtime
└── references/
    └── REFERENCE.md              # Aritmética de compatibilidad de firmas y códigos de error
```

---

## Uso y Comandos CLI

```bash
# 0. Verificar actualizaciones de la skill (Etapa 0)
python3 skills/spec-lock-governor/scripts/check_update.py --soft

# 1. Activar escudo del plano de control y congelar contratos de una funcionalidad
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --shield-control-plane
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . \
  --lock --feature "core-engine" --mode interface --files src/service.py --must-contain "@require_auth"

# 2. Inspeccionar restricciones activas antes de editar un archivo
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --pre-flight src/service.py

# 3. Verificar cumplimiento contra bloqueos activos y consultar estado
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --verify
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --status

# 4. Actualizar o liberar un bloqueo solo tras aprobación explícita del usuario
python3 skills/spec-lock-governor/scripts/spec_lock_engine.py --root . --refresh-lock "core-engine" --reason "Cambio aprobado"
```

---

## Instalación

```bash
./scripts/install-skill.sh --skill spec-lock-governor --providers universal,antigravity,claude-code --scope project --method symlink --force
```

---

[← Catálogo de Skills](../README.es.md) · [Raíz del Clúster](../../README.es.md) · [Contrato (`SKILL.md`)](SKILL.md)
