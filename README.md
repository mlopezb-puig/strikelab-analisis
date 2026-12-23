# Strike Lab · Análisis de técnica

Mini software en Python que puntúa de 0 a 100 la técnica de un golpe a partir de sus ángulos. Los ángulos pueden venir de un archivo JSON o medirse en una foto con MediaPipe. Es la base del módulo de análisis de Strike Lab, una app que analiza la técnica de boxeo y kickboxing a partir de vídeo.

> Estado: versión de aprendizaje. Los ángulos de `data/users/` son datos simulados; los de `data/images/` se miden de verdad sobre la foto.

## Requisitos

- Python 3.10 o superior
- pip (viene con Python)

## Instalación

1. Clona el repositorio y entra en la carpeta:

   ```bash
   git clone https://github.com/mlopezb-puig/ScriptAnalisis-test
   cd ScriptAnalisis-test
   ```

2. Crea y activa un entorno virtual:

   ```bash
   python -m venv .venv

   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1

   # macOS / Linux
   source .venv/bin/activate
   ```

3. Instala las dependencias (con el entorno activado):

   ```bash
   pip install -r requirements.txt
   ```

   Incluye MediaPipe, que detecta el cuerpo en las fotos. El modelo que necesita (`models/pose_landmarker_full.task`) ya viene en el repositorio, así que no hay que descargar nada más.

## Uso

```bash
python main.py
```

Arranca un menú por consola:

```text
StrikeLab — Menú principal:
  1. Analizar una técnica
  2. Informe completo de un boxeador
  3. Evaluar desde imagen
  0. Salir
```

- **1. Analizar una técnica:** pide un boxeador y una técnica y muestra el desglose con los ángulos de su JSON.
- **2. Informe completo:** analiza todas las técnicas de un mismo boxeador.
- **3. Evaluar desde imagen:** lista las fotos de `data/images/`, mide los ángulos en la foto elegida y la puntúa.

En cualquier lista, `0` vuelve atrás (o sale, en el menú principal).

```text
Luis — jab
  codo: medido 150.7º, rango 160–180, tolerancia 20º, importancia 3 -> 53.5 puntos
  hombro: medido 101.2º, rango 80–100, tolerancia 15º, importancia 2 -> 92.0 puntos
  cadera: medido 57.8º, rango 40–60, tolerancia 20º, importancia 1 -> 100.0 puntos
  rodilla_adelantada: medido 158.6º, rango 150–170, tolerancia 15º, importancia 1 -> 100.0 puntos
  tronco: medido 6.6º, rango 0–15, tolerancia 10º, importancia 2 -> 100.0 puntos
  Nota total: 82.7
```

Evaluando la foto `David_jab.png` (opción 3):

```text
David — jab
  codo: medido 177.5º, rango 160–180, tolerancia 20º, importancia 3 -> 100.0 puntos
  hombro: medido 97.5º, rango 80–100, tolerancia 15º, importancia 2 -> 100.0 puntos
  cadera: medido 75.5º, rango 40–60, tolerancia 20º, importancia 1 -> 22.5 puntos
  rodilla_adelantada: medido 166.9º, rango 150–170, tolerancia 15º, importancia 1 -> 100.0 puntos
  tronco: medido 4.2º, rango 0–15, tolerancia 10º, importancia 2 -> 100.0 puntos
  Nota total: 91.4
```

MediaPipe escribe muchas líneas de `INFO`/`WARNING` al analizar una foto. No son errores; para ocultarlas:

```bash
python main.py 2>$null        # Windows PowerShell
python main.py 2>/dev/null    # macOS / Linux
```

## Cómo se calcula la nota

- **Desviación:** 0 si el ángulo cae dentro de su rango (`rango_min`–`rango_max`). Si se sale, es la distancia en grados hasta el extremo más cercano.
- **Puntos por ángulo:** `100 × (1 − desviación / tolerancia)`, con un mínimo de 0.
- **Nota final:** media de los puntos de cada ángulo, ponderada por su importancia.

En el ejemplo de arriba, el codo de Luis se queda a 9,3º de su rango con una tolerancia de 20º, así que baja a 53,5 puntos; como además es el ángulo más importante del jab (importancia 3), arrastra la nota hasta 82,7 aunque los demás ángulos estén bien.

## Los datos

Los datos están separados en dos carpetas, porque son dos cosas distintas: **cómo debería hacerse** la técnica y **cómo la ha hecho** una persona.

`data/techniques/<tecnica>.json` — la definición de la técnica: qué ángulos se miran y qué rango se considera correcto en cada uno.

```json
[
  {"nombre": "codo", "rango_min": 160, "rango_max": 180, "tolerancia": 20, "importancia": 3}
]
```

`data/users/<nombre>.json` — los ángulos medidos de un boxeador, agrupados por técnica.

```json
{
  "nombre": "Luis",
  "tecnicas": {
    "jab": { "codo": 150.7, "hombro": 101.2 }
  }
}
```

`data/images/<Boxeador>_<tecnica>.png` — una foto del boxeador haciendo la técnica, por ejemplo `David_jab.png`.

El nombre del archivo **es** el dato: el programa recorre las carpetas y saca de ahí el nombre de la técnica, del boxeador o, en las fotos, de los dos (separados por `_`). Para añadir un boxeador o una foto nueva basta con dejar el archivo en su carpeta, sin tocar el código.

## Cómo se miden los ángulos en una foto

`library/imagen.py` le pasa la foto a MediaPipe, que localiza 33 puntos del cuerpo. Con 10 de ellos (hombros, codo, muñeca, caderas, rodillas y tobillos) se calculan los ángulos:

| Ángulo | Puntos (vértice en negrita) |
|---|---|
| codo | hombro → **codo** → muñeca (izq.) |
| hombro | cadera → **hombro** → codo (izq.) |
| cadera | rodilla izq. → **centro de cadera** → rodilla der. (apertura de piernas, provisional) |
| rodilla_adelantada | cadera → **rodilla** → tobillo (izq.) |
| rodilla_trasera | cadera → **rodilla** → tobillo (der.) |
| tronco | inclinación de la línea cadera → hombros respecto a la vertical |

El resultado tiene el mismo formato que los JSON de `data/users/`, así que la nota se calcula exactamente igual. Si algún punto no se ve bien en la foto, el programa avisa y vuelve al menú.

Limitaciones actuales: las fotos son 2D, así que lo que gira en profundidad (la rotación de cadera, el codo del crochet) se mide mal; y se da por hecho la guardia ortodoxa (golpea el brazo izquierdo).

## Estructura del proyecto

```text
StrikeLab-Core/
├── README.md
├── APRENDIZAJE.md                  apuntes de lo que voy aprendiendo
├── requirements.txt
├── .gitignore
├── main.py                         interfaz de consola: menú y presentación
├── library/
│   ├── __init__.py                 expone las funciones públicas del paquete
│   ├── calcular_puntos_angulo.py   puntos de un ángulo (0-100)
│   ├── calcular_nota.py            media ponderada de esos puntos
│   ├── evaluacion.py               analizar_tecnica() y evaluar()
│   ├── imagen.py                   mide los ángulos de una foto con MediaPipe
│   ├── geometria.py                ángulo entre tres puntos y punto medio
│   └── datos.py                    acceso a los archivos de data/
├── models/
│   └── pose_landmarker_full.task   modelo de pose de MediaPipe
├── data/
│   ├── techniques/                 definición de cada técnica
│   │   ├── jab.json
│   │   ├── crochet.json
│   │   └── upper.json
│   ├── users/                      ángulos medidos de cada boxeador
│   │   ├── David.json
│   │   ├── Luis.json
│   │   └── Maria.json
│   └── images/                     fotos <Boxeador>_<tecnica>.png
│       ├── David_jab.png
│       └── Luis_crochet.png
├── sessions/                       resumen de cada sesión de trabajo
└── docs/                           documento funcional y diseño
```

Cada capa tiene una responsabilidad:

| | Qué hace | Qué **no** hace |
|---|---|---|
| `library/datos.py` | Lee los JSON y localiza las fotos de `data/` | Calcular |
| `library/imagen.py` | Mide los ángulos de una foto | Puntuar ni imprimir |
| `library/geometria.py` | Las matemáticas con puntos (x, y) | Saber de fotos ni de MediaPipe |
| `library/calcular_*.py` | Las matemáticas de la nota | Leer archivos ni imprimir |
| `library/evaluacion.py` → `analizar_tecnica()` | Puntúa una técnica entera | Leer archivos ni imprimir |
| `library/evaluacion.py` → `evaluar()` | Une datos y cálculo | Preguntar nada al usuario |
| `main.py` | El menú, el flujo y los `print` | Calcular |

`analizar_tecnica()` recibe los datos ya cargados, así que le da igual de dónde vengan: ha pasado de leer JSON a recibir ángulos medidos en fotos sin cambiar ni una línea, y lo mismo servirá para vídeo.

## Regenerar las dependencias

Con el entorno **activado**:

```bash
pip freeze > requirements.txt
```

Si usas Windows PowerShell, comprueba después que el archivo está en UTF-8.

## Próximos pasos

1. Calcular los ángulos con NumPy (vectores y producto escalar): el mismo cálculo sirve para puntos 2D y 3D, y es más rápido cuando haya muchos fotogramas.
2. Medir bien la rotación de cadera con los puntos 3D de MediaPipe (`pose_world_landmarks`).
3. Pasar de foto a vídeo: medir los ángulos en el frame clave del golpe.
4. Revisar los rangos de las técnicas comparándolos con fotos y vídeos reales.
5. Soportar la guardia zurda.
6. Tests con `pytest` de `analizar_tecnica()`, `calcular_puntos_angulo()`, `calcular_nota()` y `angulo_entre()`.
7. Montar un esqueleto mínimo de extremo a extremo: una pantalla en la app que llama a un endpoint del backend, que lee un dato de PostgreSQL y lo devuelve.
