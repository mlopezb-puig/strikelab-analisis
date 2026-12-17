def calcular_puntos_angulo(
    angulo_medido: float, rango_min: float, rango_max: float, tolerancia: float
) -> float:
    """Puntuación de 0 a 100 de un solo ángulo.

    Dentro del rango la desviación es 0 y el ángulo vale 100.
    Fuera, la desviación es la distancia hasta el extremo más cercano.
    Los puntos son 100 × (1 − desviación / tolerancia), con un mínimo de 0.
    """
    if tolerancia <= 0:
        raise ValueError("la tolerancia tiene que ser mayor que 0")
    if rango_min > rango_max:
        raise ValueError("el rango mínimo no puede ser mayor que el máximo")

    if angulo_medido < rango_min:
        desviacion = rango_min - angulo_medido
    elif angulo_medido > rango_max:
        desviacion = angulo_medido - rango_max
    else:
        desviacion = 0

    puntos = (1 - desviacion / tolerancia) * 100
    return max(0, puntos)
