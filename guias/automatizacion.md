# ¿Qué merece la pena automatizar?

Por ejemplo, todos los lunes queremos saber qué cambios de la semana pasada afectan a las prácticas de clase. Antes de programarlo, prueba el informe una vez sobre una copia actualizada de la rama principal.

```bash
git log --since="7 days ago" --no-merges --format="%h %as %s" --name-only HEAD
```

Esto cubre los últimos siete días según el entorno. Para una semana natural fija el inicio y fin en Europe/Madrid. Un clon superficial puede omitir cambios.

Conecta una herramienta cada vez. Empieza por lectura. Después de conectarla, pide una tarea pequeña y comprueba el resultado antes de añadir la siguiente. Las contraseñas y los tokens van al almacén de secretos de la herramienta o al gestor de contraseñas. No los pegues en el chat.

## Encargo para el programador de tareas que utilices

> Cada lunes a las 08:00, hora de Madrid, consulta en modo lectura los cambios de la rama principal de la semana natural anterior. Revisa los diffs que afecten a instalación, ejemplos, API o pruebas. Por cada cambio indica el commit, la práctica afectada y qué habría que volver a comprobar. Si no hay cambios relevantes, dilo en una línea. Si falla el acceso o el historial está incompleto, indícalo expresamente. Devuelve un borrador privado. No ejecutes código del repositorio ni publiques nada.

Conecta sólo el repositorio necesario. Guarda las credenciales en el gestor de secretos del proveedor. Prueba una semana con cambios y otra sin ellos. Compara los commits del informe con Git. Evita duplicados identificando cada informe por repositorio, rama y semana. Si empieza a dar avisos inútiles, desactiva la programación y revisa el filtro.

Deja cada rutina nueva en modo borrador. El agente prepara el trabajo y tú decides si se envía. Cuando hayas estado de acuerdo diez veces seguidas, puedes dejar que esa rutina concreta siga sin ti. Lo que no se puede deshacer (enviar, pagar, borrar) sigue pidiendo permiso.

## Revisión nocturna

Cuando ya uses skills y memoria, esta es la rutina que evita que se queden atrás.

> Cada noche a las 23:00, hora de Madrid, lee las sesiones de hoy. Lista cada corrección que he hecho, lo que he tenido que pedir dos veces y el trabajo que he repetido a mano. Por cada punto, propone un cambio concreto a un fichero de contexto o a una skill. Escribe las propuestas en brain/proposed/AAAA-MM-DD.md. No cambies los ficheros de verdad. Las revisaré por la mañana.

Este ejemplo no activa tareas, conectores ni servicios de pago. El procedimiento para poner en marcha la plantilla, un paso cada vez, está en [puesta en marcha](puesta-en-marcha.md).
