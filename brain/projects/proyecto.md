# Ficha del proyecto

**Estado de la ficha**. Plantilla. En la copia indica si la entrevista está en curso, pendiente de validación o validada. Anota la última pregunta contestada, cuántas llevas y la fecha de la validación real. No utilices el estado de otra aplicación.

**Estado inicial**. Estamos en la plantilla. No hay una aplicación elegida. El programa de laboratorio contiene un error intencionado. Déjalo como está salvo que se pida realizar la práctica.

## Datos que conviene sustituir al iniciar la copia

- Problema, quién lo tiene y qué queda fuera de esta versión.
- Ejemplo de entrada, salida esperada y caso en el que debe rechazarse la operación.
- Directorios importantes y recorrido de una petición o de un dato.
- Versiones y procedencia de cada requisito. Distinguir versión mínima de versión probada.
- Preparación desde un clon limpio, variables por nombre, datos de prueba, arranque y parada.
- Prueba rápida, pruebas completas y resultado esperado. Indicar directorio y sistema si afectan.
- Servicios externos, permisos, datos sensibles, límites y forma de deshacer el cambio.
- Fuente y fecha de la última comprobación. Lo desconocido queda pendiente.

## Comprobaciones de la plantilla

Desde la raíz, con Python 3.9 o posterior y sin instalar paquetes, ejecutar `python3 scripts/comprobar.py`. Para la práctica, ejecutar `python3 brain/evals/probar.py laboratorio/catalogo.py`. Antes de arreglarla deben fallar algunos casos. Los detalles están en [el laboratorio](../../laboratorio/README.md).

Cuando un dato de esta ficha deje de ser cierto, no lo borres en silencio. Añade la fecha, el dato nuevo y, si hace falta, una línea que diga qué ha dejado de valer.
