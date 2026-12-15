from library import (
    calcular_nota,
    calcular_puntos_angulo,
    cargar_tecnica,
    cargar_usuario,
    listar_tecnicas,
    listar_usuarios,
)


def analizar_tecnica(angulos, medidos):
    """Puntúa cada ángulo de una técnica y devuelve (detalles, nota).

    Recibe la definición de la técnica y las mediciones ya cargadas, así que no
    lee archivos ni imprime nada. Da igual si los ángulos vienen de un JSON o
    de un detector de poses.
    """
    detalles = []
    puntos_lista = []
    importancias_lista = []

    for angulo in angulos:
        nombre = angulo.get("nombre", "sin nombre")

        try:
            rango_min = angulo["rango_min"]
            rango_max = angulo["rango_max"]
            tolerancia = angulo["tolerancia"]
            importancia = angulo["importancia"]
        except KeyError as error:
            raise ValueError(f"{nombre}: falta el dato {error} en la técnica.") from error

        if nombre not in medidos:
            raise ValueError(f"{nombre}: no hay ninguna medición de este ángulo.")
        valor_medido = medidos[nombre]

        try:
            puntos = calcular_puntos_angulo(
                valor_medido, rango_min, rango_max, tolerancia
            )
        except ValueError as error:
            raise ValueError(f"{nombre}: {error}") from error

        detalles.append(
            {
                "nombre": nombre,
                "medido": valor_medido,
                "rango_min": rango_min,
                "rango_max": rango_max,
                "tolerancia": tolerancia,
                "importancia": importancia,
                "puntos": puntos,
            }
        )
        puntos_lista.append(puntos)
        importancias_lista.append(importancia)

    return detalles, calcular_nota(puntos_lista, importancias_lista)


def evaluar(nombre_usuario, nombre_tecnica):
    """Carga los datos del boxeador y de la técnica, y delega el cálculo."""
    angulos = cargar_tecnica(nombre_tecnica)
    usuario = cargar_usuario(nombre_usuario)

    medidos = usuario.get("tecnicas", {}).get(nombre_tecnica)
    if medidos is None:
        raise ValueError(f"{nombre_usuario} no tiene mediciones de {nombre_tecnica}.")

    return analizar_tecnica(angulos, medidos)


def mostrar_resultado(nombre_usuario, nombre_tecnica, detalles, nota):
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


def analizar_y_mostrar(nombre_usuario, nombre_tecnica):
    """Evalúa una técnica y la muestra; si los datos fallan, avisa y sigue."""
    try:
        detalles, nota = evaluar(nombre_usuario, nombre_tecnica)
        mostrar_resultado(nombre_usuario, nombre_tecnica, detalles, nota)
    except ValueError as error:
        print(error)


def elegir_opcion(titulo, opciones):
    """Muestra una lista numerada y devuelve la opción elegida, o None si se vuelve."""
    if not opciones:
        print(f"No hay {titulo.lower()} disponibles.")
        return None

    print(f"\n{titulo}:")
    for numero, opcion in enumerate(opciones, start=1):
        print(f"  {numero}. {opcion}")
    print("  0. Volver")

    while True:
        elegido = input("Elige una opción: ").strip()
        if elegido == "0":
            return None
        if elegido.isdigit() and 1 <= int(elegido) <= len(opciones):
            return opciones[int(elegido) - 1]
        print("Esa opción no existe.")


def menu_principal():
    """Muestra el menú principal y devuelve lo que teclee el usuario."""
    print("\n=== StrikeLab ===")
    print("  1. Analizar una técnica")
    print("  2. Informe completo de un boxeador")
    print("  0. Salir")
    return input("Elige una opción: ").strip()


def main():
    while True:
        match menu_principal():
            case "1":
                usuario = elegir_opcion("Boxeador", listar_usuarios())
                if usuario is None:
                    continue
                tecnica = elegir_opcion("Técnica", listar_tecnicas())
                if tecnica is None:
                    continue
                analizar_y_mostrar(usuario, tecnica)
            case "2":
                usuario = elegir_opcion("Boxeador", listar_usuarios())
                if usuario is None:
                    continue
                for tecnica in listar_tecnicas():
                    analizar_y_mostrar(usuario, tecnica)
            case "0":
                print("Hasta luego.")
                break
            case _:
                print("Esa opción no existe.")


if __name__ == "__main__":
    main()
