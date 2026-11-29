# Gobernador de Economía de Tokens (`token-economy-governor`)

[![Version](https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge)](SKILL.md)
[![Standard](https://img.shields.io/badge/Standard-agentskills.io-6B46C1?style=for-the-badge)](https://agentskills.io)
[![Category](https://img.shields.io/badge/Category-gobernanza-0EA5E9?style=for-the-badge)](../README.es.md)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](../../LICENSE)

> 🌐 **Language / Idioma:** [English](README.md) | [Español](README.es.md)

Gobernador bidireccional de presupuesto de tokens de entrada y salida (`v1.0.0`) basado en indexación topológica incremental, bóveda recuperable de logs y perfiles sintácticos de alta densidad.

---

## Resumen

`token-economy-governor` evita escaneos ciegos de todo el repositorio y salidas de terminal saturadas. Mediante `economy_engine.py`, mantiene de forma incremental (en $O(\Delta)$ por cambio) los mapas `.agent/TOPOLOGY_MATRIX.md` y `.agent/topology-index.json`, resguarda salidas extensas en una bóveda recuperable (`--exec-digest` / `--restore`), compacta archivos de instrucciones (`--shrink-doc`) y ajusta el formato de respuesta (`--profile`).

---

## Capacidades Clave

- **Mapa Topológico Incremental (`--ensure`, `--sync`):** Detecta únicamente archivos agregados o modificados por firma de árbol y actualiza dependencias entre símbolos en $O(\Delta)$.
- **Consultas de Subgrafos (`--query`):** Extrae solo dependencias directas e inversas a profundidad `--depth` alrededor del archivo a editar.
- **Bóveda de Recuperación de Comandos (`--exec-digest`, `--restore`):** Guarda en disco logs completos de pruebas/builds y entrega resúmenes compactos al contexto activo.
- **Compactación Documental (`--shrink-doc`):** Reduce verbosidad redundante en archivos guía e instrucciones recurrentes.
- **Perfiles de Salida (`--profile`):** Estandariza respuestas telegráficas de ingeniería para ahorrar tokens de salida.

---

## Estructura de Archivos

```text
token-economy-governor/
├── SKILL.md                      # Contrato canónico YAML y reglas bidireccionales
├── README.md                     # Documentación principal en inglés
├── README.es.md                  # Espejo de documentación en español
├── scripts/
│   └── economy_engine.py         # Motor de topología DSM, bóveda y compactación
└── references/
    └── REFERENCE.md              # Esquema topológico, protocolo de bóveda y perfiles
```

---

## Uso y Comandos CLI

```bash
# 1. Inicializar o sincronizar incrementalmente el mapa topológico
python3 skills/token-economy-governor/scripts/economy_engine.py --root . --ensure
python3 skills/token-economy-governor/scripts/economy_engine.py --root . --sync

# 2. Consultar subgrafo de dependencias de un módulo
python3 skills/token-economy-governor/scripts/economy_engine.py --root . --query --target scripts/install-skill.sh --depth 2

# 3. Ejecutar comando ruidoso a través de la bóveda recuperable
python3 skills/token-economy-governor/scripts/economy_engine.py --root . --exec-digest "bash ./scripts/validate-skills.sh"

# 4. Consultar perfil sintáctico recomendado
python3 skills/token-economy-governor/scripts/economy_engine.py --profile
```

---

## Instalación

```bash
./scripts/install-skill.sh --skill token-economy-governor --providers universal,antigravity,claude-code --scope project --method symlink --force
```

---

[← Catálogo de Skills](../README.es.md) · [Raíz del Clúster](../../README.es.md) · [Contrato (`SKILL.md`)](SKILL.md)
