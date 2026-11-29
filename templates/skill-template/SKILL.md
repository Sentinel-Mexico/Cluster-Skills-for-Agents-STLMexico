---
name: skill-template
description: "Plantilla base para skills del equipo de Sentinel México bajo el estándar agentskills.io. Úsala como punto de partida al crear una nueva skill."
license: MIT
compatibility: Universal
metadata:
  author: "Sentinel México"
  team: "Equipo Sentinel México"
  version: "0.1.0"
  category: "automatizacion"
  repository: "https://github.com/Sentinel-Mexico/Cluster-Skills-for-Agents-STLMexico"
allowed-tools: Bash Read
---

# <Nombre de la Skill>

## Objetivo
Describe en 2 o 3 líneas qué problema resuelve esta skill, qué resultado produce y cuál es su criterio de éxito.

## Cuándo activarla
- Lista las situaciones concretas en las que el agente debe cargar y ejecutar esta skill.
- Incluye palabras clave o flujos del equipo de Sentinel México que disparan su uso.

## Requisitos previos
- Herramientas, binarios o archivos que deben existir antes de iniciar (por ejemplo: `git`, `python3`, `package.json`).
- Variables de entorno o permisos necesarios (sin incluir credenciales reales).

## Flujo de ejecución
1. **Inspección inicial**: Verifica el estado del entorno y confirma los archivos de entrada.
2. **Ejecución principal**: Detalla los pasos ordenados que debe seguir el agente o invoca los scripts deterministas en `scripts/`.
3. **Validación de salida**: Comprueba que los resultados cumplan el criterio de éxito antes de responder al usuario.

## Reglas y guardrails
- Mantén el archivo `SKILL.md` por debajo de 500 líneas para optimizar el consumo de contexto.
- Nunca incluyas secretos, tokens ni rutas personales hardcodeadas.
- Si una verificación falla, reporta la causa exacta y detén cambios destructivos.

## Recursos adicionales
Si la skill crece, distribuye el contenido pesado usando divulgación progresiva:
- `scripts/`: lógica repetitiva o determinista que no conviene resolver en múltiples turnos del LLM.
- `references/`: guías extensas, tablas o documentación consultada solo bajo demanda.
- `assets/`: plantillas, esquemas JSON o recursos estáticos reutilizables.
