# Matriz de Adaptación por Motor, `robots.txt` y `/llms.txt`

Guía de calibración para ajustar contenido, renderizado SSR y gobernanza de rastreadores según los motores de búsqueda y LLMs objetivo.

---

## 1. Matriz Completa de Adaptación por Motor

| Motor / Plataforma | Mecanismo de Recuperación | Rol del Schema JSON-LD | Uso de `/llms.txt` | Palancas Críticas de Optimización |
| :--- | :--- | :--- | :--- | :--- |
| **Google AI Overviews / Gemini** | RAG sobre el índice orgánico de Google + *Query Fan-Out* en subconsultas derivadas | Recomendado para Rich Snippets, anclaje de entidades y `SpeakableSpecification` | No utiliza `/llms.txt` | Cobertura exhaustiva de subconsultas (*Query Fan-Out*), alta Ganancia de Información, E-E-A-T 2.0 estricto y coocurrencia de marca en terceros. |
| **ChatGPT (OpenAI)** | Rastreo mediante `OAI-SearchBot` con extracción directa de texto plano y bloques JSON-LD | Muy recomendado (`Article`, `FAQPage`, `Person`, `Organization`) | Positivo / opcional como mapa curado de exploración | Bloques *Answer-First* (40–60 palabras) al inicio de cada sección, estadísticas con fuentes primarias atribuidas y HTML completo servido en SSR. |
| **Perplexity AI** | Indexación y recuperación en tiempo real mediante `PerplexityBot` | Crítico (alta sensibilidad a `dateModified` y metadatos de autoría) | Positivo (lo indexa con alta frecuencia) | Alta densidad de datos cuantitativos verificables, fechas ISO visibles de última actualización y citas textuales atribuidas con cargo. |
| **Claude y Agentes Web** | Rastreo vía `Claude-SearchBot` / `ClaudeBot` e inspección directa del árbol DOM | Muy recomendado (lectura directa del `<script type="application/ld+json">` empotrado) | Recomendado (estándar habitual en flujos agénticos) | HTML semántico limpio (`<p>`, `<ul>`, `<ol>`, `<table>`, `<dl>`), tablas comparativas nativas y ausencia total de JS bloqueante o pop-ups intrusivos. |

---

## 2. Reglas de Gobernanza en `robots.txt`

Asegura acceso explícito (`Allow: /`) para bots de búsqueda tradicional y recuperación generativa/agéntica:

```text
User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Googlebot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Bingbot
Allow: /

Sitemap: https://ejemplo.com/sitemap.xml
```

---

## 3. Especificación de `/llms.txt`

Archivo Markdown plano ubicado en la raíz del dominio (`https://ejemplo.com/llms.txt`) para orientar a agentes y rastreadores LLM hacia las páginas de mayor autoridad:

```markdown
# Nombre de la Entidad

> Resumen factual de una línea sobre qué es la organización, su categoría y su cobertura geográfica.

## Páginas Pilar y Documentación Técnica
- [Título de Página Pilar](https://ejemplo.com/ruta-pilar): Qué explica y qué datos primarios contiene.
- [Documentación / Estándares](https://ejemplo.com/docs): Especificaciones técnicas y guías verificadas.

## Evidencia, Casos y Entidad
- [Casos de Estudio](https://ejemplo.com/casos): Métricas reales documentadas en producción.
- [Equipo y Autoría](https://ejemplo.com/equipo): Perfiles de especialistas y credenciales verificables.
```
