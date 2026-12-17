"""Acceso a los archivos de datos del proyecto.

Es el único módulo que sabe dónde están los JSON y cómo se llaman. Si mañana
cambia la carpeta o el formato, solo hay que tocar aquí.
"""

from pathlib import Path
import json

RUTA_DATOS = Path(__file__).parent.parent / "data"
RUTA_TECNICAS = RUTA_DATOS / "techniques"
RUTA_USUARIOS = RUTA_DATOS / "users"
RUTA_IMAGENES = RUTA_DATOS / "images"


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


def listar_imagenes() -> list[str]:
    """Fotos disponibles, con el formato <Boxeador>_<tecnica> (ej. "David_jab")."""
    return sorted(ruta.stem for ruta in RUTA_IMAGENES.glob("*.png"))


def ruta_imagen(nombre_usuario: str, nombre_tecnica: str) -> Path:
    """Ruta de la foto de un boxeador haciendo una técnica."""
    ruta = RUTA_IMAGENES / f"{nombre_usuario}_{nombre_tecnica}.png"
    if not ruta.exists():
        raise ValueError(f"No hay foto de {nombre_usuario} haciendo {nombre_tecnica}.")
    return ruta


def cargar_tecnica(nombre: str) -> list[dict]:
    """Definición de una técnica: la lista de ángulos con sus rangos."""
    return _leer_json(RUTA_TECNICAS / f"{nombre}.json")


def cargar_usuario(nombre: str) -> dict:
    """Ficha de un boxeador con sus ángulos medidos por técnica."""
    return _leer_json(RUTA_USUARIOS / f"{nombre}.json")
