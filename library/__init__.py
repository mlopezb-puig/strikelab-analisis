"""Librería de análisis de técnica de StrikeLab.

Expone arriba del todo las funciones que se usan desde fuera, para poder
escribir `from library import calcular_nota` en lugar de tener que conocer
el módulo exacto donde vive cada una.
"""

from .calcular_nota import calcular_nota
from .calcular_puntos_angulo import calcular_puntos_angulo
from .datos import (
    cargar_tecnica,
    cargar_usuario,
    listar_tecnicas,
    listar_usuarios,
)

__all__ = [
    "calcular_nota",
    "calcular_puntos_angulo",
    "cargar_tecnica",
    "cargar_usuario",
    "listar_tecnicas",
    "listar_usuarios",
]
