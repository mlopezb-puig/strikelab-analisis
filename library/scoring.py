
def calcular_puntos_angulo(angulo_real, angulo_ideal, tolerancia):
    """Calcula la puntuación (0-100) de un ángulo según su desviación respecto al ideal."""
    puntos_angulo = ((1 - abs(angulo_ideal - angulo_real) / tolerancia) * 100)
    if puntos_angulo < 0:
          return 0
    return puntos_angulo

def calcular_nota(angulo_real, angulo_ideal, tolerancia, importancias):
	"""Calcula la media ponderada de todos los ángulos evaluados en la técnica."""
	total_importancia = 0
	total_puntos = 0
	for i in range(len(angulo_real)):
		total_importancia += importancias[i]
		total_puntos += calcular_puntos_angulo(angulo_real[i], angulo_ideal, tolerancia) * importancias[i]
	return total_puntos / total_importancia