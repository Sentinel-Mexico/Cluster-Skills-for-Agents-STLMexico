# Historial de cambios

Todos los cambios relevantes de este repositorio se documentan en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y el proyecto sigue [Versionado Semántico (SemVer)](https://semver.org/lang/es/).

## [0.1.0] - 2026-11-29

### Añadido
- Reinicio limpio del repositorio como cluster oficial de skills del equipo de **Sentinel México** bajo la versión `0.1.0`.
- Integración de la super-skill canónica `artisan-web-design` (`v1.0.0`) en `skills/artisan-web-design/` con runner `check_update.py`, motor determinista `design_engine.py` (`--deal`, `--init-contracts`, `--lint`, `--guide`), 18 arquetipos en `assets/archetypes.json`, tokens `OKLCH`/`light-dark()` en `assets/tokens-base.css` y 5 manuales de referencia.
- Integración de la skill canónica `seo-aeo-geo-content-architect` (`v1.0.0`) en `skills/seo-aeo-geo-content-architect/` con runner `check_update.py`, motor determinista `seo_geo_aeo_engine.py` (`--lint`, `--validate-schema`, `--governance`), plantillas JSON-LD `@graph` y 3 manuales de referencia.
- Integración de la skill canónica `token-economy-governor` (`v1.0.0`) en `skills/token-economy-governor/` con motor `economy_engine.py` (índice topológico incremental `O(Delta)`, matriz DSM, subgrafos `--query`, bóveda `--exec-digest`/`--restore`, compactación `--shrink-doc` y perfiles `--profile`).
- Integración de la skill empresarial `semver-governor` (`v2.0.0`) en `skills/semver-governor/` con `check_update.py` y `semver_bump.py` (análisis heurístico de impacto en `git diff`, soporte políglota multi-manifiesto, graduación de hito `>= 1.0.0`, ledger anti-inflación, pre-releases, reclasificación y rollback atómico).
- Scripts oficiales de repositorio en `scripts/validate-skills.sh` y `scripts/install-skill.sh`.
- Catálogo estructurado en `catalog.json` validado mediante `catalog.schema.json` e indexado en `skills/README.md`.
- Definición de 9 categorías iniciales para el equipo: `arquitectura`, `automatizacion`, `calidad`, `contenido`, `diseno`, `documentacion`, `gobernanza`, `operaciones` y `seguridad`.
- Plantilla base `templates/skill-template/SKILL.md` en español conforme al estándar `agentskills.io`.
- Documentación principal en español en `README.md` y licencia MIT en `LICENSE`.
