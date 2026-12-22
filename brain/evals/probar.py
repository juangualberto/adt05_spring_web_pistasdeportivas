"""Prueba la consola y la función cargar de una copia de confianza del importador."""
import csv
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

CASOS = [
    ("sólo cabecera", [], []),
    ("orden", [("z", "Z"), ("a", "A")], [("z", "Z"), ("a", "A")]),
    ("repetido", [("a", "A"), ("a", "A")], [("a", "A")]),
    ("primero", [("b", "B"), ("a", "A"), ("b", "C")], [("b", "B"), ("a", "A")]),
    ("espacios", [(" x ", " Uno "), ("x", "Dos")], [("x", " Uno ")]),
    ("vacíos", [("", "X"), ("  ", "Y"), ("c", "")], [("c", "")]),
    ("mayúsculas", [("X", "A"), ("x", "A")], [("X", "A"), ("x", "A")]),
    ("BOM y comas", [("ñ", "Análisis, red")], [("ñ", "Análisis, red")]),
]


def esperado_de(salida):
    return [dict(id=i, nombre=n) for i, n in salida]


def escribir_csv(ruta, filas, encoding):
    with ruta.open("w", newline="", encoding=encoding) as fichero:
        csv.writer(fichero).writerows([("id", "nombre"), *filas])


def comprobar_consola(programa, nombre, filas, salida):
    with tempfile.TemporaryDirectory() as directorio:
        ruta = Path(directorio) / "entrada de prueba.csv"
        encoding = "utf-8-sig" if nombre == "BOM y comas" else "utf-8"
        escribir_csv(ruta, filas, encoding)
        original = ruta.read_bytes()
        proceso = subprocess.run(
            [sys.executable, "-X", "utf8", str(programa), str(ruta)],
            cwd=directorio, capture_output=True, timeout=5, check=True
        )
        if ruta.read_bytes() != original:
            return "se ha modificado la entrada"
        texto = proceso.stdout.decode("utf-8").strip()
        obtenido = json.loads(texto)
        esperado = esperado_de(salida)
        if obtenido != esperado:
            return f"se esperaba {esperado!r} y se obtuvo {obtenido!r}"


def cargar_modulo(programa):
    spec = importlib.util.spec_from_file_location("catalogo_candidato", programa)
    if spec is None or spec.loader is None:
        raise ImportError(f"no se puede cargar {programa}")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    if not hasattr(modulo, "cargar"):
        raise AttributeError("falta la función cargar")
    return modulo.cargar


def comprobar_cargar(cargar, nombre, filas, salida):
    with tempfile.TemporaryDirectory() as directorio:
        ruta = Path(directorio) / "entrada de prueba.csv"
        encoding = "utf-8-sig" if nombre == "BOM y comas" else "utf-8"
        escribir_csv(ruta, filas, encoding)
        original = ruta.read_bytes()
        obtenido = cargar(str(ruta))
        if ruta.read_bytes() != original:
            return "se ha modificado la entrada"
        esperado = esperado_de(salida)
        if obtenido != esperado:
            return f"se esperaba {esperado!r} y se obtuvo {obtenido!r}"


def informar(etiqueta, error):
    if error is None:
        print("OK", etiqueta)
        return 1
    print("FALLO", etiqueta, error)
    return 0


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit("Uso: python3 brain/evals/probar.py ruta/al/catalogo.py")
    programa = Path(sys.argv[1]).resolve()
    aciertos = 0
    total = 0
    for caso in CASOS:
        total += 1
        try:
            error = comprobar_consola(programa, *caso)
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            error = str(exc)
        aciertos += informar(f"consola {caso[0]}", error)
    try:
        cargar = cargar_modulo(programa)
    except Exception as exc:
        print("FALLO cargar", exc)
        print(f"{aciertos}/{total + len(CASOS)}")
        return 1
    for caso in CASOS:
        total += 1
        try:
            error = comprobar_cargar(cargar, *caso)
        except Exception as exc:
            error = str(exc)
        aciertos += informar(f"cargar {caso[0]}", error)
    print(f"{aciertos}/{total}")
    return int(aciertos != total)


if __name__ == "__main__":
    sys.exit(main())
