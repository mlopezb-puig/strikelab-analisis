from pathlib import Path
import json

from library.calcular_puntos_angulo import calcular_puntos_angulo
from library.calcular_nota import calcular_nota

RUTA_JAB = Path(__file__).parent / "data" / "jab.json"


def analizar_jab():
    with open(RUTA_JAB, encoding="utf-8") as archivo:
        angulos = json.load(archivo)

    puntos_lista = []
    importancias_lista = []

    for item in angulos:
        nombre = item["nombre"]
        rango_min = item["rango_min"]
        rango_max = item["rango_max"]
        tolerancia = item["tolerancia"]
        importancia = item["importancia"]
        valor_medido = item["medido"]

        puntos = calcular_puntos_angulo(valor_medido, rango_min, rango_max, tolerancia)
        print(
            f"{nombre}: medido {valor_medido}º, rango {rango_min}–{rango_max}, "
            f"tolerancia {tolerancia}º, importancia {importancia} -> {puntos} puntos"
        )

        puntos_lista.append(puntos)
        importancias_lista.append(importancia)

    nota_total = calcular_nota(puntos_lista, importancias_lista)
    print(f"La nota total es: {nota_total}")


def main():
    analizar_jab()


if __name__ == "__main__":
    main()
