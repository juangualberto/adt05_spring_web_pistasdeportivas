"""Comprueba la estructura, los punteros y los enlaces locales sin ejecutar el laboratorio."""
from pathlib import Path
import re
import sys

raiz = Path(__file__).resolve().parents[1]
errores = []

OBLIGATORIOS = (
    "brain/AGENTS.md", "brain/me.md", "brain/facts.md", "brain/voice.md",
    "brain/decisions.md", "brain/taste.md", "brain/projects/relevo.md",
    "brain/people/README.md", "guias/puesta-en-marcha.md",
    "AGENTS.md", "README.md", "CLAUDE.md", "GEMINI.md",
    ".github/copilot-instructions.md", "laboratorio/catalogo.py",
    "brain/evals/probar.py", "brain/evals/rubrica-documentacion.md",
    "brain/projects/proyecto.md", "brain/inbox.md", "brain/molestias.md",
    "plantillas/tarea.md", "plantillas/skill.md", "guias/agentes.md",
    "brain/briefs/README.md", "brain/proposed/README.md",
)

for nombre in OBLIGATORIOS:
    if not (raiz / nombre).is_file():
        errores.append(f"Falta {nombre}")


def texto(nombre):
    return (raiz / nombre).read_text(encoding="utf-8")


def lineas_utiles(contenido):
    return [linea.strip() for linea in contenido.splitlines() if linea.strip()]


if (raiz / "CLAUDE.md").is_file():
    utiles = lineas_utiles(texto("CLAUDE.md"))
    if utiles != ["@AGENTS.md"]:
        errores.append("CLAUDE.md debe importar AGENTS.md con una sola línea @AGENTS.md")

if (raiz / "GEMINI.md").is_file():
    utiles = lineas_utiles(texto("GEMINI.md"))
    if utiles != ["@./AGENTS.md"]:
        errores.append("GEMINI.md debe importar AGENTS.md con una sola línea @./AGENTS.md")

if (raiz / ".github/copilot-instructions.md").is_file():
    if "AGENTS.md" not in texto(".github/copilot-instructions.md"):
        errores.append(".github/copilot-instructions.md no remite a AGENTS.md")

if (raiz / "guias/agentes.md").is_file():
    agentes = texto("guias/agentes.md")
    if "/memory reload" not in agentes:
        errores.append("guias/agentes.md debe indicar /memory reload para Gemini CLI")
    if "/memory refresh" in agentes:
        errores.append("guias/agentes.md todavía menciona /memory refresh")

if (raiz / "plantillas/tarea.md").is_file():
    tarea = texto("plantillas/tarea.md")
    for marca in ("**Evitar**", "**Cómo comprobarlo**", "cinco"):
        if marca not in tarea:
            errores.append(f"plantillas/tarea.md no incluye {marca}")

if (raiz / "AGENTS.md").is_file():
    reglas = texto("AGENTS.md")
    for marca in ("brain/AGENTS.md", "brain/facts.md", "una pregunta cada vez",
                  "25 preguntas", "cinco preguntas por ronda", "Espera mi validación"):
        if marca not in reglas:
            errores.append(f"Revisar instrucciones de entrevista y memoria: {marca}")

skills = raiz / "brain" / "skills"
if skills.is_dir():
    for carpeta in sorted(p for p in skills.iterdir() if p.is_dir()):
        ruta = carpeta / "SKILL.md"
        if not ruta.is_file():
            errores.append(f"Falta {ruta.relative_to(raiz)}")
            continue
        contenido = ruta.read_text(encoding="utf-8")
        if not contenido.startswith(f"---\nname: {carpeta.name}\ndescription: "):
            errores.append(f"Revisar skill {carpeta.name}")
            continue
        descripcion = contenido.split("description: ", 1)[1].split("\n", 1)[0]
        if "Úsala" not in descripcion:
            errores.append(f"La skill {carpeta.name} necesita frases de disparo en description")
        if len(descripcion) > 160:
            errores.append(f"La descripción de {carpeta.name} supera 160 caracteres")
        if "## Errores que hay que evitar" not in contenido:
            errores.append(f"La skill {carpeta.name} no lista errores fechados")
else:
    errores.append("Falta brain/skills")

for nombre in ("resolver-incidencia", "revisar", "documentar"):
    if not (skills / nombre / "SKILL.md").is_file():
        errores.append(f"Falta la skill {nombre}")

adaptadores = raiz / ".agents" / "skills"
for nombre in ("resolver-incidencia", "revisar", "documentar"):
    if not (adaptadores / nombre / "SKILL.md").is_file():
        errores.append(f"Falta el adaptador de {nombre}")

for entrada in adaptadores.glob("*/SKILL.md"):
    original = skills / entrada.parent.name / "SKILL.md"
    contenido = entrada.read_text(encoding="utf-8")
    if not original.is_file() or original.relative_to(raiz).as_posix() not in contenido:
        errores.append(f"Revisar el destino de {entrada.relative_to(raiz)}")
    elif contenido.split("\n---\n")[0] != original.read_text(encoding="utf-8").split("\n---\n")[0]:
        errores.append(f"Metadatos distintos para {entrada.parent.name}")

enlaces = re.compile(r"\]\(([^)]+)\)")
for ruta in raiz.rglob("*.md"):
    if set(ruta.relative_to(raiz).parts) & {".git", ".local", ".venv", "node_modules"}:
        continue
    for enlace in enlaces.findall(ruta.read_text(encoding="utf-8")):
        if enlace.startswith(("http://", "https://", "#", "mailto:")):
            continue
        destino = (ruta.parent / enlace.split("#")[0]).resolve()
        if not destino.is_relative_to(raiz) or not destino.exists():
            errores.append(f"{ruta.relative_to(raiz)} -> {enlace}")

if errores:
    sys.exit("\n".join(errores))
print("Estructura, instrucciones y enlaces locales correctos.")
