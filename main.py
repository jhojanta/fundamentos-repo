
"""main.py - Sistema de Mesa de Partes Digital."""

from persistencia import (
    leer_desde_archivo,
    sobrescribir_archivo,
    leer_historial_por_codigo
)

from expedientes import (
    registrar_expediente,
    ordenar_expedientes,
    actualizar_estado_expediente
)

from busqueda import (
    buscar_por_codigo,
    buscar_por_dni,
    filtrar_por_estado
)

from validaciones import (
    es_numerico,
    TIPOS_PERMITIDOS,
    ESTADOS_PERMITIDOS
)


def mostrar_menu():
    """Muestra el menu principal del sistema."""

    print("=" * 65)
    print("       MESA DE PARTES DIGITAL")
    print("       SISTEMA DE GESTION DOCUMENTAL")
    print("=" * 65)

    print(" 1. Registrar nuevo expediente")
    print(" 2. Consultar expediente por codigo")
    print(" 3. Buscar expedientes por DNI")
    print(" 4. Listar todos los expedientes")
    print(" 5. Derivar / Actualizar estado")
    print(" 6. Filtrar expedientes por estado")
    print(" 7. Consultar historial de movimientos")
    print(" 8. Salir")

    print("-" * 65)


def mostrar_expediente(reg):
    """Muestra los datos de un expediente."""

    print(f"  Codigo   : {reg['codigo']}  | Estado: {reg['estado']}")
    print(f"  Fecha    : {reg['fecha']}  | Area: {reg['area']}")
    print(f"  Ciudadano: {reg['nombres']} (DNI: {reg['dni']})")
    print(f"  Correo   : {reg['correo']}")
    print(f"  Doc/Fol  : {reg['tipo']} ({reg['folios']} folios)")
    print(f"  Asunto   : {reg['asunto']}")


def opcion_registrar(registros):
    """Permite registrar un nuevo expediente."""

    print("--- NUEVO REGISTRO DE EXPEDIENTE ---")

    dni = input("DNI (8 digitos): ").strip()
    nombres = input("Nombres y Apellidos: ").strip()
    correo = input("Correo electronico: ").strip()

    print(
        f"Tipos permitidos: {', '.join(TIPOS_PERMITIDOS)}"
    )

    tipo = input("Tipo de documento: ").strip()
    asunto = input("Asunto del tramite: ").strip()
    folios = input("Cantidad de folios: ").strip()

    registro, ruta_cargo, error = registrar_expediente(
        registros,
        dni,
        nombres,
        correo,
        tipo,
        asunto,
        folios
    )

    if registro is not None:

        print("\n[OK] Expediente registrado con exito.")
        print(f"Codigo generado : {registro['codigo']}")
        print(f"Fecha de sellado: {registro['fecha']}")
        print(f"Notificacion a  : {registro['correo']}")
        print(f"Cargo guardado  : {ruta_cargo}")

    else:

        print(f"\n[ERROR] {error}")


def opcion_consultar_codigo(registros):
    """Consulta un expediente mediante su codigo."""

    codigo = input(
        "Ingrese codigo de expediente (ej. 2026-0001): "
    ).strip()

    registro = buscar_por_codigo(registros, codigo)

    if registro is None:

        print(
            f"\nNo se encontro ningun expediente con el codigo '{codigo}'."
        )

    else:

        print("\n--- EXPEDIENTE ENCONTRADO ---")
        mostrar_expediente(registro)


def opcion_buscar_dni(registros):
    """Busca expedientes pertenecientes a un DNI."""

    dni = input("Ingrese DNI a buscar (8 digitos): ").strip()

    if len(dni) != 8 or not es_numerico(dni):

        print("\n[ERROR] El DNI debe tener 8 digitos numericos.")
        return

    encontrados = buscar_por_dni(registros, dni)

    if not encontrados:

        print(
            f"\nNo existen tramites registrados para el DNI {dni}."
        )
        return

    print(
        f"\nSe encontraron {len(encontrados)} expediente(s):"
    )

    for registro in encontrados:

        print("-" * 45)
        mostrar_expediente(registro)


def opcion_listar_todos(registros):
    """Muestra todos los expedientes registrados."""

    if not registros:

        print("No hay expedientes registrados en el sistema.")
        return

    ordenar_expedientes(registros)

    print(
        f"--- LISTADO GENERAL ORDENADO ({len(registros)} expedientes) ---"
    )

    print(
        f"{'CODIGO':<12} | {'DNI':<8} | "
        f"{'TIPO':<12} | {'ESTADO':<12} | {'AREA DESTINO'}"
    )

    print("-" * 85)

    for registro in registros:

        print(
            f"{registro['codigo']:<12} | "
            f"{registro['dni']:<8} | "
            f"{registro['tipo']:<12} | "
            f"{registro['estado']:<12} | "
            f"{registro['area']}"
        )


def opcion_actualizar_estado(registros):
    """Actualiza el estado y el area de un expediente."""

    codigo = input(
        "Ingrese codigo del expediente a actualizar: "
    ).strip()

    expediente = buscar_por_codigo(registros, codigo)

    if expediente is None:

        print(f"\nNo se encontro el expediente '{codigo}'.")
        return

    print("\n--- EXPEDIENTE ACTUAL ---")
    mostrar_expediente(expediente)

    print(
        f"\nEstados validos: {', '.join(ESTADOS_PERMITIDOS)}"
    )

    nuevo_estado = input("Nuevo estado: ").strip()

    nueva_area = input(
        "Area destino (ej. GERENCIA LEGAL, TESORERIA): "
    ).strip()

    ok, mensaje = actualizar_estado_expediente(
        registros,
        expediente,
        nuevo_estado,
        nueva_area
    )

    if ok:

        print(f"\n[OK] {mensaje}")

    else:

        print(f"\n[ERROR] {mensaje}")


def opcion_filtrar_estado(registros):
    """
    MEJORA 1:
    Filtra expedientes segun su estado actual.
    """

    print("\n--- FILTRAR EXPEDIENTES POR ESTADO ---")

    for numero, estado in enumerate(
        ESTADOS_PERMITIDOS,
        start=1
    ):

        print(f" {numero}. {estado}")

    opcion = input(
        "\nSeleccione el estado que desea consultar: "
    ).strip()

    estados_por_opcion = {
        str(numero): estado
        for numero, estado in enumerate(
            ESTADOS_PERMITIDOS,
            start=1
        )
    }

    estado = estados_por_opcion.get(opcion)

    if estado is None:

        print("[ERROR] Seleccione una opcion de estado valida.")
        return

    encontrados = filtrar_por_estado(registros, estado)

    if not encontrados:

        print(
            f"\nNo hay expedientes con estado {estado}."
        )
        return

    print(
        f"\n--- EXPEDIENTES CON ESTADO: {estado} ---"
    )

    print(
        f"{'CODIGO':<12} | {'DNI':<8} | "
        f"{'TIPO':<12} | {'AREA DESTINO'}"
    )

    print("-" * 75)

    for registro in encontrados:

        print(
            f"{registro['codigo']:<12} | "
            f"{registro['dni']:<8} | "
            f"{registro['tipo']:<12} | "
            f"{registro['area']}"
        )

    print("-" * 75)

    print(
        f"Total de expedientes encontrados: {len(encontrados)}"
    )


def opcion_consultar_historial():
    """
    MEJORA 2:
    Consulta los movimientos guardados en historial.txt.
    """

    print("\n--- HISTORIAL DE MOVIMIENTOS ---")

    codigo = input(
        "Ingrese el codigo del expediente: "
    ).strip()

    movimientos = leer_historial_por_codigo(codigo)

    if not movimientos:

        print("\nNo se encontraron movimientos para ese codigo.")

        print(
            "Verifique el codigo o compruebe que el expediente "
            "haya tenido cambios."
        )

        return

    print(
        f"\n--- HISTORIAL DEL EXPEDIENTE {codigo} ---"
    )

    for numero, movimiento in enumerate(
        movimientos,
        start=1
    ):

        print(f"\nMOVIMIENTO N. {numero}")

        print(
            f"Fecha y hora   : {movimiento['fecha']}"
        )

        print(
            f"Estado anterior: {movimiento['estado_anterior']}"
        )

        print(
            f"Estado nuevo   : {movimiento['estado_nuevo']}"
        )

        print(
            f"Area anterior  : {movimiento['area_anterior']}"
        )

        print(
            f"Area nueva     : {movimiento['area_nueva']}"
        )

        print("-" * 50)

    print(
        f"Total de movimientos: {len(movimientos)}"
    )


def main():
    """Funcion principal del sistema."""

    registros = leer_desde_archivo()

    ordenar_expedientes(registros)

    sobrescribir_archivo(registros)

    while True:

        mostrar_menu()

        opcion = input(
            "Seleccione una opcion (1-8): "
        ).strip()

        print()

        if opcion == "1":

            opcion_registrar(registros)

        elif opcion == "2":

            opcion_consultar_codigo(registros)

        elif opcion == "3":

            opcion_buscar_dni(registros)

        elif opcion == "4":

            opcion_listar_todos(registros)

        elif opcion == "5":

            opcion_actualizar_estado(registros)

        elif opcion == "6":

            opcion_filtrar_estado(registros)

        elif opcion == "7":

            opcion_consultar_historial()

        elif opcion == "8":

            print(
                "Cerrando Mesa de Partes Digital. Hasta pronto."
            )
            break

        else:

            print(
                "[ERROR] Opcion no valida. "
                "Ingrese un numero del 1 al 8."
            )

        input("\nPresione Enter para continuar...")
        print()


if __name__ == "__main__":
    main()

