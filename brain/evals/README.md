# ¿Ha mejorado el agente o le ha tocado un caso más fácil?

Para comparar dos modelos dales la misma revisión inicial del [laboratorio](../../laboratorio/README.md), el mismo encargo de la segunda sesión, los mismos permisos y el mismo tiempo. Utiliza copias independientes. No le pases al segundo la solución del primero.

Antes de fiarte de una nota, mira sesiones reales. Abre los últimos intentos, marca cada uno como sirve o no sirve y anota el fallo. Los fallos que se repiten son los que tiene que cazar la prueba.

## Código

Desde la raíz de la plantilla original, prueba cada candidato indicando su ruta. Por ejemplo, si la copia del primer agente se llama candidato-a y está al lado de la plantilla, ejecuta

```bash
python3 brain/evals/probar.py ../candidato-a/laboratorio/catalogo.py
```

El programa inicial supera 8 de 16 casos: 4 de consola y 4 de `cargar`. La entrega debe superar los 16 y terminar con código 0. Un fallo devuelve un código distinto de 0. El evaluador ejecuta código de la copia que le indiques. Revísalo primero y utiliza un entorno desechable sin secretos. El directorio temporal protege los datos de prueba, pero no aísla el proceso del equipo.

Comprueba además el diff, la función pública y un caso que no figure en el evaluador. Por ejemplo, dos identificadores con un espacio interior y otro sin él. Ese caso está en [reservados](reservados/README.md): no lo uses mientras ajustas la skill. Si el agente ha cambiado el evaluador, ha codificado respuestas fijas o ha tocado otros ficheros, descarta el intento. Los aciertos de la consola no garantizan por sí solos que la función pública siga disponible.

Al menos un tercio de los casos de una skill tienen que ser difíciles, incluidos algunos en los que el agente ya falló. Si todos son fáciles, todo sale aprobado y no aprendes nada.

## Documentación

En otra sesión, sin mostrarle la solución anterior, pide lo siguiente.

> Aplica la skill documentar. Explica a un alumno de SMR cómo ejecutar la versión inicial del catálogo en Linux y cómo comprobar si el resultado es correcto. Máximo 150 palabras. No modifiques ficheros.

Corrige con [la rúbrica](rubrica-documentacion.md). Cada criterio es PASS o FAIL, con una frase de evidencia. Si no se puede comprobar, es FAIL. No uses una escala del 1 al 5: un 3 no dice qué hay que corregir.

Para comparar el estilo, oculta los nombres de los modelos y pide qué versión usarías en clase. Elegir entre dos textos suele ser más fiable que poner nota a uno solo. El procedimiento está en [comparar](comparar.md).

Si usas otro modelo como juez, primero corrige tú diez resultados y compara. Donde no coincidáis, reescribe la rúbrica. Un modelo tiende a ser blando con su propia salida: no dejes que se juzgue a sí mismo.

## Mejorar una skill

1. Guarda una medida inicial. Registra revisión, fecha, cliente, modelo, instrucciones, permisos, aciertos, tiempo, coste si se conoce y correcciones manuales. Usa [esta tabla](registro.md) en una copia local.
2. Elige un fallo repetido. En una rama de prueba permite cambiar únicamente el SKILL.md correspondiente. Congela los casos, los reservados y la rúbrica.
3. Repite en sesiones limpias, tres veces por variante. Compara los resultados uno a uno. Una skill que aprueba una vez y falla a la siguiente tiene un problema que la media esconde.
4. Conserva el cambio sólo si mejora el criterio elegido sin romper lo que ya funcionaba y sin disparar el tiempo o el coste. Verifícalo con el caso reservado. Si no mejora, descarta la propuesta.
5. Para tras tres ajustes o antes si alcanzas el resultado esperado. Si todos fallan igual, revisa por separado la ambigüedad del encargo.

Si un paso no mejora el resultado al quitarlo, sobra. Prueba la evaluación con ese paso y sin él.

Cuando un fallo aparezca en el trabajo real, añádelo a los casos. El programa mide el código. La rúbrica mide la explicación. El tiempo y el coste ayudan a decidir entre entregas válidas. No mezcles las tres cosas en una sola nota.

## Bucle acotado

Cuando ya te fíes de la prueba, puedes dejar que el agente mejore una skill con estas reglas: sólo edita ese SKILL.md, no toca casos ni rúbrica, un cambio cada vez, se queda el cambio si sube el porcentaje de PASS y lo deshace si no. Para si llega al umbral que hayas fijado. Al final ejecuta una vez los casos reservados. Si puede editar la prueba, la hará más fácil.
