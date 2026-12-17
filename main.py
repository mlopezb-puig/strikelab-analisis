"""Interfaz de consola de StrikeLab: pregunta, llama a library y muestra."""

from library import evaluar, listar_imagenes, listar_tecnicas, listar_usuarios


def mostrar_resultado(
    nombre_usuario: str, nombre_tecnica: str, detalles: list[dict], nota: float
) -> None:
    """Imprime el desglose por ángulo y la nota final."""
    print(f"\n{nombre_usuario} — {nombre_tecnica}")
    for detalle in detalles:
        print(
            f"  {detalle['nombre']}: medido {detalle['medido']}º, "
            f"rango {detalle['rango_min']}–{detalle['rango_max']}, "
            f"tolerancia {detalle['tolerancia']}º, "
            f"importancia {detalle['importancia']} "
            f"-> {detalle['puntos']:.1f} puntos"
        )
    print(f"  Nota total: {nota:.1f}")


def mostrar_evaluacion(
    nombre_usuario: str, nombre_tecnica: str, origen: str = "json"
) -> None:
    """Pide a library la evaluación y la muestra; si los datos fallan, avisa y sigue."""
    try:
        detalles, nota = evaluar(nombre_usuario, nombre_tecnica, origen)
        mostrar_resultado(nombre_usuario, nombre_tecnica, detalles, nota)
    except ValueError as error:
        print(error)


def elegir_opcion(
    titulo: str, opciones: list[str], texto_cero: str = "Volver"
) -> str | None:
    """Muestra una lista numerada y devuelve la opción elegida, o None si se pulsa 0."""
    if not opciones:
        print(f"No hay {titulo.lower()} disponibles.")
        return None

    print(f"\n{titulo}:")
    for numero, opcion in enumerate(opciones, start=1):
        print(f"  {numero}. {opcion}")
    print(f"  0. {texto_cero}")

    while True:
        elegido = input("Elige una opción: ").strip()
        if elegido == "0":
            return None
        if elegido.isdigit() and 1 <= int(elegido) <= len(opciones):
            return opciones[int(elegido) - 1]
        print("Esa opción no existe.")


def opcion_analizar_tecnica() -> None:
    """Pide un boxeador y una técnica, y muestra su evaluación."""
    usuario = elegir_opcion("Boxeador", listar_usuarios())
    if usuario is None:
        return
    tecnica = elegir_opcion("Técnica", listar_tecnicas())
    if tecnica is None:
        return
    mostrar_evaluacion(usuario, tecnica)


def opcion_informe_completo() -> None:
    """Pide un boxeador y evalúa todas las técnicas disponibles."""
    usuario = elegir_opcion("Boxeador", listar_usuarios())
    if usuario is None:
        return
    for tecnica in listar_tecnicas():
        mostrar_evaluacion(usuario, tecnica)


def opcion_evaluar_imagen() -> None:
    """Pide una foto de data/images y evalúa los ángulos medidos en ella."""
    imagen = elegir_opcion("Foto", listar_imagenes())
    if imagen is None:
        return
    usuario, tecnica = imagen.split("_")
    mostrar_evaluacion(usuario, tecnica, "imagen")


# Cada opción del menú principal se describe una sola vez, aquí:
# el texto que se ve -> la función que se ejecuta (sin paréntesis).
# Para añadir una opción basta con escribir su función y añadir una línea.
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


if __name__ == "__main__":
    main()
