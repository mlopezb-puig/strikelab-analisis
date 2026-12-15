# APRENDIZAJE DEL PROYECTO

## MARKDOWNS
**Encabezados**
Usa almohadillas (#) seguidas de un espacio al principio de la línea. Cuantas más pongas, más pequeño será el título (del nivel 1 al 6).
• # Título principal
• ## Subtítulo
• ### Encabezado de sección

**Estilos de texto**
Envuelve las palabras con asteriscos (*) o guiones bajos (_), sin dejar espacios entre el símbolo y el texto.
• Negrita: **texto en negrita** o __texto en negrita__
• Cursiva: *texto en cursiva* o _texto en cursiva_
• Tachado: ~~texto tachado~~ (~~)
• Negrita y cursiva: ***texto combinado***

**Listas**
• Sin orden (viñetas): Empieza la línea con -, * o + seguido de un espacio.markdown
- Elemento 1
- Elemento 2
  - Subelemento (añadiendo dos espacios antes)
• Ordenadas (numeradas): Usa números seguidos de un punto y un espacio.markdown
1. Primer paso
2. Segundo paso

**Enlaces e imágenes**
• Enlaces: Pon el texto visible entre corchetes y la URL entre paréntesis: [Texto del enlace](https://ejemplo.com)
• Imágenes: Es igual que un enlace, pero añadiendo un signo de exclamación al principio: ![Texto alternativo](ruta/de/la/imagen.jpg)

**Citas y código**
• Cita: Añade el símbolo mayor que (>) antes del párrafo.
> Esto es una cita destacada.
• Código en línea: Envuelve la palabra entre acentos graves (`): `print("Hola")`.
• Bloque de código: Usa tres acentos graves al principio y al final del bloque.markdown
```python
def saludar():
    return "Hola"
```
---

## ENTORNO VIRTUAL
Un entorno virtual es un directorio aislado dentro del equipo que tiene su propia instalación de Python y su propio conjunto de librerías o paquetes. Separado del sistema global y de otros proyectos.

Sirve para: 
  - Evitar conflictos de versiones: Un proyecto puede necesitar una versión antigua de una librería (por ejemplo, Django 3.2) y otro una versión nueva (Django 5.0) sin pisarse entre sí.
  - Mantener el sistema limpio: No llenas la instalación global de Python de paquetes sueltos ni arriesgas herramientas del sistema operativo.
  - Facilitar el trabajo en equipo y el despliegue: Puedes exportar la lista exacta de dependencias con pip freeze > requirements.txt para que otra persona o un servidor instale exactamente lo mismo con pip install -r requirements.txt.

**venv vs pyenv**
| | `venv` | `pyenv` |
|---|---|---|
| Qué gestiona | Las **librerías** de un proyecto | Las **versiones de Python** instaladas en el equipo |
| Para qué sirve | Que cada proyecto tenga sus dependencias aisladas y no se mezclen | Cambiar entre Python 3.10, 3.12, etc. según el proyecto |
| Instalación | Viene incluido con Python | Se instala aparte (en Windows, `pyenv-win`) |

`pyenv` elige qué Python usar y `venv` crea, sobre ese Python, el entorno con las librerías del proyecto.

---

## PARÁMETROS
1. Al CREAR la función:
  - Obligatorios: No llevan =. Si no los pasas, da error. (Van primero).
  - Opcionales (con valor por defecto): Llevan = valor. Si no los pasas, usan ese valor. (Van al final).
2. Al LLAMAR a la función:
  - Por posición: Los pasas en orden. Python adivina qué es cada cosa según su lugar. (Van primero).
  - Por nombre: Pones parametro=valor. No importa el orden porque eres explícito. (Van al final).
---

## Módulos, Paquetes y __init__.py
- Módulo: Es un único archivo .py (ej. pagos.py) que guarda funciones, clases o variables reutilizables.
- Paquete: Es una carpeta (ej. tienda/) que agrupa varios módulos y subcarpetas relacionados para ordenar proyectos grandes.
- __init__.py: Es el archivo de configuración de un paquete. Aunque hoy no es obligatorio ponerlo (puede estar vacío), se usa por cuatro razones clave:
	1. Acortar imports: Permite exponer funciones arriba del todo para escribir from tienda import cobrar en lugar de from tienda.pagos import cobrar.
	2. Controlar qué es público: Con la lista __all__ decides qué herramientas se exportan y cuáles quedan ocultas como código interno.
	3. Arranque automático: Ejecuta código de preparación (como cargar configuraciones o definir versiones) la primera vez que se importa la carpeta.
	4. Compatibilidad: Ayuda a herramientas como pytest o empaquetadores a reconocer la estructura del proyecto sin errores.

La regla de oro para recordarlo: Un módulo es una hoja, un paquete es una carpeta, y __init__.py es la portada de esa carpeta que decide qué se ve desde fuera y cómo se abre.

**En este proyecto**
`library/__init__.py` importa las funciones de los cuatro módulos y las vuelve a exponer con `__all__`:

```python
from .calcular_nota import calcular_nota
from .datos import cargar_tecnica, cargar_usuario

__all__ = ["calcular_nota", "cargar_tecnica", "cargar_usuario"]
```

Gracias a eso, `main.py` escribe `from library import calcular_nota` en vez de `from library.calcular_nota import calcular_nota`.

El punto del principio (`.calcular_nota`) es un **import relativo**: significa "el módulo que está en esta misma carpeta". Es la forma correcta dentro de un paquete, porque si algún día renombras `library/` no hay que tocar sus archivos internos.

Cuidado con qué hace exactamente cada cosa, porque es fácil confundirlo:
- **No aparecer en el `__init__.py`** es lo que de verdad deja algo fuera del paquete. `_leer_json` no se importa ahí, así que `from library import _leer_json` falla.
- **`__all__`** solo decide qué se lleva `from library import *`. No bloquea un import por nombre: lo que esté importado en el `__init__.py` se puede pedir explícitamente aunque no figure en la lista.
- **El guion bajo del principio** (`_leer_json`) no lo impide tampoco; es una convención entre programadores que avisa "esto es de dentro, no lo uses desde fuera".

Las tres cosas juntas marcan la frontera: `_leer_json` queda como herramienta interna de `datos.py`.

---

## PATHLIB
`pathlib` es el módulo de la librería estándar para trabajar con rutas de archivos y carpetas. En vez de tratar las rutas como cadenas de texto, las representa como **objetos** de la clase `Path`, que ya traen incorporados los métodos para consultarlas y manipularlas.

**Por qué usarlo en lugar de cadenas**
- **Funciona en cualquier sistema operativo**: `Path` usa el separador correcto solo (`\` en Windows, `/` en Linux y macOS), así que no hay que escribirlo a mano ni preocuparse de que el proyecto se rompa al cambiar de equipo.
- **Nada de concatenar texto**: unir rutas con `+` y comillas da errores de barras duplicadas o ausentes. Con `Path` se usa el operador `/`.
- **Rutas independientes de dónde se ejecute el programa**: partiendo de `Path(__file__)` la ruta se calcula respecto al archivo, no respecto a la carpeta desde la que lanzas `python`.

```python
from pathlib import Path

RUTA_DATOS = Path(__file__).parent / "data" / "techniques" / "jab.json"
```
Se lee de izquierda a derecha: el archivo actual → su carpeta → `data` → `techniques` → `jab.json`.

**Métodos y atributos más usados**

| | Qué hace | Ejemplo |
|---|---|---|
| `Path("carpeta/archivo.txt")` | Crea el objeto ruta | — |
| `/` | Une tramos de ruta | `Path("data") / "users"` |
| `.parent` | La carpeta que lo contiene | `Path("data/users/Luis.json").parent` → `data/users` |
| `.name` | Nombre completo con extensión | → `Luis.json` |
| `.stem` | Nombre **sin** extensión | → `Luis` |
| `.suffix` | Solo la extensión | → `.json` |
| `.exists()` | `True` si existe | `if ruta.exists():` |
| `.is_file()` / `.is_dir()` | Si es archivo o carpeta | — |
| `.glob("*.json")` | Lista los archivos que encajan con el patrón | `(base / "users").glob("*.json")` |
| `.iterdir()` | Recorre todo lo que hay dentro de una carpeta | — |
| `.read_text(encoding="utf-8")` | Lee el archivo entero como texto | — |
| `.write_text(texto, encoding="utf-8")` | Escribe texto en el archivo | — |
| `.mkdir(parents=True, exist_ok=True)` | Crea la carpeta (y las de arriba si faltan, sin fallar si ya existe) | — |
| `.resolve()` | Devuelve la ruta absoluta y limpia | — |
| `Path.cwd()` | Carpeta desde la que se ejecuta el programa | — |

Atributos vs métodos: `.parent`, `.name`, `.stem` y `.suffix` son **atributos** (se escriben sin paréntesis porque solo consultan el texto de la ruta). `.exists()`, `.glob()` o `.read_text()` son **métodos** (llevan paréntesis porque van a mirar el disco de verdad).

`.stem` es especialmente cómodo cuando el nombre del archivo *es* el dato: en `data/users/Luis.json`, `ruta.stem` da directamente `"Luis"`, y en `data/techniques/jab.json` da `"jab"`. Así se puede recorrer una carpeta y saber a quién o a qué técnica pertenece cada archivo sin guardarlo dentro del JSON.

---

ver este curso: https://cursos.devtalles.com/courses/visual-studio-code