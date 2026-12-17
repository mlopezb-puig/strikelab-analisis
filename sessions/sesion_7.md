# Sesión 7 · Menú dinámico, capas separadas y ángulos sacados de una foto

## Punto de partida

El feedback de la sesión anterior pedía cuatro cosas:

1. **Menú dinámico**: quitar el menú hecho con `print` y definirlo como una estructura de datos que una función recorra. Una opción nueva no debe obligar a tocar el código del menú.
2. **Evaluar desde JSON o desde imagen**: carpeta de fotos, opción nueva en el menú, y que `evaluar` sepa de dónde vienen los ángulos. Para la imagen, una función que reciba la foto y devuelva los ángulos **medidos de verdad**.
3. **Comentar ese código con mis palabras.**
4. **Separar analizar y mostrar, acortar `main` y poner tipos.**

## Resumen de los cambios

1. El menú principal pasa a ser un diccionario `MENU` (texto → función).
2. `elegir_opcion` sirve también para el menú principal gracias a un parámetro nuevo, `texto_cero`.
3. `analizar_tecnica` y `evaluar` salen de `main.py` a `library/evaluacion.py`.
4. `analizar_y_mostrar` se renombra a `mostrar_evaluacion`.
5. Anotaciones de tipos en todas las funciones.
6. Nace `library/imagen.py`: mide los ángulos de una foto con MediaPipe.
7. `evaluar` recibe un parámetro `origen` (`"json"` o `"imagen"`).
8. Carpetas nuevas: `data/images/` (fotos) y `models/` (modelo de MediaPipe).
9. Opción 3 en el menú: "Evaluar desde imagen".

---

## 0. El orden: 1 → 4 → 2 → 3

No se hicieron en el orden del enunciado. El 4 (ordenar el código y poner tipos) se adelantó al 2 (imágenes), porque así el código nuevo, que es el más grande, ya nacía en su sitio y con tipos, sin tener que rehacerlo después. El 3 va al final porque consiste en comentar el código del 2.

---

## 1. Menú dinámico

### El problema

Cada opción del menú estaba escrita en **dos sitios** que tenían que coincidir:

```python
print("  1. Analizar una técnica")   # en menu_principal()
...
case "1":                             # en main()
```

Para añadir una opción había que tocar las dos funciones y no equivocarse con el número.

### Decisiones

| Pregunta | Opciones | Elegida y por qué |
|---|---|---|
| ¿Dónde vive la estructura? | Lista/dict de Python o archivo `menu.json` | **Python.** Un JSON no puede guardar funciones, solo texto, así que haría falta otro diccionario que tradujera `"analizar"` → función. Es una capa más que no ahorra nada: cada opción nueva necesita igualmente su función. |
| ¿Quién pone los números? | `enumerate` o un campo `"tecla"` escrito a mano | **`enumerate`.** El orden de la estructura decide el número, así que no puede haber duplicados ni huecos. |
| ¿Cómo se sale? | (a) "0. Salir" fijo en la función del menú, o (b) "Salir" como un ítem más | **(a).** Salir no es una funcionalidad, es parte del menú, y no va a cambiar. |

### Primer intento (descartado): lista de dicts + `lambda`

La primera versión era una lista de dicts `{"texto": ..., "accion": ...}`, y `elegir_opcion` recibía un parámetro `etiqueta` (una función) para saber cómo mostrar cada dict:

```python
elegir_opcion(..., etiqueta=lambda item: item["texto"])
```

Funcionaba, pero tenía dos problemas:
- **Era demasiado complejo para mi nivel**: funciones como parámetro, `lambda`...
- **Pylance daba un aviso**: `Argument of type "(item) -> ..." cannot be assigned to parameter "etiqueta" of type "type[str]"`. Como el valor por defecto era `etiqueta=str`, Pylance deducía que el parámetro tenía que ser "la clase `str`" y no aceptaba una `lambda`. El programa funcionaba, pero el aviso señalaba que la solución era más rebuscada de lo necesario.

### Versión final: un diccionario

```python
MENU = {
    "Analizar una técnica": opcion_analizar_tecnica,
    "Informe completo de un boxeador": opcion_informe_completo,
    "Evaluar desde imagen": opcion_evaluar_imagen,
}

def main() -> None:
    while True:
        texto = elegir_opcion("StrikeLab — Menú principal", list(MENU), "Salir")
        if texto is None:
            print("Hasta luego.")
            break
        accion = MENU[texto]
        accion()
```

- `list(MENU)` da la lista de textos, que `elegir_opcion` ya sabía mostrar.
- `MENU[texto]` devuelve la función, y `accion()` la ejecuta.
- Los diccionarios guardan el orden en que se escriben, así que `enumerate` numera siempre igual.

**La idea clave: las funciones son datos.** En `MENU` las funciones van **sin paréntesis**: se guarda la función, no se ejecuta. Los paréntesis se ponen después, en `accion()`. Si se pusieran dentro del diccionario, las funciones se ejecutarían al arrancar el programa y se guardaría `None`.

**`texto_cero`**: un parámetro con valor por defecto (`"Volver"`) para que el menú principal pueda mostrar "Salir". Las llamadas que ya existían no cambian.

Lo que había dentro de cada `case` se convirtió en una función con nombre (`opcion_analizar_tecnica`, `opcion_informe_completo`). Los `continue` pasaron a ser `return`, porque ya no estaban dentro del bucle.

**La prueba del enunciado:** para añadir "Ver ranking" bastaría con escribir `def opcion_ranking():` y añadir una línea a `MENU`. Ni `main()` ni `elegir_opcion()` se tocan. Así fue exactamente como entró la opción 3 en el paso 2.

---

## 4. Separar analizar y mostrar, acortar `main`, tipos

### Qué estaba mezclado

Las funciones ya estaban separadas, pero **el archivo no**: `main.py` contenía a la vez el cálculo (`analizar_tecnica`, `evaluar`) y la consola (`print`, `input`, el menú).

### Qué se hizo

- **`library/evaluacion.py`** (nuevo): `analizar_tecnica` y `evaluar`, movidas tal cual. Es la parte que calcula y no hace ningún `print`.
- **`main.py`**: solo queda la interfaz. Pasa de ~165 a ~95 líneas e importa únicamente `evaluar`, `listar_tecnicas`, `listar_usuarios` y, desde el paso 2, `listar_imagenes`.

| Archivo | Qué hace |
|---|---|
| `library/evaluacion.py` | Calcula |
| `main.py` | Muestra y pregunta |

### El nombre `analizar_y_mostrar`

Al revisar, saltó una duda: ¿no seguía en `main.py` una función que "analiza y muestra"? Lo que hace en realidad es pedir la evaluación a `library`, imprimirla y, si algo falla, avisar y volver al menú. **No calcula nada**: son tres tareas de interfaz, así que su sitio es `main.py`. El problema era el nombre, que decía justo lo que había que separar. Se renombró a **`mostrar_evaluacion`**.

Eliminarla y copiar su `try/except` en las dos opciones del menú se descartó, porque volvería a repetirse el mismo bloque, que es precisamente por lo que nació esta función en la sesión 6.

### Tipos: versión sencilla

Primero se propuso usar `TypedDict` (para describir las claves de los dicts de los JSON) y `dataclass` (para los resultados). **Se descartó por ser demasiado complejo para mi nivel.** Se usaron solo anotaciones básicas:

| Anotación | Se lee como |
|---|---|
| `nombre: str` | el parámetro es un texto |
| `-> float` | la función devuelve un número decimal |
| `-> None` | no devuelve nada, solo imprime |
| `-> str \| None` | devuelve un texto, o `None` si se pulsa 0 |
| `-> list[str]` | devuelve una lista de textos |
| `-> tuple[list[dict], float]` | devuelve dos cosas: la lista de detalles y la nota |

**`_leer_json` no lleva tipo de retorno a propósito**: según el archivo devuelve una lista (técnica) o un dict (usuario). Los tipos concretos los ponen `cargar_tecnica -> list[dict]` y `cargar_usuario -> dict`.

**Importante:** Python **no comprueba** los tipos al ejecutar. Sirven para que las personas y el editor (Pylance) entiendan qué espera cada función y avisen de errores antes de ejecutar.

---

## 2. Evaluar desde JSON o desde imagen

### La pregunta previa: ¿qué diferencia hay entre `analizar_tecnica` y `evaluar`?

| | `analizar_tecnica(angulos, medidos)` | `evaluar(nombre_usuario, nombre_tecnica, origen)` |
|---|---|---|
| Recibe | Los datos **ya cargados** | Solo **nombres** (`"David"`, `"jab"`) |
| Hace | Las cuentas: puntos por ángulo y nota | **Va a buscar** los datos y se los pasa a `analizar_tecnica` |
| ¿Sabe de archivos? | No | Sí |

En una cocina, `analizar_tecnica` sería el cocinero, que solo necesita los ingredientes encima de la mesa, y `evaluar` quien va a buscarlos a la despensa. Con una imagen solo cambia **la despensa**, así que `analizar_tecnica` **no se tocó**. La separación que se hizo en la sesión 6 "por si algún día los ángulos venían de otro sitio" se ha aprovechado ahora.

### Decisiones

**El nombre del archivo es el dato.** Las fotos se renombraron a `David_jab.png` y `Luis_crochet.png`. Es la misma idea que `Luis.json` → `"Luis"` de la sesión 6: con el nombre ya se sabe de quién es y qué técnica es, sin preguntar nada. El menú lista las fotos y separa el nombre por el `_`:

```python
usuario, tecnica = imagen.split("_")
mostrar_evaluacion(usuario, tecnica, "imagen")
```

**`evaluar` recibe el origen**, como pedía el enunciado, con `"json"` por defecto para que las opciones 1 y 2 sigan funcionando sin cambios:

```python
def evaluar(nombre_usuario, nombre_tecnica, origen="json"):
    angulos = cargar_tecnica(nombre_tecnica)
    if origen == "imagen":
        medidos = medir_angulos_imagen(ruta_imagen(nombre_usuario, nombre_tecnica))
    elif origen == "json":
        ...lo de siempre...
    else:
        raise ValueError(f"Origen desconocido: {origen}. ...")
    return analizar_tecnica(angulos, medidos)
```

**La foto devuelve el mismo formato que el JSON.** `medir_angulos_imagen` devuelve `{"codo": 177.5, "hombro": 97.5, ...}`, igual que la parte de `tecnicas` de `David.json`. Por eso `analizar_tecnica` lo acepta sin cambiar nada.

**Se miden siempre todos los ángulos**, incluidas las dos rodillas. `analizar_tecnica` solo mira los que pide la técnica (el jab usa `rodilla_adelantada` y el crochet `rodilla_trasera`) e ignora el resto.

### `library/imagen.py`

1. **`detectar_puntos`**: le pasa la foto a MediaPipe, que devuelve 33 puntos del cuerpo. Se quedan los 10 que hacen falta (hombros, codo, muñeca, caderas, rodillas y tobillos). MediaPipe da las coordenadas entre 0 y 1, así que se multiplican por el ancho y el alto de la foto para pasarlas a píxeles. Si no, en una foto no cuadrada los ángulos saldrían deformados.
2. **Comprobación de visibilidad** (RNF5 del documento funcional): si un punto tiene visibilidad menor de 0.5, se lanza `ValueError("no se ve bien el punto ... Revisa el encuadre y la luz.")`. Ese error lo recoge el `try/except` que ya había en `mostrar_evaluacion`, así que el programa avisa y vuelve al menú, sin cerrarse.
3. **`angulo_entre(a, b, c)`**: el ángulo en el vértice `b` formado por los puntos `a`, `b` y `c`, calculado con trigonometría (`atan2`).
4. **`medir_angulos_imagen`**: calcula los seis ángulos y los redondea a un decimal.

### Cómo se mide cada ángulo

El documento funcional explica cómo se calcula la nota, pero **no definía entre qué puntos se mide cada ángulo**. Se decidió así (las dos fotos son de guardia ortodoxa y golpean con el brazo izquierdo):

| Ángulo | Puntos |
|---|---|
| codo | hombro → **codo** → muñeca (izq.) |
| hombro | cadera → **hombro** → codo (izq.) |
| cadera | rodilla izq. → **centro de cadera** → rodilla der. (apertura de piernas, provisional) |
| rodilla_adelantada | cadera → **rodilla** → tobillo (izq.) |
| rodilla_trasera | cadera → **rodilla** → tobillo (der.) |
| tronco | inclinación de la línea centro de cadera → centro de hombros respecto a la vertical |

**Verificación:** se dibujó el esqueleto detectado sobre las dos fotos y los puntos caen en su sitio: el brazo y la pierna izquierdos son los que van delante y golpean. Los ángulos están medidos de verdad sobre el cuerpo, no inventados.

### El modelo de MediaPipe

La versión instalada (1.2.3) ya no trae la API antigua `mp.solutions`. Solo tiene la nueva, `mediapipe.tasks`, que necesita un archivo de modelo: `pose_landmarker_full.task` (9 MB). **Se subió al repo** en `models/` para que se pueda ejecutar sin pasos extra.

### Resultados

| Foto | Nota | Comentario |
|---|---|---|
| `David_jab.png` | **91.4** | Brazo estirado (177.5º), horizontal (97.5º), tronco recto (4.2º). Solo falla la cadera. |
| `Luis_crochet.png` | **25.5** | Codo a 159.5º cuando el rango es 80–100, y cadera y tronco fuera de rango. |

Por qué el crochet sale tan bajo:
1. En la foto **el brazo está bastante abierto**, más que en un crochet de manual.
2. **Es una foto 2D.** El crochet dobla el codo en horizontal, hacia el saco. Vista de perfil, esa curva casi no se aprecia y el brazo parece más recto de lo que está. Con el tronco pasa lo mismo: la inclinación se ve, pero el giro no (sale 0.6º).
3. **Los rangos de las técnicas se inventaron en la sesión 6** sin ninguna foto delante. Es la primera vez que se comparan con un cuerpo real, y no encajan del todo.

### Cómo se mediría bien la cadera

Ahora mide **apertura de piernas**, que es lo que permite una foto plana. Lo que de verdad importa es la **rotación de cadera**: cuánto gira la línea que une las dos caderas. Ese giro ocurre en profundidad, hacia la cámara, y una foto 2D no tiene profundidad. Para medirlo bien:

1. **Puntos en 3D.** MediaPipe también devuelve `pose_world_landmarks`, con coordenada `z` (profundidad) en metros. Con `x` y `z` se puede calcular hacia dónde apunta la línea de caderas **vista desde arriba**. Esto arreglaría también el codo del crochet.
2. **La rotación como una diferencia, con vídeo.** Rotar es un cambio, no una postura: se mide el ángulo de la cadera en el frame de guardia y en el de impacto, y la diferencia son los grados girados. Encaja con el "frame clave" del documento funcional.
3. **Comparar caderas con hombros**: la diferencia de giro entre las dos líneas indica si la cadera arrastra al tronco, que es de donde sale la potencia.

### Los mensajes de MediaPipe

En cada análisis MediaPipe imprime unas 50 líneas de `INFO/WARNING`. No son errores: es el motor interno, escrito en C++, contando lo que hace. Se intentó silenciarlo con variables de entorno (`GLOG_minloglevel`, `TF_CPP_MIN_LOG_LEVEL`) y **no funcionó**, así que se quitó ese código para no dejar líneas que no hacen nada. Esos mensajes salen por la salida de errores, así que se pueden ocultar al ejecutar:

```
python main.py 2>$null
```

---

## Lo aprendido

- **Las funciones son datos**: se pueden guardar en un diccionario y llamarlas más tarde. En eso se basa el menú dinámico.
- **La solución más sencilla que cumple el requisito es la mejor.** La versión con `lambda` funcionaba, pero el diccionario hace lo mismo con menos conceptos.
- **Un aviso del editor puede indicar un diseño mejorable**, no solo un error.
- **Separar por archivos, no solo por funciones.** `library/` calcula y `main.py` muestra.
- **Un buen nombre forma parte del diseño.** `analizar_y_mostrar` hacía lo correcto, pero su nombre decía lo contrario.
- **Los tipos documentan, no obligan.** Python no los comprueba al ejecutar.
- **Una función pura se reutiliza sola.** `analizar_tecnica` ha pasado de JSON a fotos sin cambiar ni una línea.
- **Comprobar antes de fiarse.** Dibujar el esqueleto sobre la foto confirmó que los ángulos eran reales, y que el lado izquierdo era el que golpeaba.
- **Una foto 2D tiene límites**: todo lo que gira en profundidad (cadera, codo del crochet) se mide mal.

## Pendiente

1. **Paso 3: comentar `library/imagen.py` con mis palabras**, función a función. Se dejó sin comentarios a propósito.
2. Medir la rotación de cadera bien, con `pose_world_landmarks` (3D).
3. Revisar los rangos de las técnicas con fotos y vídeos reales.
4. Tener en cuenta la guardia zurda: ahora se da por hecho que golpea el brazo izquierdo.
5. Tests con `pytest` de `analizar_tecnica()`, `calcular_puntos_angulo()`, `calcular_nota()` y `angulo_entre()`.
