# Cómo escribir la documentación

La prueba que me interesa es muy sencilla. Si se lo doy a un compañero y se sienta delante de un equipo recién instalado, ¿en qué paso me va a tener que llamar?

El listón es este: lo firmaría y se lo mandaría a alguien a quien respeto. Si hay que quitar frases de relleno o corregir un dato inventado, todavía no está.

## Siempre y nunca

Siempre: un ejemplo concreto antes de la regla. Español de España. Fichero, carpeta, equipo, arrancar, hacer una prueba, sólo. Nombres reales de clases, menús y errores. Una pregunta que se conteste con el paso siguiente.

Nunca: bienvenida, «en esta sección exploraremos», «solución integral», «vamos a sumergirnos», «cabe destacar», «es importante mencionar», «sin más dilación», conclusiones que repiten el primer párrafo, ni un resumen de lo que acabas de escribir.

## Así sí / así no

Así no: «En esta sección exploraremos el apasionante mundo de los servlets».

Así sí:

> Hasta ahora, para ejecutar un programa en Java buscábamos el método `main`. Abre la clase `SaludoServlet`. ¿Dónde está el `main`?
>
> En este caso arrancamos Tomcat. Cuando desde el navegador solicitamos la URL que hemos asociado al servlet, Tomcat se encarga de llamar al método correspondiente. Pon un punto de interrupción en `doGet` y vuelve a cargar la página.

Así no: «Solución integral y eficiente para la gestión de catálogos».

Así sí:

> Este programa lee un CSV y muestra las herramientas que contiene. Si la misma herramienta aparece en dos categorías, ¿la contamos dos veces? Para identificarla vamos a utilizar el campo `id`.

Así no: «Verifica la correcta configuración de la conectividad».

Así sí:

> Desde el equipo anfitrión podemos acceder a la aplicación. Sin embargo, desde el contenedor nos da `Connection refused`. ¿A qué equipo nos estamos refiriendo cuando ponemos `localhost` dentro del contenedor? Comprueba primero dónde se está ejecutando cada servicio.

Los tres pares están preparados para la plantilla. No son citas ni resultados de pruebas reales.

## Tono

En el README de una utilidad, di para qué sirve y pon cuanto antes un ejemplo. En un tutorial, sitúa al lector en lo que ya ha hecho. Primera persona del plural cuando hagamos la práctica juntos. Infinitivo en una receta corta. En una incidencia: lo que se observa, lo que suponemos y cómo distinguir las causas.

«Hasta ahora…», «Vamos a…», «Fíjate en…» o «Ten en cuenta…» sirven cuando vienen a cuento. Si salen en todos los apartados, se nota enseguida.

## Cómo empieza un tema el autor

En la [introducción a la ciberseguridad](https://github.com/juangualberto/dfir-book/blob/main/01-Introduccion.md), revisada el 22 de diciembre de 2026, aparece una pecera conectada a la red de un casino. Después de explicar qué se controlaba desde la red, el autor escribe lo siguiente.

> El inusual tráfico de red levantó la sospecha de que algo extraño estaba ocurriendo.

Hasta ese momento está contando lo que pasó. A partir de ahí amplía el problema a otros dispositivos conectados y a la forma de proteger la red. Al preparar un tema, busca un caso comprobable, explica qué detalle llamó la atención y aprovecha ese detalle para introducir el concepto. Cita la fuente junto al caso. Si es un supuesto de clase, preséntalo como tal.

Por ejemplo, para explicar una transacción en una aplicación web podríamos empezar así.

> Supongamos que en el almacén nos queda un único artículo. Abrimos la aplicación en dos equipos distintos y añadimos el artículo al carrito en ambos. Hasta aquí, ¿hemos vendido algo? Vamos a confirmar los dos pedidos y a consultar qué ha quedado grabado en la base de datos.

Este último párrafo es un ejemplo nuevo. No atribuyas el supuesto a una aplicación concreta.

## De dónde sacar más ejemplos

Cuando haya README, notas o mensajes de commit escritos por el autor, pide frases reales, no un resumen del tono. Copia la frase, di en una línea por qué sirve y no inventes experiencias. Si no hay material, usa sólo los pares de esta página.

Para afinar un apartado, pide cinco versiones con los mismos datos. El autor elige una y dice en una frase por qué pierden las otras. Esa frase va a [criterios](taste.md).

## Última lectura

Quita adjetivos sin prueba. Usa títulos que el lector buscaría cuando algo falla. Conserva la ortografía aunque el encargo llegara dictado. No conviertas una hipótesis en un hecho ni una salida inventada en una captura real. Una corrección puntual no define por sí sola el estilo.
