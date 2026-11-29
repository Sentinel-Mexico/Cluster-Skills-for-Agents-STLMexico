# Arquitecto de API, MCP y CLI (`api-mcp-cli-architect`)

[![Version](https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge)](SKILL.md)
[![Standard](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge)](https://agentskills.io)
[![Category](https://img.shields.io/badge/Category-arquitectura-0EA5E9?style=for-the-badge)](../README.es.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../../LICENSE)

> 🌐 **Language / Idioma:** [English](README.md) | [Español](README.es.md)

Arquitecto hexagonal determinista de transportes, generador seguro (`--scaffold-suite` / `--scaffold`) y auditor de protocolo de 21 reglas (`v1.0.0`) para **APIs HTTP/REST**, **Servidores Model Context Protocol (MCP)** y **CLIs POSIX nativas para agentes**.

---

## Resumen

`api-mcp-cli-architect` evita endpoints inconsistentes, envenenamiento encubierto en servidores MCP y wrappers CLI inseguros durante sesiones de vibecoding. Consume servicios de dominio verificados desde `.agent/backend-ledger.json` (generado por `backend-core-governor`), centraliza guardias de seguridad en contratos compartidos (`contracts.py` / `contracts.ts`), evalúa los tres medios de transporte con un *Risk Score* (`0–100`) en `.agent/interface-ledger.json` y prepara contratos listos para `spec-lock-governor`.

---

## Capacidades Clave

- **Suite Hexagonal Unificada (`--scaffold-suite`):** Genera módulos coherentes (`contracts`, `api_router`, `mcp_server`, `cli_main`) en Python o TypeScript conectados a `.agent/backend-ledger.json`.
- **Escudo de Frontera API (7 Reglas):** Exige autenticación en mutaciones, validación estricta de esquemas, límites de tasa y payload, filtrado anti-SSRF (`169.254.169.254`), CORS seguro, controladores delgados y sobres de error **RFC 9457 (`application/problem+json`)**.
- **Escudo MCP y Anti-Envenenamiento (8 Reglas):** Protege la pureza JSON-RPC 2.0 en `stdio` (`stderr` exclusivo para logs), bloquea inyecciones AutoMalTool y contrabando Unicode/RTL, impide *Tool Shadowing* (`AML.T0086`) y detecta inyección de comandos en `.mcp.json` (`CVE-2025-6514`), paquetes sin versión fija, secretos en texto plano y binds HTTP `0.0.0.0` sin autenticación.
- **Escudo CLI POSIX Nativo para Agentes (6 Reglas):** Bloquea `shell=True`, limpia secretos ambientales mediante `build_sanitized_env()`, confina escrituras al workspace protegiendo archivos del plano de control y exige `--dry-run`/`--confirm`, `--timeout` y salida `--json` pura en `stdout`.
- **Auditoría Simétrica Full y Delta (`--audit`, `--audit-api`, `--audit-mcp`, `--audit-cli`):** Calcula puntajes de riesgo (`0–100`) y veredictos `PASSED` / `PASSED_WITH_WARNINGS` / `BLOCKED`.
- **Compuerta de Auto-Actualización (24 h):** Incluye [`scripts/check_update.py`](scripts/check_update.py) con caché local y fallback offline silencioso.

---

## Estructura de Archivos

```text
api-mcp-cli-architect/
├── SKILL.md                      # Contrato canónico YAML e invariantes de transporte
├── README.md                     # Documentación principal en inglés
├── README.es.md                  # Espejo de documentación en español
├── scripts/
│   ├── check_update.py           # Compuerta de verificación de versión (24 h)
│   └── interface_engine.py       # Generador hexagonal y auditor de seguridad (21 reglas)
├── assets/                       # Directorio de caché local y recursos runtime
└── references/
    └── REFERENCE.md              # Diagrama hexagonal y matriz de 21 reglas de seguridad
```

---

## Uso y Comandos CLI

```bash
# 0. Verificar actualizaciones de la skill (Etapa 0)
python3 skills/api-mcp-cli-architect/scripts/check_update.py --soft

# 1. Auditoría completa o delta de 21 reglas sobre API, MCP (.mcp.json + servidores) y CLI
python3 skills/api-mcp-cli-architect/scripts/interface_engine.py --root . --audit
python3 skills/api-mcp-cli-architect/scripts/interface_engine.py --root . --audit --mode delta
python3 skills/api-mcp-cli-architect/scripts/interface_engine.py --root . --status

# 2. Generar suite hexagonal unificada de 4 archivos (Python o TypeScript)
python3 skills/api-mcp-cli-architect/scripts/interface_engine.py --root . \
  --scaffold-suite python --name "core-gateway" --output-dir src/interfaces

# 3. Generar un adaptador individual endurecido
python3 skills/api-mcp-cli-architect/scripts/interface_engine.py --root . \
  --scaffold mcp-ts --name "billing-mcp" --output src/interfaces/mcp_server.ts
```

---

## Instalación

```bash
./scripts/install-skill.sh --skill api-mcp-cli-architect --providers universal,antigravity,claude-code --scope project --method symlink --force
```

---

[← Catálogo de Skills](../README.es.md) · [Raíz del Clúster](../../README.es.md) · [Contrato (`SKILL.md`)](SKILL.md)
