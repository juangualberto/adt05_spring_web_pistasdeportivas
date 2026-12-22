"""Práctica de importación. El comportamiento inicial contiene un fallo."""
import csv
import json
import sys


def cargar(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as fichero:
        return list(csv.DictReader(fichero))


if __name__ == "__main__":
    print(json.dumps(cargar(sys.argv[1]), ensure_ascii=False))
