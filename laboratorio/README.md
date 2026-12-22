# ¿Cuántas herramientas tenemos?

Un compañero nos pasa un CSV con herramientas de análisis forense. Cada fila tiene un identificador y un nombre. La misma herramienta puede aparecer varias veces porque se ha incluido en varias categorías.

Desde la raíz, ejecutar

```bash
python3 laboratorio/catalogo.py laboratorio/herramientas.csv
python3 brain/evals/probar.py laboratorio/catalogo.py
```

La primera orden muestra tres registros. Queremos obtener dos. Fíjate en que los dos nombres de Volatility son distintos. ¿Qué pasaría si comparásemos la fila completa?

La segunda orden comprueba la consola y la función `cargar`. En el programa inicial fallan los casos de duplicados, espacios y vacíos. Tienen que seguir fallando hasta que se pida hacer la práctica.

## Primera sesión, por ejemplo con ChatGPT

> Lee AGENTS.md y laboratorio/README.md. Reproduce el fallo si puedes. Explica qué resultado esperas y propón una prueba que permita distinguir dos posibles soluciones. Déjame un relevo en la respuesta. No modifiques ficheros.

## Segunda sesión, por ejemplo con Codex o Grok Build

En una copia de trabajo, facilita el relevo y este encargo.

> Lee AGENTS.md y aplica la skill resolver-incidencia. Modifica únicamente laboratorio/catalogo.py. Respeta el contrato de laboratorio/README.md. Ejecuta las pruebas antes y después y explica qué caso habría pasado aunque el programa siguiera mal. No instales paquetes.

### Contrato

- El CSV de entrada siempre tiene cabecera `id,nombre`. Se admite UTF-8 con o sin BOM. No modificar el fichero.
- Quitar los espacios de los extremos del identificador y descartar los identificadores vacíos. Distinguir mayúsculas de minúsculas.
- Conservar la primera aparición de cada identificador ya limpio y el orden de entrada. Mantener el nombre tal cual, aunque esté vacío o contenga comas.
- Mantener la función `cargar(ruta)` y la interfaz de consola. La consola devuelve únicamente una lista JSON de objetos con `id` y `nombre`.

Para el fichero del ejemplo esperamos

```json
[{"id":"volatility","nombre":"Volatility"},{"id":"autopsy","nombre":"Autopsy"}]
```

## Tercera sesión, con otro agente o modelo local

> Revisa el diff con la skill revisar. Busca un ejemplo en el que ordenar alfabéticamente dé un resultado incorrecto. Comprueba que se conserva la interfaz de Python y que el programa no altera los datos de entrada. No edites nada.

Para comparar modelos, utiliza [el mismo punto de partida](../brain/evals/README.md). Si lo que quieres es aprender, intenta explicar antes de leer la solución por qué puede interesarnos utilizar un conjunto y una lista a la vez.
