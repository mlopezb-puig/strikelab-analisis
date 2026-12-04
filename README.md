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
   cd strike-lab-analisis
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

## Uso

```bash
python main.py
```

Imprime los puntos de cada ángulo y la nota final.

## Cómo se calcula la nota

- **Puntos por ángulo:** `100 × (1 − desviación / tolerancia)`, con un mínimo de 0. La desviación es la distancia entre el ángulo medido y el ideal.
- **Nota final:** media de los puntos de cada ángulo, ponderada por su importancia.

Los valores ideales, tolerancias e importancias están en `data/rangos.json`.

## Estructura del proyecto

```text
strike-lab-analisis/
├── README.md
├── requirements.txt
├── .gitignore
├── main.py              punto de entrada: llama a las funciones e imprime
├── library/
│   ├── __init__.py
│   ├── geometria.py     cálculo de ángulos
│   └── puntuacion.py    puntos por ángulo y nota
├── data/
│   └── rangos.json
└── tests/
```

`library/` solo contiene funciones que reciben datos y devuelven datos. Todo lo que imprime o lee archivos está en `main.py`.

## Dependencias

Están en `requirements.txt`. Para regenerarlo, con el entorno **activado**:

```bash
pip freeze > requirements.txt
```

ver este curso: https://cursos.devtalles.com/courses/visual-studio-code

## Próximo objetivo
1. Organizar y estructurar mejor el proyecto para que tenga más forma de software.
2. Montar un Walking Skeleton (implementación mínima end-to-end que conecta todas las capas de la arquitectura antes de construir las funcionalidades reales).
  - Frontend (Kotlin/Compose): Una pantalla con un solo botón que hace una petición HTTP.
  - Backend (Python): Un endpoint sencillo (ej. GET /ping o GET /users) que recibe la petición y consulta la base de datos.
  - Base de datos (PostgreSQL): Una tabla mínima con un dato de prueba que el backend lee y devuelve al frontend para mostrarlo en pantalla.
Confirma que las tecnologías se comunican bien entre sí