# Strike Lab · Análisis de técnica

Mini software en Python que puntúa de 0 a 100 la técnica de un golpe a partir de los ángulos medidos. Es la base del módulo de análisis de Strike Lab, una app que analiza la técnica de boxeo y kickboxing a partir de vídeo.

> Estado: versión de aprendizaje. Los ángulos medidos son datos simulados.

## Requisitos

- Python 3.10 o superior
- pip (viene con Python)

## Instalación

1. Clona el repositorio y entra en la carpeta:

   ```bash
   git clone https://github.com/mlopezb-puig/strikelab-analisis
   cd strikelab-analisis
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

   `requirements.txt` incluye también librerías para fases posteriores (MediaPipe, OpenCV) que el programa actual aún no usa.

## Uso

```bash
python main.py
```

Arranca un menú por consola:

```text
=== StrikeLab ===
  1. Analizar una técnica
  2. Informe completo de un boxeador
  0. Salir
```

La opción 1 pide un boxeador y una técnica y muestra el desglose. La opción 2 analiza todas las técnicas de un mismo boxeador. En cualquier lista, `0` vuelve atrás.

```text
Luis — jab
  codo: medido 150.7º, rango 160–180, tolerancia 20º, importancia 3 -> 53.5 puntos
  hombro: medido 101.2º, rango 80–100, tolerancia 15º, importancia 2 -> 92.0 puntos
  cadera: medido 57.8º, rango 40–60, tolerancia 20º, importancia 1 -> 100.0 puntos
  rodilla_adelantada: medido 158.6º, rango 150–170, tolerancia 15º, importancia 1 -> 100.0 puntos
  tronco: medido 6.6º, rango 0–15, tolerancia 10º, importancia 2 -> 100.0 puntos
  Nota total: 82.7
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

El nombre del archivo **es** el nombre de la técnica o del boxeador: el programa recorre las carpetas y lo saca de ahí. Para añadir un boxeador nuevo basta con dejar su JSON en `data/users/`, sin tocar el código.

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
│   └── datos.py                    lectura de los JSON de data/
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
| `library/datos.py` | Lee los JSON de `data/` | Calcular |
| `library/calcular_*.py` | Las matemáticas de la nota | Leer archivos ni imprimir |
| `library/evaluacion.py` → `analizar_tecnica()` | Puntúa una técnica entera | Leer archivos ni imprimir |
| `library/evaluacion.py` → `evaluar()` | Une datos y cálculo | Preguntar nada al usuario |
| `main.py` | El menú, el flujo y los `print` | Calcular |

`analizar_tecnica()` recibe los datos ya cargados, así que se puede probar con diccionarios escritos a mano y, más adelante, alimentarla con ángulos sacados de un vídeo sin cambiarla.

## Regenerar las dependencias

Con el entorno **activado**:

```bash
pip freeze > requirements.txt
```

Si usas Windows PowerShell, comprueba después que el archivo está en UTF-8.

## Próximos pasos

1. Tests con `pytest` de `analizar_tecnica()`, `calcular_puntos_angulo()` y `calcular_nota()`.
2. Medir los ángulos a partir de un vídeo (`library/geometry.py`, pendiente) y pasárselos a `analizar_tecnica()` en lugar de leerlos de `data/users/`.
3. Montar un esqueleto mínimo de extremo a extremo: una pantalla en la app que llama a un endpoint del backend, que lee un dato de PostgreSQL y lo devuelve.
