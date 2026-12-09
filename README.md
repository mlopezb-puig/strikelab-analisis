# Strike Lab · Análisis de técnica

Mini software en Python que puntúa de 0 a 100 la técnica de un golpe a partir de los ángulos medidos. Es la base del módulo de análisis de Strike Lab, una app que analiza la técnica de boxeo y kickboxing a partir de vídeo.

> Estado: versión de aprendizaje. Los ángulos medidos son datos simulados.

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

   `requirements.txt` incluye también librerías para fases posteriores (MediaPipe, OpenCV) que el programa actual aún no usa.

## Uso

```bash
python main.py
```

Imprime los puntos de cada ángulo y la nota final.

## Cómo se calcula la nota

- **Puntos por ángulo:** `100 × (1 − desviación / tolerancia)`, con un mínimo de 0. La desviación es la distancia entre el ángulo medido y el ideal.
- **Nota final:** media de los puntos de cada ángulo, ponderada por su importancia.

## Estructura del proyecto

```text
ScriptAnalisis-test/
├── README.md
├── APRENDIZAJE.md       apuntes de lo que voy aprendiendo
├── requirements.txt
├── .gitignore
├── main.py              punto de entrada: carga los datos, llama a las funciones e imprime
├── library/
│   ├── __init__.py
│   ├── scoring.py       puntos por ángulo y nota final
│   └── geometry.py      cálculo de ángulos (en desarrollo)
└── data/
    └── datos_prueba.py  ángulos medidos, ideal, tolerancia e importancias simulados
```

`library/` solo contiene funciones que reciben datos y devuelven datos. Todo lo que imprime o carga datos está en `main.py`.

## venv vs pyenv

`venv` aísla las librerías de cada proyecto para que no se mezclen entre sí. `pyenv` gestiona qué versiones de Python hay instaladas en el equipo. No compiten: `pyenv` elige el Python y `venv` crea, sobre ese Python, el entorno del proyecto. Este proyecto usa `venv`.

## Regenerar las dependencias

Con el entorno **activado**:

```bash
pip freeze > requirements.txt
```

Si usas Windows PowerShell, comprueba después que el archivo está en UTF-8.

## Próximos pasos

1. Cargar la referencia de cada ángulo (ideal, tolerancia, importancia) desde un archivo JSON.
2. Montar un esqueleto mínimo de extremo a extremo: una pantalla en la app que llama a un endpoint del backend, que lee un dato de PostgreSQL y lo devuelve.
