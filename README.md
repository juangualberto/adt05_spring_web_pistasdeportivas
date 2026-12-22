# Desarrollo de software con agentes

¿Cuántas veces le hemos explicado ya al agente cómo se arranca la aplicación?

Hasta ahora hemos estado trabajando con Codex. Tenemos un error a medio resolver y queremos continuar con Grok Bot. Le damos acceso al repositorio, le decimos que siga por donde lo hemos dejado y lo primero que hace es volver a probar lo que ya sabemos que no funciona.

Por ejemplo, hemos comprobado que al importar dos veces el mismo fichero se duplican los registros. ¿Qué le interesa saber al que vaya a continuar? Qué fichero hemos importado, cómo puede reproducir el error y dónde hemos comprobado que se duplican los datos. Si le decimos que «falla la importación», le va a tocar empezar de nuevo.

La idea es dejar esa información junto al código. Así también la tenemos nosotros cuando retomemos el proyecto dentro de tres meses. Da igual que mañana abras Claude Code, Gemini CLI, Cursor, Copilot, Hermes Agent u OpenClaw: los ficheros siguen siendo los mismos.

## ¿Por dónde empiezo?

Si lo que quieres es probar distintos agentes, empieza por [la práctica del catálogo](laboratorio/README.md). Sólo necesitas Python 3.9 o posterior. Desde la raíz del repositorio ejecuta

```bash
python3 laboratorio/catalogo.py laboratorio/herramientas.csv
```

Ten en cuenta una cosa. En el fichero hay tres líneas de datos, pero ¿cuántas herramientas distintas hay? Abre el [CSV](laboratorio/herramientas.csv) y compara los identificadores. Antes de pedirle a un agente que lo arregle, comprueba qué hace el programa.

## ¿Cómo lo utilizo en un proyecto nuevo?

1. Crea una copia con el nombre del proyecto. Si GitHub muestra *Use this template*, puedes usarlo. También puedes [copiar los ficheros con Git](guias/arranque.md).
2. Abre esa copia con el agente que vayas a utilizar. Dale el encargo que tienes a continuación, sustituyendo el ejemplo por lo que quieras hacer.
3. Comprueba qué ha entendido. Si para dar por válida una reserva basta con que aparezca en pantalla, mal vamos. Cierra la aplicación, vuelve a abrirla y comprueba si la reserva sigue ahí.

> Lee AGENTS.md y guias/arranque.md. Vamos a hacer una aplicación para reservar las aulas de informática. Un profesor puede reservar un aula libre para una fecha y una hora. Si dos profesores intentan reservar la misma aula a la vez, sólo se admite una reserva. Entrevístame de una en una antes de preparar la ficha y la primera tarea. Explícame cómo probarías ese último caso. De momento no programes nada.

Si ya tienes código, conserva tu README y revisa las instrucciones que tengas antes de incorporar las de la plantilla. Para corregir una errata no hace falta rellenar una ficha. En un proyecto nuevo, [la entrevista inicial](guias/puesta-en-marcha.md) se hace antes de programar. El agente espera tu validación del plan.

## ¿Qué me llevo al siguiente proyecto?

Supongamos que mañana dejamos las reservas de aulas y empezamos con la gestión del almacén. Seguiré explicando las cosas de la misma forma. Sin embargo, ¿para qué quiero que el agente recuerde a qué hora empieza la primera clase?

En [brain/](brain/) separamos [el perfil](brain/me.md), [la forma de escribir](brain/voice.md), [los hechos comprobados](brain/facts.md) y [los criterios de revisión](brain/taste.md) de [la ficha y el relevo](brain/projects/). Antes de copiar la memoria a otro proyecto revisa [qué conviene conservar](brain/AGENTS.md).

## ¿Qué lee cada uno?

| Quiero… | Empiezo por… |
| --- | --- |
| Utilizar Codex, ChatGPT, Grok Bot, Claude Code, Gemini CLI, Cursor, Copilot, Hermes Agent u OpenClaw | [Cómo darle las instrucciones](guias/agentes.md) |
| Saber cómo se compila, se prueba y se ejecuta | [Ficha del proyecto](brain/projects/proyecto.md) |
| Preparar una funcionalidad o corregir un fallo | [Encargo](plantillas/tarea.md) y [procedimiento](brain/skills/resolver-incidencia/SKILL.md) |
| Cambiar de agente o continuar mañana | [Relevo](brain/projects/relevo.md) y [memoria](guias/memoria.md) |
| Explicar cómo funciona algo | [Estilo](brain/voice.md) y [procedimiento de documentación](brain/skills/documentar/SKILL.md) |
| Repartir trabajo y revisar antes de integrar | [Ramas y revisión](guias/equipo.md) |
| Comprobar si el agente ha mejorado | [Pruebas comparativas](brain/evals/README.md) |
| Automatizar una tarea repetitiva | [Automatización](guias/automatizacion.md) |

Esta plantilla parte del [artículo de Greg Isenberg sobre el trabajo con agentes](https://x.com/gregisenberg/status/2128546860163879229). En [cómo está organizada](guias/modelo.md) se explica qué hemos adaptado al desarrollo de software.
