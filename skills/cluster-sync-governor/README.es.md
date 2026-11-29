# Gobernador de Sincronización del Clúster (`cluster-sync-governor`)

[![Version](https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge)](SKILL.md)
[![Standard](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge)](https://agentskills.io)
[![Category](https://img.shields.io/badge/Category-gobernanza-0EA5E9?style=for-the-badge)](../README.es.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../../LICENSE)

> 🌐 **Language / Idioma:** [English](README.md) | [Español](README.es.md)

Auditor de colisiones semánticas de activación y reconciliador determinista del catálogo del clúster (`v1.0.0`) entre `skills/*/SKILL.md`, `scripts/check_update.py` y `catalog.json`.

---

## Capacidades Clave

- **Reconciliación Automática (`--reconcile-catalog --auto-fix`):** Audita y corrige inconsistencias de versión entre `SKILL.md`, `check_update.py` y `catalog.json`.
- **Auditoría de Colisiones Semánticas (`--audit-triggers`):** Calcula similitud Jaccard por pares entre las descripciones de activación de todas las skills para evitar disparos ambiguos.
- **Cero Dependencias Externas:** Implementado 100% con la biblioteca estándar de Python 3.10+.

---

## Uso CLI

```bash
python3 skills/cluster-sync-governor/scripts/cluster_sync_engine.py --root . --reconcile-catalog --auto-fix
python3 skills/cluster-sync-governor/scripts/cluster_sync_engine.py --root . --audit-triggers
```

---

[← Catálogo de Skills](../README.es.md) · [Raíz del Clúster](../../README.es.md) · [Contrato (`SKILL.md`)](SKILL.md)
