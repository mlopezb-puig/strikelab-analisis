from pathlib import Path
import json

from library.calcular_puntos_angulo import calcular_puntos_angulo
from library.calcular_nota import calcular_nota

RUTA_JAB = Path(__file__).parent / "data" / "jab.json"


def analizar_jab():

    try:
        with open(RUTA_JAB, encoding="utf-8") as archivo:
            angulos = json.load(archivo)

    except FileNotFoundError as error:
        raise ValueError(f"No encuentro el archivo de datos: {RUTA_JAB}") from error
    except json.JSONDecodeError as error:
        raise ValueError(f"{RUTA_JAB.name} no tiene un JSON válido.") from error


    puntos_lista = []
    importancias_lista = []

    for item in angulos:

        nombre = item.get("nombre", "sin nombre")
        
        try:
            rango_min = item["rango_min"]
            rango_max = item["rango_max"]
            tolerancia = item["tolerancia"]
            importancia = item["importancia"]
            valor_medido = item["medido"]

            puntos = calcular_puntos_angulo(valor_medido, rango_min, rango_max, tolerancia)
        except KeyError as error:
            raise ValueError(f"{nombre}: falta el dato {error}.") from error
        except ValueError as error:
            raise ValueError(f"{nombre}: {error}") from error

        print(
            f"{nombre}: medido {valor_medido}º, rango {rango_min}–{rango_max}, "
            f"tolerancia {tolerancia}º, importancia {importancia} -> {puntos} puntos"
        )

        puntos_lista.append(puntos)
        importancias_lista.append(importancia)

    try:
        nota_total = calcular_nota(puntos_lista, importancias_lista)
    except ValueError as error:
        raise ValueError(f"No puedo calcular la nota: {error}") from error
    print(f"La nota total es: {nota_total}")


def main():
    try:
        analizar_jab()
    except ValueError as error:
        print(error)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
