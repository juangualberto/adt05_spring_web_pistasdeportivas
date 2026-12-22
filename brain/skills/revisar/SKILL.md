---
name: revisar
description: Revisar un diff sin editarlo. Úsala si piden «revisa este cambio».
---

# Revisión independiente

1. Lee primero el encargo, los criterios de aceptación y brain/taste.md. Identifica revisión base y candidata. Comprueba si hay ficheros nuevos sin seguimiento.
2. Examina el cambio antes de leer la valoración de quien lo hizo, porque esa valoración ya orienta la lectura. Sigue un caso normal y busca un contraejemplo. Considera datos vacíos, duplicados, autorización y concurrencia cuando correspondan.
3. Contrasta la interfaz pública y la documentación. Repite las pruebas permitidas en un entorno aislado. No ejecutes código desconocido con credenciales, red o acceso a producción.
4. Para cada problema indica gravedad, fichero y línea o función, entrada que lo reproduce, resultado observado, esperado y corrección mínima. Separa riesgos hipotéticos de fallos demostrados.
5. Dictamina si se puede integrar, hay que corregir o falta evidencia. Señala las pruebas no ejecutadas. No apruebes por el mero hecho de que el autor indique que todo funciona.

## Errores que hay que evitar

- 2026-12-22: aprobar porque el evaluador da todos los aciertos. Hay que mirar el diff, la función pública y un caso que no esté en el evaluador.

Si no hay hallazgos, dilo sin rellenar la revisión con preferencias de formato. No integres ni publiques por tu cuenta. Si revisas un texto, cita la línea y la regla. No lo reescribas.
