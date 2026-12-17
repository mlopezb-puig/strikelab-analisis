"""Medición de ángulos a partir de una foto, con MediaPipe Pose."""

import math
from pathlib import Path

import mediapipe as mp
from mediapipe.tasks.python import vision

RUTA_MODELO = Path(__file__).parent.parent / "models" / "pose_landmarker_full.task"

PUNTOS = {
    "hombro_izq": vision.PoseLandmark.LEFT_SHOULDER,
    "hombro_der": vision.PoseLandmark.RIGHT_SHOULDER,
    "codo_izq": vision.PoseLandmark.LEFT_ELBOW,
    "muneca_izq": vision.PoseLandmark.LEFT_WRIST,
    "cadera_izq": vision.PoseLandmark.LEFT_HIP,
    "cadera_der": vision.PoseLandmark.RIGHT_HIP,
    "rodilla_izq": vision.PoseLandmark.LEFT_KNEE,
    "rodilla_der": vision.PoseLandmark.RIGHT_KNEE,
    "tobillo_izq": vision.PoseLandmark.LEFT_ANKLE,
    "tobillo_der": vision.PoseLandmark.RIGHT_ANKLE,
}

VISIBILIDAD_MINIMA = 0.5


def angulo_entre(a: tuple, b: tuple, c: tuple) -> float:
    angulo_a = math.atan2(a[1] - b[1], a[0] - b[0])
    angulo_c = math.atan2(c[1] - b[1], c[0] - b[0])
    grados = abs(math.degrees(angulo_a - angulo_c))
    if grados > 180:
        grados = 360 - grados
    return grados


def punto_medio(a: tuple, b: tuple) -> tuple:
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def detectar_puntos(ruta_imagen: Path) -> dict:
    opciones = vision.PoseLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(model_asset_path=str(RUTA_MODELO))
    )
    with vision.PoseLandmarker.create_from_options(opciones) as detector:
        imagen = mp.Image.create_from_file(str(ruta_imagen))
        resultado = detector.detect(imagen)

    if not resultado.pose_landmarks:
        raise ValueError(f"{ruta_imagen.name}: no se detecta ninguna persona en la foto.")

    landmarks = resultado.pose_landmarks[0]
    puntos = {}
    for nombre, indice in PUNTOS.items():
        landmark = landmarks[indice]
        if landmark.visibility < VISIBILIDAD_MINIMA:
            raise ValueError(
                f"{ruta_imagen.name}: no se ve bien el punto '{nombre}'. "
                "Revisa el encuadre y la luz."
            )
        puntos[nombre] = (landmark.x * imagen.width, landmark.y * imagen.height)
    return puntos


def medir_angulos_imagen(ruta_imagen: Path) -> dict[str, float]:
    p = detectar_puntos(ruta_imagen)

    centro_cadera = punto_medio(p["cadera_izq"], p["cadera_der"])
    centro_hombros = punto_medio(p["hombro_izq"], p["hombro_der"])
    encima_cadera = (centro_cadera[0], centro_cadera[1] - 100)

    angulos = {
        "codo": angulo_entre(p["hombro_izq"], p["codo_izq"], p["muneca_izq"]),
        "hombro": angulo_entre(p["cadera_izq"], p["hombro_izq"], p["codo_izq"]),
        "cadera": angulo_entre(p["rodilla_izq"], centro_cadera, p["rodilla_der"]),
        "rodilla_adelantada": angulo_entre(
            p["cadera_izq"], p["rodilla_izq"], p["tobillo_izq"]
        ),
        "rodilla_trasera": angulo_entre(
            p["cadera_der"], p["rodilla_der"], p["tobillo_der"]
        ),
        "tronco": angulo_entre(encima_cadera, centro_cadera, centro_hombros),
    }

    for nombre in angulos:
        angulos[nombre] = round(angulos[nombre], 1)
    return angulos
