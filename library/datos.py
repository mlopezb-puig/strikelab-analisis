"""Acceso a los archivos de datos del proyecto.

Es el único módulo que sabe dónde están los JSON y cómo se llaman. Si mañana
cambia la carpeta o el formato, solo hay que tocar aquí.
"""

from pathlib import Path
import json

RUTA_DATOS = Path(__file__).parent.parent / "data"
RUTA_TECNICAS = RUTA_DATOS / "techniques"
RUTA_USUARIOS = RUTA_DATOS / "users"


def _leer_json(ruta: Path):
    """Lee un archivo JSON y devuelve su contenido."""
    try:
        return json.loads(ruta.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise ValueError(f"No encuentro el archivo de datos: {ruta}") from error
    except json.JSONDecodeError as error:
        raise ValueError(f"{ruta.name} no tiene un JSON válido.") from error


def listar_tecnicas() -> list[str]:
    """Nombres de las técnicas disponibles, sacados del nombre de cada archivo."""
    return sorted(ruta.stem for ruta in RUTA_TECNICAS.glob("*.json"))


def listar_usuarios() -> list[str]:
    """Nombres de los boxeadores disponibles."""
    return sorted(ruta.stem for ruta in RUTA_USUARIOS.glob("*.json"))


def cargar_tecnica(nombre: str) -> list[dict]:
    """Definición de una técnica: la lista de ángulos con sus rangos."""
    return _leer_json(RUTA_TECNICAS / f"{nombre}.json")


def cargar_usuario(nombre: str) -> dict:
    """Ficha de un boxeador con sus ángulos medidos por técnica."""
    return _leer_json(RUTA_USUARIOS / f"{nombre}.json")
