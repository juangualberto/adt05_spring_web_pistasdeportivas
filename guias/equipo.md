# ¿Cómo trabajamos dos personas o dos agentes sobre el mismo proyecto?

Para reproducir el ejemplo, ejecuta las órdenes en la copia del proyecto con el trabajo de partida ya confirmado. Usa nombres de rama y carpetas que estén libres.

```bash
git status --short
git rev-parse HEAD
git worktree add -b tarea/importacion ../cambio-importacion HEAD
git worktree add -b tarea/manual ../cambio-manual HEAD
git worktree list
```

Cada carpeta tiene su propia rama. Los cambios locales sin confirmar del directorio original no aparecen en ellas. Si los agentes trabajan en máquinas distintas, facilita la misma revisión en ambas. Un worktree no aísla los puertos, los permisos ni la base de datos. Utiliza datos de prueba separados.

Empieza con dos o tres tareas que no dependan entre sí y que tengan una prueba clara. Lo que pide criterio, déjalo en la sesión en la que estás tú.

## Reparto de ejemplo

- El responsable fija el contrato de importación, los casos de aceptación y la revisión de partida.
- En cambio-importacion se modifica el importador y sus pruebas. En cambio-manual se prepara un ejemplo de uso en la documentación. Si cambia el contrato, se detiene la parte afectada hasta acordarlo.
- El revisor recibe la tarea y el diff. Aplica [revisar](../brain/skills/revisar/SKILL.md) sin modificar la entrega. Si puedes, usa un modelo de otro laboratorio distinto del que ha escrito el código. Si sólo tienes un agente, abre una sesión nueva y dale esos mismos datos.

Para examinar cambios ya confirmados desde la rama de partida, usa `git diff HEAD...tarea/importacion`. Para cambios sin confirmar, en la carpeta correspondiente utiliza `git diff HEAD` y `git status --short`. Revisa por separado los ficheros nuevos.

La persona que integra comprueba las dos ramas juntas en una rama de prueba, ejecuta el ejemplo del manual contra el código final y deja un único informe. Si las dos tareas modifican la misma función, hazlas en orden.

## Revisar por tandas

Si miras cada agente en cuanto termina, no llegas a pensar. Pide que cada uno deje el avance en un fichero de registro y revisa el conjunto dos veces al día. El siguiente encargo puede salir de [tareas](../brain/briefs/README.md), sin esperar a que tú estés delante.

Para planificar y revisar usa el modelo más capaz que tengas. Para el trabajo repetido de en medio basta uno más rápido. Si los agentes esperan a que tú revises, otro plan de pago no lo arregla. Si esperan al límite de uso, entonces sí tiene sentido añadir capacidad, empezando por un revisor de otro laboratorio.

## Encargo para quien coordine

> Lee AGENTS.md y los encargos de brain/briefs/. Arranca un agente por encargo, cada uno en su worktree. Cuando termine, pasa el evaluador y la revisión. Envíame un solo resumen: qué se puede integrar, qué ha fallado y qué necesita mi decisión. Si una duda afecta al resultado, para esa parte y pregúntame antes de continuar.

## Cambiar de herramienta a mitad de una tarea

> Lee AGENTS.md, la tarea y brain/projects/relevo.md. Comprueba que tienes los cambios mencionados. Repite la última prueba antes de modificar nada. Si obtienes otro resultado, explica la diferencia. Continúa por el primer punto pendiente y entrega el diff y las pruebas.

En una tarea con edición restringida, adjunta el relevo al mensaje en lugar de modificar el repositorio.
