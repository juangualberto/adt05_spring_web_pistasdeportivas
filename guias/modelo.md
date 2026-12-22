# Del artículo a un proyecto de software

El [artículo de Greg Isenberg](https://x.com/gregisenberg/status/2128546860163879229) propone siete formas de mejorar el trabajo con agentes. Para llevarlas a un repositorio hemos hecho esta adaptación.

| Idea | Aplicación | ¿Cómo se comprueba? |
| --- | --- | --- |
| Precisar el encargo | [Tarea](../plantillas/tarea.md) con evitar, comprobación y cinco preguntas | Otra persona sabe decidir si está terminada. |
| Conservar el contexto | [Memoria](memoria.md), ficha, decisiones, relevo e inbox | Una sesión nueva reproduce el problema sin leer el chat. |
| Reutilizar procedimientos | [Plantilla de skill](../plantillas/skill.md) | Una sesión nueva aplica la skill sin el chat original. |
| Evaluar y corregir | [Casos fijos](../brain/evals/README.md) | Se compara el antes y el después con el mismo evaluador. |
| Desarrollar criterio e iniciativa | [Estilo](../brain/voice.md), [correcciones](../brain/taste.md) y [molestias](../brain/molestias.md) | El autor elige entre ejemplos y explica por qué. |
| Coordinar agentes | [Trabajo en equipo](equipo.md) | Un revisor de otro modelo reproduce las pruebas sobre la versión que se va a integrar. |
| Conectar y programar | [Automatización](automatizacion.md) y [puesta en marcha](puesta-en-marcha.md) | Se contrasta primero a mano, con permisos de lectura. |

Los nombres cambian según la herramienta. Lo que aquí es AGENTS.md, en Grok Bot va también en la descripción del bot. Lo que aquí es una skill, allí se comparte entre bots. Lo que aquí es una tarea programada, allí es una rutina. El mapa concreto está en [cómo darle las instrucciones](agentes.md).

## ¿Dónde guardo cada cosa?

La forma de arrancar la aplicación va en la ficha. El motivo por el que elegimos una base de datos va en decisiones. El error que acabamos de reproducir y todavía no hemos corregido va en el relevo. El detalle de las líneas modificadas ya lo tenemos en Git.

Si algo se repite, anota el tiempo que cuesta, el error habitual y una manera de detectarlo. Si se resuelve siempre con las mismas órdenes, prepara un script. Si hay que interpretar resultados, deja los pasos y ejemplos en una skill. Cuando necesites una decisión del autor, presenta dos casos concretos y el coste de cada opción.
