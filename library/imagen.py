"""Medición de ángulos a partir de una foto, con MediaPipe Pose.

La idea es sacar de una foto los mismos ángulos que hay en los JSON de
data/users, con el mismo formato ({"codo": 177.5, ...}). Así analizar_tecnica()
no necesita saber si los ángulos vienen de un archivo o de una imagen.
"""

import math
from pathlib import Path

import mediapipe as mp
from mediapipe.tasks.python import vision

# Archivo del modelo que usa MediaPipe para reconocer el cuerpo. La versión
# nueva de MediaPipe (mediapipe.tasks) no funciona sin él.
RUTA_MODELO = Path(__file__).parent.parent / "models" / "pose_landmarker_full.task"

# MediaPipe detecta 33 puntos del cuerpo; aquí solo guardo los 10 que necesito
# para los ángulos. A la izquierda, el nombre que uso yo; a la derecha, la
# posición de ese punto en la lista que devuelve MediaPipe.
# Del brazo solo hace falta el izquierdo: las fotos son de guardia ortodoxa y
# golpean con la izquierda.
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

# MediaPipe da a cada punto una "visibilidad" entre 0 y 1: cuánto se fía de
# haberlo encontrado bien. Por debajo de 0.5 prefiero avisar que medir mal.
VISIBILIDAD_MINIMA = 0.5


def angulo_entre(a: tuple, b: tuple, c: tuple) -> float:
    """Ángulo en grados que forman los puntos a, b y c, con el vértice en b.

    Por ejemplo, con hombro, codo y muñeca da lo abierto que está el codo:
    180º es el brazo totalmente estirado.
    """
    # atan2 dice hacia dónde apunta una flecha, como un ángulo. Calculo la
    # dirección de la flecha que va de b a a y la de la flecha que va de b a c.
    angulo_a = math.atan2(a[1] - b[1], a[0] - b[0])
    angulo_c = math.atan2(c[1] - b[1], c[0] - b[0])
    # La diferencia entre las dos direcciones es el ángulo entre ellas.
    grados = abs(math.degrees(angulo_a - angulo_c))
    # Entre dos flechas siempre hay dos ángulos que suman 360º; me quedo con
    # el pequeño, que es el que se ve en el cuerpo.
    if grados > 180:
        grados = 360 - grados
    return grados


def punto_medio(a: tuple, b: tuple) -> tuple:
    """Punto justo en medio de a y b (por ejemplo, el centro de las caderas)."""
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def detectar_puntos(ruta_imagen: Path) -> dict:
    """Busca el cuerpo en la foto y devuelve sus puntos en píxeles.

    Devuelve un diccionario {"codo_izq": (x, y), ...} con los puntos de PUNTOS.
    Si no hay nadie en la foto o algún punto no se ve bien, lanza ValueError
    con un mensaje para el usuario. Así el menú avisa en lugar de cerrarse.
    """
    # Preparo el detector con el modelo y le paso la foto. El "with" cierra el
    # detector al terminar, para no dejarlo ocupando memoria.
    opciones = vision.PoseLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(model_asset_path=str(RUTA_MODELO))
    )
    with vision.PoseLandmarker.create_from_options(opciones) as detector:
        imagen = mp.Image.create_from_file(str(ruta_imagen))
        resultado = detector.detect(imagen)

    # pose_landmarks es una lista con una entrada por persona detectada.
    if not resultado.pose_landmarks:
        raise ValueError(f"{ruta_imagen.name}: no se detecta ninguna persona en la foto.")

    # Me quedo con la primera persona, porque en cada foto solo hay un boxeador.
    landmarks = resultado.pose_landmarks[0]
    puntos = {}
    for nombre, indice in PUNTOS.items():
        landmark = landmarks[indice]
        if landmark.visibility < VISIBILIDAD_MINIMA:
            raise ValueError(
                f"{ruta_imagen.name}: no se ve bien el punto '{nombre}'. "
                "Revisa el encuadre y la luz."
            )
        # MediaPipe da x e y entre 0 y 1 (proporción del ancho y del alto).
        # Las paso a píxeles: si no, en una foto que no es cuadrada un lado
        # contaría más que el otro y los ángulos saldrían deformados.
        puntos[nombre] = (landmark.x * imagen.width, landmark.y * imagen.height)
    return puntos


def medir_angulos_imagen(ruta_imagen: Path) -> dict[str, float]:
    """Mide en la foto todos los ángulos que usan las técnicas.

    Devuelve {"codo": 177.5, "hombro": 97.5, ...}, el mismo formato que las
    mediciones de data/users. Se miden siempre todos los ángulos, y cada
    técnica usa solo los suyos (el jab mira la rodilla adelantada y el
    crochet la trasera).
    """
    p = detectar_puntos(ruta_imagen)

    centro_cadera = punto_medio(p["cadera_izq"], p["cadera_der"])
    centro_hombros = punto_medio(p["hombro_izq"], p["hombro_der"])
    # Un punto inventado 100 píxeles por encima del centro de la cadera, para
    # tener una línea vertical con la que comparar el tronco. Es "- 100"
    # porque en una imagen la y crece hacia abajo.
    encima_cadera = (centro_cadera[0], centro_cadera[1] - 100)

    angulos = {
        # Lo estirado que está el brazo que golpea (180º = recto).
        "codo": angulo_entre(p["hombro_izq"], p["codo_izq"], p["muneca_izq"]),
        # Lo levantado que está el brazo respecto al cuerpo (90º = horizontal).
        "hombro": angulo_entre(p["cadera_izq"], p["hombro_izq"], p["codo_izq"]),
        # Provisional: mide la apertura de piernas. La rotación de cadera de
        # verdad ocurre en profundidad y una foto plana no la puede ver.
        "cadera": angulo_entre(p["rodilla_izq"], centro_cadera, p["rodilla_der"]),
        # Flexión de cada rodilla (180º = pierna recta).
        "rodilla_adelantada": angulo_entre(
            p["cadera_izq"], p["rodilla_izq"], p["tobillo_izq"]
        ),
        "rodilla_trasera": angulo_entre(
            p["cadera_der"], p["rodilla_der"], p["tobillo_der"]
        ),
        # Inclinación del tronco respecto a la vertical (0º = recto).
        "tronco": angulo_entre(encima_cadera, centro_cadera, centro_hombros),
    }

    # Redondeo a un decimal, igual que los datos de los JSON.
    for nombre in angulos:
        angulos[nombre] = round(angulos[nombre], 1)
    return angulos
