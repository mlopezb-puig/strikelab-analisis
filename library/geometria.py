"""Geometría con puntos (x, y). Solo matemáticas: no sabe nada de fotos ni de MediaPipe."""

import math


def angulo_entre(a: tuple, b: tuple, c: tuple) -> float:
    """Ángulo en grados que forman los puntos a, b y c, con el vértice en b.

    Por ejemplo, con hombro, codo y muñeca da lo abierto que está el codo:
    180º es el brazo totalmente estirado.
    """
    # atan2 dice hacia dónde apunta una flecha, como un ángulo. Calculo la
    # dirección de la flecha que va de b a a y la de la flecha que va de b a c.
    angulo_a = math.atan2(a[1] - b[1], a[0] - b[0])
    angulo_c = math.atan2(c[1] - b[1], c[0] - b[0])
    # La diferencia entre las dos direcciones es el ángulo entre ellas.
    grados = abs(math.degrees(angulo_a - angulo_c))
    # Entre dos flechas siempre hay dos ángulos que suman 360º; me quedo con
    # el pequeño, que es el que se ve en el cuerpo.
    if grados > 180:
        grados = 360 - grados
    return grados


def punto_medio(a: tuple, b: tuple) -> tuple:
    """Punto justo en medio de a y b (por ejemplo, el centro de las caderas)."""
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
