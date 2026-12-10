def calcular_nota(puntos_angulos, importancias):
    """Calcula la media ponderada de todos los ángulos evaluados en la técnica."""
    total_importancia = 0
    total_puntos = 0
    for i in range(len(puntos_angulos)):
        total_importancia += importancias[i]
        total_puntos += puntos_angulos[i] * importancias[i]
    return total_puntos / total_importancia
