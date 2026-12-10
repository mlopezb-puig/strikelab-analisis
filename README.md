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
python main2.py
```

Imprime los puntos de cada ángulo y la nota final.

## Cómo se calcula la nota

- **Desviación:** 0 si el ángulo cae dentro de su rango (`rango_min`–`rango_max`). Si se sale, es la distancia en grados hasta el extremo más cercano.
- **Puntos por ángulo:** `100 × (1 − desviación / tolerancia)`, con un mínimo de 0.
- **Nota final:** media de los puntos de cada ángulo, ponderada por su importancia.

Los datos de prueba son el jab del documento funcional. El codo queda en 40 puntos con importancia 2; hombro y cadera, dentro de su rango, valen 100. La nota es 70.

## Estructura del proyecto

```text
StrikeLab_Analisis/
├── README.md
├── APRENDIZAJE.md       apuntes de lo que voy aprendiendo
├── requirements.txt
├── .gitignore
├── main2.py             punto de entrada: carga el jab, llama a las funciones e imprime
├── library/
│   ├── calcular_puntos_angulo.py  puntos de un ángulo (0-100)
│   ├── calcular_nota.py           media ponderada de esos puntos
│   └── geometry.py                cálculo de ángulos (en desarrollo)
└── data/
    └── jab.json         ángulo medido, rango, tolerancia e importancia
```

`library/` solo contiene funciones que reciben datos y devuelven datos. Todo lo que imprime o carga datos está en `main2.py`.

## Regenerar las dependencias

Con el entorno **activado**:

```bash
pip freeze > requirements.txt
```

Si usas Windows PowerShell, comprueba después que el archivo está en UTF-8.

## Próximos pasos

1. Medir los ángulos a partir de un vídeo (`library/geometry.py`), en lugar de leerlos de `data/jab.json`.
2. Montar un esqueleto mínimo de extremo a extremo: una pantalla en la app que llama a un endpoint del backend, que lee un dato de PostgreSQL y lo devuelve.
