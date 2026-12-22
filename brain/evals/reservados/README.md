# Casos reservados

Estos casos no se usan mientras se ajusta una skill o un programa. Sirven para comprobar, al final, si el trabajo ha mejorado de verdad o sólo se ha aprendido los ejemplos visibles.

No se los pases al agente durante la implementación. El revisor los ejecuta después.

## Catálogo · espacio interior

Entrada:

```csv
id,nombre
a b,Uno
ab,Dos
```

Salida esperada de la consola y de `cargar`:

```json
[{"id": "a b", "nombre": "Uno"}, {"id": "ab", "nombre": "Dos"}]
```

El espacio interior forma parte del identificador. Recortar sólo los extremos no puede juntar estas dos filas.

Cuando el laboratorio deje de ser el ejemplo de la plantilla, sustituye este caso por uno real del producto y sigue sin usarlo durante el ajuste.
