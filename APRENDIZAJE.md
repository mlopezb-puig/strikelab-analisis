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

---

ver este curso: https://cursos.devtalles.com/courses/visual-studio-code