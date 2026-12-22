# Decisiones que afectan al proyecto

Una entrada por decisión que alguien pueda volver a discutir. Si cambia, enlaza la que la sustituye y conserva el motivo anterior. Los detalles de cada cambio ya están en Git.

## 2026-12-22 · Instrucciones de la plantilla

Mantenemos una sola versión de las reglas en AGENTS.md. Duplicarlas en cada asistente obliga a modificar varias copias cada vez que cambiamos de criterio. A cambio, en algunos clientes hay que indicar el fichero expresamente. Revisar esta decisión si algún cliente no puede leer ficheros del proyecto.

## 2026-12-22 · Punteros de cada herramienta

CLAUDE.md contiene `@AGENTS.md` porque Claude Code, si encuentra CLAUDE.md, deja de leer AGENTS.md salvo que lo importe. GEMINI.md contiene `@./AGENTS.md`, que es la forma de importación de Gemini CLI. `.github/copilot-instructions.md` remite a AGENTS.md para los clientes de Copilot que todavía no lo cargan solos. No copiamos las reglas a `.cursor/rules`: Cursor y Grok Build leen AGENTS.md, y una segunda copia se desfasaría.

## 2026-12-22 · Memoria en ficheros cortos

Cada fichero de contexto cabe en una página. Lo nuevo se añade con fecha. Las contradicciones se preguntan. El relevo permite abrir una sesión nueva sin arrastrar el chat anterior. Revisar si el proyecto crece tanto que una ficha ya no basta y haya que partirla.

## Formato para las siguientes

Fecha y estado, problema concreto, alternativas, opción elegida, coste que aceptamos, prueba o referencia y circunstancia que justificaría revisarla.


## 2026-12-22 · Separar perfil y proyecto

La entrada general sigue en la raíz. brain/AGENTS.md concreta el uso de la memoria. El perfil, la voz, los hechos y los criterios se revisan antes de reutilizarlos. Las decisiones del producto y el relevo permanecen en su repositorio. Los procedimientos se editan en brain/skills/ y .agents/skills conserva las entradas de descubrimiento para los clientes que las necesitan.
