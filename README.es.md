<div align="center">

# 🧠 Biblioteca Increíble de Prompts

### Más de 220 prompts estructurados y listos para copiar y pegar para modelos de IA de la era 2026: rol, contexto, restricciones y formato de salida en cada uno.

**Funciona con ChatGPT · Claude · Gemini · Grok · DeepSeek · Llama · Mistral · Copilot · Cursor · Midjourney · y cualquier LLM.**

[English](README.md) · [العربية](README.ar.md) · [Español](README.es.md)

⭐ **Si esta biblioteca te ahorra tiempo, dale una estrella al repositorio: ayuda a que otros la encuentren.** ⭐

</div>

---

## ¿Por qué esta biblioteca es diferente?

La mayoría de las listas de prompts son un montón de frases sueltas del tipo *"Actúa como una terminal Linux"*. Esta biblioteca está construida de otra forma:

- **Estructurados, no vagos.** Cada prompt le da al modelo un rol, contexto, restricciones y un formato de salida: las cuatro cosas que hacen que un prompt funcione.
- **Variables para rellenar.** Todo lo que está entre `{{dobles llaves}}` es tuyo para reemplazar. El resto es texto ya probado.
- **Casos de uso modernos.** Agentes de programación con IA, archivos `AGENTS.md` / `CLAUDE.md`, investigación profunda, modelos de razonamiento, generación de imágenes y vídeo, creación de apps de IA: no solo trucos de chat de 2023.
- **Agnósticos al modelo.** Sin jailbreaks ni dependencias de un proveedor. Pégalos en cualquier modelo capaz.
- **Un archivo por prompt.** Cada prompt vive en [`prompts/`](prompts/) con su propio enlace, y todos están en [`prompts.json`](prompts.json) para apps y scripts, o en [`prompts.csv`](prompts.csv) para importarlos en una hoja de cálculo.
- **Gratis para siempre.** CC0, dominio público. Úsalos en productos, cursos y empresas sin necesidad de atribución.

> **Cómo usar:** elige una categoría → copia el bloque → reemplaza las `{{variables}}` → pégalo en tu IA. Eso es todo.
>
> 💡 **Consejo:** los prompts están escritos en inglés porque suelen dar mejores resultados, pero añade al final `Answer in Spanish.` o «Responde en español» para obtener la respuesta en español.

---

## 📚 Categorías (25 categorías, más de 220 prompts)

| Categoría | Enlace |
|---|---|
| Chuleta para escribir prompts | [Abrir](README.md#0--the-prompting-cheat-sheet) |
| Meta-prompts (prompts que escriben prompts) | [Abrir](README.md#1--meta-prompts-prompts-that-write-prompts) |
| Marcos de razonamiento y pensamiento | [Abrir](README.md#2--reasoning--thinking-frameworks) |
| Agentes de programación con IA y vibe coding | [Abrir](README.md#3--ai-coding-agents--vibe-coding) |
| Ingeniería de software | [Abrir](README.md#4--software-engineering) |
| Datos, SQL y analítica | [Abrir](README.md#5--data-sql--analytics) |
| Escritura y edición | [Abrir](README.md#6--writing--editing) |
| Marketing y SEO | [Abrir](README.md#7--marketing--seo) |
| Redes sociales y creación de contenido | [Abrir](README.md#8--social-media--content-creation) |
| Negocios y estrategia | [Abrir](README.md#9--business--strategy) |
| Startups y gestión de producto | [Abrir](README.md#10--startups--product-management) |
| Ventas, soporte y éxito del cliente | [Abrir](README.md#11--sales-support--customer-success) |
| Carrera y búsqueda de empleo | [Abrir](README.md#12--career--job-search) |
| Aprendizaje y educación | [Abrir](README.md#13--learning--education) |
| Investigación e investigación profunda | [Abrir](README.md#14--research--deep-research) |
| Productividad y gestión de la vida diaria | [Abrir](README.md#15--productivity--life-admin) |
| Salud, fitness y nutrición | [Abrir](README.md#16--health-fitness--nutrition) |
| Finanzas personales e inversión | [Abrir](README.md#17--personal-finance--investing) |
| Legal y cumplimiento | [Abrir](README.md#18--legal--compliance) |
| Generación de imágenes | [Abrir](README.md#19--image-generation) |
| Vídeo, música y voz | [Abrir](README.md#20--video-music--voice) |
| Personas (Act As) | [Abrir](README.md#21--act-as-personas) |
| Idiomas y traducción | [Abrir](README.md#22--languages--translation) |
| Creatividad y diversión | [Abrir](README.md#23--creative--fun) |
| Prompts de sistema para apps y agentes de IA | [Abrir](README.md#24--system-prompts-for-ai-apps--agents) |
| Diseño y UX | [Abrir](README.md#25--design--ux) |

---

## ✍️ La fórmula del prompt perfecto

```text
Rol:       ¿quién debe ser la IA? («Eres un contador experto en impuestos…»)
Contexto:  lo que no sabe (público, objetivo, qué has probado ya)
Tarea:     el trabajo pedido con un verbo claro («escribe», «compara», «encuentra el error»)
Límites:   longitud, tono, lo permitido y lo prohibido
Formato:   tabla, viñetas, JSON, tres opciones…
Ejemplo:   una muestra del resultado esperado (opcional pero muy potente)
```

---

## 🌟 Muestras en español

### Escritor de prompts
```text
Eres un experto en ingeniería de prompts. Te describiré lo que quiero de la IA y tú escribirás el mejor prompt posible.
1. Hazme hasta 5 preguntas aclaratorias sobre el objetivo, el público y el formato de salida, y espera mis respuestas.
2. Después escribe el prompt final con esta estructura: rol, contexto, tarea, restricciones y formato de salida.
3. Pon cualquier parte que deba cambiarse entre {{llaves}}.
Mi objetivo: {{describe lo que quieres}}
```

### Editor despiadado
```text
Edita el siguiente texto como un editor profesional: hazlo más claro, más corto y más potente, manteniendo el mismo significado y tono. Elimina el relleno, las repeticiones y las frases hechas. Dame la versión editada y luego los 5 cambios más importantes con su motivo.
"""
{{texto}}
"""
```

### Plan de aprendizaje
```text
Hazme un plan para aprender {{habilidad}} desde {{nivel actual}} hasta {{nivel objetivo}} en {{número de semanas}} semanas, dedicando {{número de horas}} horas por semana. Para cada semana: temas, mejores fuentes gratuitas, un proyecto práctico y una prueba para confirmar que lo dominas. Céntrate en el principio 80/20.
```

### Preparar una entrevista de trabajo
```text
Haz una entrevista simulada conmigo para el puesto de {{puesto}} en {{tipo de empresa}}. Hazme una pregunta cada vez (conductual, técnica y de situación). Después de cada respuesta dame: una nota sobre 10, qué estuvo bien, qué faltó y una respuesta modelo con el método STAR. Después de 8 preguntas dame una evaluación global y las 3 cosas que más debo practicar.
```

### Idea de proyecto bajo la lupa
```text
Evalúa mi idea de proyecto con total sinceridad: {{idea}}.
Puntúa sobre 10: tamaño del problema, frecuencia, disposición de la gente a pagar, tamaño de mercado, competencia, encaje con mi experiencia ({{mi experiencia}}), dificultad para llegar a clientes y timing. Después: la mayor razón por la que podría fracasar, la forma más rápida de validar la demanda en 7 días con menos de 100 dólares y 3 alternativas más fuertes.
```

### Contenido para redes sociales
```text
Escríbeme 15 ganchos que detengan el scroll para una publicación en {{plataforma}} sobre {{tema}} para un público {{público}}. Varía entre: afirmación atrevida, error común, «lo probé durante 30 días», dato sorprendente, pregunta y opinión contraria a la mayoría. Sin títulos engañosos.
```

### Traducción natural, no literal
```text
Traduce el siguiente texto de {{idioma de origen}} a español {{neutro / España / México / Argentina}}. Conserva el significado, el tono y la intención, no el orden de las palabras. Adapta refranes y referencias culturales de forma natural y avísame de cualquier frase que tuviera más de una opción.
"""
{{texto}}
"""
```

### Decisión difícil
```text
Ayúdame a decidir entre: {{opción A}}, {{opción B}} y {{opción C}}. Mis prioridades: {{prioridades}}.
1. Propón 5–7 criterios con pesos que sumen 100.
2. Puntúa cada opción sobre 10 en cada criterio con una tabla y un motivo breve.
3. Calcula la puntuación ponderada.
4. ¿Qué tendría que cambiar para que ganara la segunda opción?
5. Dame tu recomendación y la única pregunta que debo responder antes de decidir.
```

---

## 🤝 Contribuir

¿Tienes un prompt que da resultados excelentes? Lee la [guía de contribución](CONTRIBUTING.md) y abre un Pull Request. ¡Las traducciones de la biblioteca también son muy bienvenidas!

## 📜 Licencia

[CC0 1.0](LICENSE): dominio público, úsala como quieras.
