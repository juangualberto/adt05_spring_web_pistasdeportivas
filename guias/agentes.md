# ¿Qué fichero lee mi agente?

Una cosa es que el cliente tenga acceso a GitHub y otra que haya leído las instrucciones de la rama en la que estamos trabajando. Antes de darle permisos de escritura podemos hacer esta prueba.

> Lee AGENTS.md en la raíz y los ficheros de contexto que indique. Sin modificar nada, dime en qué rama o copia estás, qué prueba distingue las filas de las herramientas y qué fichero consultarías para escribir un tutorial. Indica qué rutas has podido abrir y cuáles no.

En la plantilla original debería identificar el CSV del laboratorio y brain/voice.md. Si no tiene Git, no puede asegurar en qué rama está. Al pasar al producto cambia la pregunta del CSV por una específica de la aplicación.

AGENTS.md es la entrada común y remite a brain/AGENTS.md para la memoria. Los procedimientos se editan en brain/skills/. Las entradas de .agents/skills/ permiten descubrirlos desde los clientes compatibles. Si el cliente sólo recibe adjuntos, incluye también los documentos referenciados.

| Cliente | Cómo empezar |
| --- | --- |
| [Codex](https://developers.openai.com/codex/guides/agents-md/) | Abrir la raíz. Codex lee AGENTS.md. Las [skills](https://developers.openai.com/codex/skills/) están en `.agents/skills`. Desde la versión 0.176.0 del CLI la lista inicial puede omitir la descripción: pide `$documentar` o `$resolver-incidencia` por el nombre. |
| ChatGPT | En el chat web no des por hecho que ha leído el disco. Indica propietario, repositorio, rama y encargo. Si no puede abrir ficheros, adjunta AGENTS.md, la ficha, la tarea y el diff. En la aplicación de escritorio, Codex sí puede usar las skills del proyecto. |
| Grok Bot | El trabajo corre en un ordenador en la nube. Pega en la descripción del bot las reglas de AGENTS.md o pídele que las lea del repositorio. Cada bot tiene su propia memoria. Las skills se comparten entre bots. Los hechos del proyecto tienen que estar en ficheros del repositorio, o hay que dárselos a cada bot que los necesite. Una tarea programada se llama rutina. Varios bots pueden repartirse el trabajo en un chat de grupo: uno reparte y otro sólo revisa. Un agente en la nube necesita la misma revisión de Git que el resto. |
| [Grok Build](https://docs.grok.com/build/features/project-rules) y Cursor | Abrir el proyecto desde la raíz. Los dos leen AGENTS.md. En Grok Build, `grok inspect` lista los ficheros de reglas cargados. No hace falta duplicar las reglas en `.cursor/rules`. |
| [Claude Code](https://code.claude.com/docs/en/memory) | CLAUDE.md importa AGENTS.md con `@AGENTS.md`. Si existe CLAUDE.md, Claude no lee AGENTS.md por su cuenta. Comprueba el contexto con `/memory`. |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | GEMINI.md importa el fichero común con `@./AGENTS.md`. Consultar `/memory show` y, tras cambios, `/memory reload`. |
| [GitHub Copilot](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) | El agente de código y Copilot CLI pueden leer AGENTS.md. El chat de GitHub.com sigue usando `.github/copilot-instructions.md`, que remite al fichero común. Comprueba el cliente concreto. |
| [Hermes Agent](https://hermesagent.com/docs/user-guide/features/context-files) | Lee AGENTS.md del repositorio. Si existe `.hermes.md`, ese fichero tiene prioridad: no lo uses para duplicar las reglas. Las skills del proyecto están en `.agents/skills`, pero Hermes no las carga hasta que confías el repositorio con `hermes skills trust`. |
| [OpenClaw](https://docs.openclaw.ai/reference/templates/AGENTS) | En el espacio de trabajo inyecta AGENTS.md al empezar la sesión. También carga skills desde `.agents/skills`. Deja SOUL.md y USER.md para la personalidad y el perfil, no para las reglas del repositorio. |
| Modelo local, API u otro asistente | El programa que llama al modelo debe facilitarle el texto. Una ruta escrita en el mensaje no le da acceso al disco. |

## Si el cliente no reconoce las skills

Un SKILL.md es un fichero de texto. Puedes pedir «Lee brain/skills/revisar/SKILL.md y aplica el procedimiento al diff que te adjunto». Si tampoco puede abrir ficheros, pega el contenido. Para preparar el contexto de una revisión en Linux, desde la raíz, puedes usar

```bash
cat AGENTS.md brain/{AGENTS,me,voice,facts,taste,projects/proyecto}.md brain/skills/revisar/SKILL.md
```

La expansión de llaves requiere Bash o un intérprete compatible. Revisa el texto antes de compartirlo. Añade el encargo y el diff como datos separados de las instrucciones. Con un modelo local de contexto reducido, empieza por una sola función y su prueba.
