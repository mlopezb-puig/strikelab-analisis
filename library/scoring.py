
def calcular_puntos_angulo(angulos_medidos, angulo_ideal, tolerancia):
    """Calcula la puntuación (0-100) de un ángulo según su desviación respecto al ideal."""
    puntos_angulos = []
    for i in range(len(angulos_medidos)):
        punto_angulo = ((1 - abs(angulo_ideal - angulos_medidos) / tolerancia) * 100)
        puntos_angulos.append(max(0, punto_angulo))
    return puntos_angulos

def calcular_nota(puntos_angulos, importancias):
	"""Calcula la media ponderada de todos los ángulos evaluados en la técnica."""
	total_importancia = 0
	total_puntos = 0
	for i in range(len(puntos_angulos)):
		total_importancia += importancias[i]
		total_puntos += puntos_angulos[i] * importancias[i]
	return total_puntos / total_importancia