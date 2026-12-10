def calcular_puntos_angulo(angulos_medidos, angulo_ideal, tolerancia):
    """Calcula la puntuación (0-100) de un ángulo según su desviación respecto al ideal."""
    puntos_angulos = []
    for i in range(len(angulos_medidos)):
        punto_angulo = ((1 - abs(angulo_ideal - angulos_medidos) / tolerancia) * 100)
        puntos_angulos.append(max(0, punto_angulo))
    return puntos_angulos
