# Preparar una copia

Si has creado el repositorio a partir de la plantilla en GitHub, clona tu nuevo proyecto y pasa al apartado siguiente. Para empezar en local sin conservar el historial, desde el directorio que contendrá ambos repositorios y con dos nombres que estén libres, ejecuta en Bash

```bash
git clone https://github.com/juangualberto/agent_template.git plantilla-agentes &&
mkdir reservas &&
git -C plantilla-agentes archive HEAD | tar -x -C reservas
```

Comprueba que se ha extraído también la carpeta oculta `.agents`. Si la extracción ha terminado correctamente, inicializa el nuevo repositorio.

```bash
cd reservas
git init -b main
git status --short --untracked-files=all
```

La plantilla privada requiere una cuenta con acceso. La copia creada con archive no lleva asociado el remoto original.

En un proyecto nuevo, empieza por [la entrevista inicial](puesta-en-marcha.md). Espera la validación del plan antes de programar.

## Primera sesión

1. Leer el encargo y examinar lo que ya exista. Preguntar sólo por decisiones pendientes que afecten a la primera entrega. Por ejemplo, ¿una reserva se hace por tramos fijos o puede empezar a cualquier hora?
2. Completar con las respuestas la ficha de brain/projects/proyecto.md. Si no hay tecnología elegida, justificar una opción según el despliegue, los datos y la experiencia que se quiera adquirir. No instalar nada durante una sesión de planificación.
3. Copiar plantillas/tarea.md a brain/briefs/001.md y preparar un caso pequeño que recorra la aplicación. Para las reservas, intentar dos altas simultáneas con conexiones distintas y comprobar tanto las respuestas como el número de filas guardadas.
4. Cuando se pida implementar, sustituir el README de la copia por el de la aplicación. Revisar las preferencias antes de compartir el repositorio. Registrar las decisiones del producto por separado de las de la plantilla.
5. Conservar el laboratorio sólo si se va a utilizar. Si se retira, adaptar evaluaciones, la ficha, los enlaces y scripts/comprobar.py a las pruebas reales. No aplicar esta limpieza al repositorio de origen.

## Si ya tengo un proyecto

Trabaja en una rama. Compara los AGENTS.md, adaptadores, reglas locales y procedimientos existentes. Incorpora únicamente lo necesario, conserva los comandos reales del proyecto y revisa el diff. Una primera prueba útil es pedir al agente que explique cómo ejecutar un único test y comprobarlo en el terminal.
