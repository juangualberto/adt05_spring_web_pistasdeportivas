---
name: resolver-incidencia
description: Reproducir un fallo o implementar un cambio. Úsala si piden «arregla esto».
---

# Del ejemplo al cambio

1. Lee el encargo y la ficha. Traduce el resultado a una entrada y una salida observables. Si es una funcionalidad nueva, concreta también qué debe seguir funcionando.
2. Reproduce el problema en un entorno desechable. Localiza el primer punto donde se desvía el dato. Si no puedes reproducirlo, explica qué evidencia falta y prueba las hipótesis por separado, porque un síntoma parecido puede tener otra causa.
3. Incorpora una prueba que detecte el fallo si el alcance lo permite. Si el evaluador es externo, déjalo intacto. Anota el resultado inicial.
4. Corrige la causa en el componente responsable. Evita mezclar cambios de formato, versiones o arquitectura sin relación con el encargo.
5. Repite el caso inicial, uno de borde y las pruebas relacionadas. Comprueba el diff y los efectos sobre datos existentes. Para una migración, ensaya la recuperación sobre una copia.
6. Entrega causa, cambio, orden y resultado antes y después. Si el usuario está aprendiendo, añade una prueba pequeña que le permita ver el mecanismo.

## Errores que hay que evitar

- 2026-12-22: dar por arreglado el catálogo porque la consola muestra dos filas. Hay que conservar `cargar(ruta)` y no modificar el CSV de entrada.

Un fallo de conexión a la base de datos no demuestra que la consulta SQL sea incorrecta. Si falta infraestructura, distingue esa limitación de un fallo de la aplicación.
