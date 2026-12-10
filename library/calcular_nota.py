def calcular_nota(puntos_angulos, importancias):
    """Calcula la media ponderada de todos los ángulos evaluados en la técnica."""
    try:
        if len(puntos_angulos) != len(importancias):
            raise ValueError("cada ángulo tiene que traer su importancia")

        total_importancia = 0
        total_puntos = 0
        for i in range(len(puntos_angulos)):
            total_importancia += importancias[i]
            total_puntos += puntos_angulos[i] * importancias[i]

        if total_importancia == 0:
            raise ValueError("la suma de importancias no puede ser 0")
        return total_puntos / total_importancia
    except TypeError as error:
        raise ValueError(
            "los puntos y las importancias tienen que ser números"
        ) from error
