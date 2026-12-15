# Sesión 6 · De un script de un solo golpe a una aplicación con menú

## Punto de partida

El programa analizaba **un** jab, de **una** persona anónima, leyendo `data/jab.json`. Los ángulos medidos estaban mezclados dentro del mismo archivo que los rangos correctos, y `main.py` lo hacía todo: abrir el archivo, calcular e imprimir.

## Resumen de los cambios

1. Los datos se parten en dos carpetas: `data/techniques/` y `data/users/`.
2. Cada técnica (`jab`, `crochet`, `upper`) tiene ahora sus propios ángulos y rangos.
3. Tres boxeadores de prueba con mediciones distintas.
4. Se quitan tres bloques de excepciones que sobraban.
5. `main.py` se parte en funciones con una responsabilidad cada una, con menú y `match`.
6. Nace `library/datos.py`, el único módulo que toca el disco.
7. `library/__init__.py` deja de estar vacío y acorta los imports.
8. Apuntes nuevos en `APRENDIZAJE.md` (pathlib) y README actualizado.

---

## 1. Separar "cómo debería hacerse" de "cómo lo ha hecho"

Antes, `data/jab.json` guardaba el rango correcto y el ángulo medido en la misma línea:

```json
{"nombre": "codo", "medido": 148, "rango_min": 160, "rango_max": 180, "tolerancia": 20, "importancia": 2}
```

El problema es que son dos cosas de naturaleza distinta. El rango del codo en un jab es el mismo para todo el mundo; el ángulo medido cambia con cada persona y cada golpe. Mezclados, para añadir un segundo boxeador habría que duplicar los rangos enteros.

Ahora:

- **`data/techniques/<tecnica>.json`** → la definición: qué ángulos se miran, qué rango es correcto, qué tolerancia y qué importancia tiene cada uno.
- **`data/users/<nombre>.json`** → solo las mediciones, agrupadas por técnica.

```json
{
  "nombre": "Luis",
  "tecnicas": {
    "jab": { "codo": 150.7, "hombro": 101.2, "cadera": 57.8 }
  }
}
```

El nombre del archivo **es** el dato: `jab.json` → técnica `jab`, `Luis.json` → boxeador `Luis`. El programa recorre las carpetas y los descubre solo, así que añadir un boxeador es dejar caer un JSON, sin tocar código.

## 2. Cada técnica con sus propios ángulos

Las tres técnicas eran copias idénticas del jab. Ahora cada una tiene cinco ángulos con rangos acordes al movimiento real:

| | codo | hombro | cadera | rodilla | tronco |
|---|---|---|---|---|---|
| **jab** (brazo extendido) | 160–180 | 80–100 | 40–60 | adelantada 150–170 | 0–15 |
| **crochet** (codo cerrado, rotación) | 80–100 | 70–95 | 25–45 | trasera 140–165 | 10–25 |
| **upper** (ascendente, piernas flexionadas) | 45–75 | 40–65 | 30–55 | adelantada 110–140 | 5–20 |

La `importancia` también cambia según la técnica: en el jab manda el codo (extensión), en el crochet la cadera (la rotación es la que da la potencia) y en el upper la rodilla (el impulso sale de las piernas).

Las mediciones de David, Luis y Maria se generaron al azar: un 70% caen dentro del rango y el resto se desvía dentro de la tolerancia, para que las notas salgan variadas en lugar de todas 100.

## 3. Excepciones que sobraban

Se quitaron tres bloques:

**Los dos envoltorios `TypeError → ValueError`** de `calcular_puntos_angulo` y `calcular_nota`:

```python
# antes
try:
    ...toda la función...
except TypeError as error:
    raise ValueError("el ángulo, el rango y la tolerancia tienen que ser números") from error
```

Dos motivos para borrarlo: Python ya avisa solo si le pasas texto donde espera números, y el `try` envolvía la función entera, así que escondía en qué línea había fallado de verdad.

**El re-envoltorio de `main.py`** alrededor de `calcular_nota`, que solo añadía el prefijo "No puedo calcular la nota:" a un mensaje que ya era claro por sí mismo.

**Lo que se mantuvo**, porque sí dice algo que Python no diría:

| Excepción | Qué aporta |
|---|---|
| `FileNotFoundError` | La ruta exacta del archivo que falta |
| `json.JSONDecodeError` | Qué archivo tiene el JSON roto |
| `KeyError` | Qué campo falta y en qué ángulo |
| Validaciones de negocio | `tolerancia <= 0`, `rango_min > rango_max`, importancias que suman 0 |

La regla que salió de aquí: **una excepción se justifica si el mensaje que das es mejor que el que daría Python solo.** Si no, estorba.

## 4. La discusión de fondo: ¿quién carga los datos?

El debate fue dónde poner la lectura de archivos. Dos opciones:

1. Que la cargue `main` y le pase los datos ya leídos a la función de cálculo.
2. Que la función de cálculo reciba nombres (`"Luis"`, `"jab"`) y cargue por dentro.

La **1** ensucia `main`, que pasa a conocer la estructura interna del JSON (`usuario["tecnicas"][tecnica]`) cuando debería ocuparse solo del flujo. La **2** deja `main` limpio pero convierte la función de cálculo en impura: los tests de la media ponderada pasarían a depender del contenido de `data/`, y un test podría romperse porque alguien editó `Luis.json`. Y lo más grave a futuro: cuando los ángulos vengan de un vídeo en lugar de un JSON, una función que abre archivos no sirve.

**La salida fue no elegir.** El problema de la 1 no era la carga en sí, sino que estuviese *dentro de `main`*. Se le puso nombre y se sacó a una función propia, `evaluar()`. Quedan tres niveles:

```
main()              el flujo        → pregunta, llama, muestra
  evaluar()         el pegamento    → carga los datos y delega
    analizar_tecnica()  el cálculo  → pura, no toca disco ni pantalla
```

## 5. Cómo quedó `main.py`

### `analizar_tecnica(angulos, medidos)` — el cálculo

Recibe la lista de ángulos de la técnica y un diccionario de mediciones. Recorre cada ángulo, saca sus puntos con `calcular_puntos_angulo` y va llenando tres listas en paralelo: `detalles` (para imprimir después), `puntos_lista` e `importancias_lista` (para la nota). Al final devuelve una tupla:

```python
return detalles, calcular_nota(puntos_lista, importancias_lista)
```

Lo importante es lo que **no** hace: no abre archivos y no imprime. Por eso se puede probar en dos líneas, sin tocar `data/`:

```python
detalles, nota = analizar_tecnica(angulos, {"codo": 150, "hombro": 90})
assert nota == 62.5
```

Y por eso el día que los ángulos salgan de un detector de poses, esta función no cambia: le da igual de dónde venga el diccionario.

### `evaluar(usuario, tecnica)` — el pegamento

Es el único sitio del programa que sabe cómo está montado el JSON de usuario:

```python
medidos = usuario.get("tecnicas", {}).get(nombre_tecnica)
if medidos is None:
    raise ValueError(f"{nombre_usuario} no tiene mediciones de {nombre_tecnica}.")
```

Ese doble `.get()` evita dos `KeyError` feos (falta la clave `tecnicas`, o falta esa técnica dentro) y los convierte en un mensaje que se entiende. Es también el sitio natural para la pregunta "¿existe este dato?", que antes no tenía dónde ir.

### `mostrar_resultado(...)` y `elegir_opcion(...)` — la presentación

`mostrar_resultado` solo imprime; recibe los datos ya calculados.

`elegir_opcion(titulo, opciones)` es **una sola función para los dos menús de lista**, en vez de una para boxeadores y otra para técnicas. Fue una decisión deliberada: las opciones salen de los archivos, así que un `match` con las personas escritas a mano (`case "1": usuario = "David"`) obligaría a editar el código cada vez que se añade un boxeador. Numerando una lista que llega por parámetro, el menú se adapta solo.

```python
for numero, opcion in enumerate(opciones, start=1):
    print(f"  {numero}. {opcion}")
```

Devuelve `None` si se pulsa `0`, y repite la pregunta mientras lo tecleado no sea un número válido.

### `analizar_y_mostrar(...)` — el único `try/except` del programa

No estaba en el plan inicial. Apareció porque las dos opciones del menú repetían exactamente el mismo bloque, así que se extrajo:

```python
try:
    detalles, nota = evaluar(nombre_usuario, nombre_tecnica)
    mostrar_resultado(nombre_usuario, nombre_tecnica, detalles, nota)
except ValueError as error:
    print(error)
```

Aquí está la consecuencia práctica de haber limpiado las excepciones: como ahora todos los errores de datos llegan como `ValueError` con un mensaje ya legible, **un solo `except` dentro del bucle** los atrapa todos, imprime el aviso y devuelve al menú. Antes, un JSON roto cerraba el programa con `SystemExit(1)`.

### `main()` — el flujo

Un `while True` con un `match` sobre lo que devuelve `menu_principal()`. `match` encaja aquí porque las acciones sí son fijas (analizar / informe / salir), al contrario que las listas de personas.

```python
case "2":
    usuario = elegir_opcion("Boxeador", listar_usuarios())
    if usuario is None:
        continue
    for tecnica in listar_tecnicas():
        analizar_y_mostrar(usuario, tecnica)
```

El `case _` final recoge cualquier tecla que no sea una opción. El `continue` después de cada `elegir_opcion` es lo que hace funcionar el "0. Volver": si el usuario cancela, se salta el resto y vuelve a pintarse el menú.

La opción 2 (informe completo) salió casi gratis: es la 1 con un `for` alrededor. Esa es exactamente la reutilización que se buscaba al sacar los menús fuera del cálculo.

## 6. `library/datos.py`

Módulo nuevo, el único que toca el disco. Cuatro funciones públicas y una privada:

```python
RUTA_DATOS = Path(__file__).parent.parent / "data"

def listar_tecnicas():
    return sorted(ruta.stem for ruta in RUTA_TECNICAS.glob("*.json"))
```

`.glob("*.json")` lista los archivos y `.stem` da el nombre sin extensión: de `data/users/Luis.json` sale `"Luis"`. Así se descubren boxeadores y técnicas sin tener ninguna lista escrita a mano en el código.

`_leer_json` es privada (guion bajo) y es la que centraliza el `try/except` de archivo no encontrado y JSON inválido, para no repetirlo en cada función de carga.

## 7. `library/__init__.py`

Estaba vacío. Ahora importa las funciones de los cuatro módulos y las vuelve a exponer, así que `main.py` pasó de tres imports a uno:

```python
# antes
from library.calcular_puntos_angulo import calcular_puntos_angulo
from library.calcular_nota import calcular_nota
from library.datos import cargar_tecnica, cargar_usuario, listar_tecnicas, listar_usuarios

# ahora
from library import (calcular_nota, calcular_puntos_angulo, cargar_tecnica, ...)
```

Dentro del `__init__.py` los imports son **relativos** (`from .datos import ...`): el punto significa "esta misma carpeta", y evita tener que tocar los archivos internos si algún día se renombra `library/`.

`_leer_json` no se importa ahí, y por eso queda fuera del paquete. Ojo con el matiz: lo que la deja fuera es **no estar en el `__init__.py`**, no el `__all__` — `__all__` solo controla qué se lleva `from library import *`.

## 8. Documentación

- **`APRENDIZAJE.md`**: sección nueva de **pathlib** (por qué `Path` en vez de cadenas, tabla con `.parent`, `.name`, `.stem`, `.suffix`, `.glob()`, `.read_text()`…, y la diferencia entre atributos y métodos), más un apartado práctico de cómo se usa el `__init__.py` en este proyecto.
- **`README.md`**: estructura del proyecto actualizada, el menú nuevo, el formato de los dos tipos de JSON y una tabla de qué hace y qué no hace cada capa.

---

## Lo aprendido

- **Separar los datos por naturaleza, no por conveniencia.** Rangos y mediciones acabaron en archivos distintos porque cambian por motivos distintos.
- **Una excepción se justifica por el mensaje que aporta.** Si no mejora lo que diría Python, estorba y esconde el fallo real.
- **Una función pura es una función testeable.** Sacar la lectura de archivos de `analizar_tecnica` es lo que permite probarla con datos escritos a mano y reutilizarla mañana con ángulos de vídeo.
- **`match` sirve para opciones fijas, no para listas que salen de los archivos.** Para eso, una función de menú parametrizada.
- **Cuando dos ramas del código repiten el mismo bloque, ahí hay una función esperando.** Así salió `analizar_y_mostrar`.

## Pendiente

1. Tests con `pytest` de `analizar_tecnica()`, `calcular_puntos_angulo()` y `calcular_nota()`.
2. `library/geometry.py`: sacar los ángulos de un vídeo y pasárselos a `analizar_tecnica()`.
