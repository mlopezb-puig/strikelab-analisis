"""Cálculo de la nota de una técnica. No imprime ni pregunta nada al usuario."""

from .calcular_nota import calcular_nota
from .calcular_puntos_angulo import calcular_puntos_angulo
from .datos import cargar_tecnica, cargar_usuario


def analizar_tecnica(angulos: list[dict], medidos: dict) -> tuple[list[dict], float]:
    """Puntúa cada ángulo de una técnica y devuelve (detalles, nota).

    Recibe la definición de la técnica y las mediciones ya cargadas, así que no
    lee archivos ni imprime nada. Da igual si los ángulos vienen de un JSON o
    de un detector de poses.
    """
    detalles = []
    puntos_lista = []
    importancias_lista = []

    for angulo in angulos:
        nombre = angulo.get("nombre", "sin nombre")

        try:
            rango_min = angulo["rango_min"]
            rango_max = angulo["rango_max"]
            tolerancia = angulo["tolerancia"]
            importancia = angulo["importancia"]
        except KeyError as error:
            raise ValueError(f"{nombre}: falta el dato {error} en la técnica.") from error

        if nombre not in medidos:
            raise ValueError(f"{nombre}: no hay ninguna medición de este ángulo.")
        valor_medido = medidos[nombre]

        try:
            puntos = calcular_puntos_angulo(
                valor_medido, rango_min, rango_max, tolerancia
            )
        except ValueError as error:
            raise ValueError(f"{nombre}: {error}") from error

        detalles.append(
            {
                "nombre": nombre,
                "medido": valor_medido,
                "rango_min": rango_min,
                "rango_max": rango_max,
                "tolerancia": tolerancia,
                "importancia": importancia,
                "puntos": puntos,
            }
        )
        puntos_lista.append(puntos)
        importancias_lista.append(importancia)

    return detalles, calcular_nota(puntos_lista, importancias_lista)


def evaluar(nombre_usuario: str, nombre_tecnica: str) -> tuple[list[dict], float]:
    """Carga los datos del boxeador y de la técnica, y delega el cálculo."""
    angulos = cargar_tecnica(nombre_tecnica)
    usuario = cargar_usuario(nombre_usuario)

    medidos = usuario.get("tecnicas", {}).get(nombre_tecnica)
    if medidos is None:
        raise ValueError(f"{nombre_usuario} no tiene mediciones de {nombre_tecnica}.")

    return analizar_tecnica(angulos, medidos)
