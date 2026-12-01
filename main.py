"""Registro de Expediente - Mesa de Partes Digital (MPC)
main.py: punto de entrada; muestra el menu y controla el flujo principal.
"""

from persistencia import leer_desde_archivo
from expedientes import registrar_expediente, ordenar_expedientes
from busqueda import buscar_por_codigo, buscar_por_dni
from validaciones import es_numerico


def mostrar_encabezado():
    print("=" * 50)
    print(" REGISTRO DE EXPEDIENTE - MESA DE PARTES DIGITAL")
    print("=" * 50)


def mostrar_menu():
    mostrar_encabezado()
    print(" 1. Registrar expediente")
    print(" 2. Consultar expediente por codigo")
    print(" 3. Buscar expedientes por DNI")
    print(" 4. Salir")
    print("-" * 50)


def mostrar_cargo(registro):
    """Comprobante digital equivalente al cargo entregado en ventanilla."""
    print("\nExpediente registrado correctamente.")
    print("Codigo generado:", registro["codigo"])
    print("Fecha de ingreso:", registro["fecha"])
    print("Cargo digital emitido para:", registro["nombres"])


def mostrar_error():
    print("\nERROR: verifique que el DNI tenga 8 digitos numericos")
    print("y que la cantidad de folios sea un numero entero mayor a 0.")


def mostrar_expediente(registro):
    print("  Codigo :", registro["codigo"])
    print("  Fecha  :", registro["fecha"])
    print("  DNI    :", registro["dni"])
    print("  Nombres:", registro["nombres"])
    print("  Tipo   :", registro["tipo"])
    print("  Asunto :", registro["asunto"])
    print("  Folios :", registro["folios"])


def opcion_registrar(registros):
    dni = input("Ingrese DNI (8 digitos numericos): ").strip()
    nombres = input("Ingrese Nombres y Apellidos: ").strip()
    tipo = input("Ingrese Tipo de documento (FUT, Carta, Oficio): ").strip()
    asunto = input("Ingrese Asunto del tramite: ").strip()
    folios = input("Ingrese cantidad de folios: ").strip()

    registro = registrar_expediente(registros, dni, nombres, tipo, asunto, folios)
    if registro is not None:
        mostrar_cargo(registro)
    else:
        mostrar_error()


def opcion_consultar_codigo(registros):
    codigo = input("Ingrese el codigo del expediente (ej. 2026-0001): ").strip()
    registro = buscar_por_codigo(registros, codigo)
    if registro is None:
        print("\nNo se encontro ningun expediente con el codigo", codigo)
    else:
        print("\nExpediente encontrado:")
        mostrar_expediente(registro)


def opcion_buscar_dni(registros):
    dni = input("Ingrese DNI (8 digitos numericos): ").strip()
    if len(dni) != 8 or not es_numerico(dni):
        print("\nERROR: el DNI debe tener 8 digitos numericos.")
        return
    encontrados = buscar_por_dni(registros, dni)
    if not encontrados:
        print("\nNo hay expedientes registrados para el DNI", dni)
        return
    print(f"\nExpedientes encontrados para el DNI {dni}: {len(encontrados)}")
    for registro in encontrados:
        print()
        mostrar_expediente(registro)


def main():
    registros = leer_desde_archivo()
    ordenar_expedientes(registros)  # la busqueda binaria exige lista ordenada
    opcion = ""

    while opcion != "4":
        mostrar_menu()
        opcion = input("Elija una opcion (1-4): ").strip()
        print()

        if opcion == "1":
            opcion_registrar(registros)
        elif opcion == "2":
            opcion_consultar_codigo(registros)
        elif opcion == "3":
            opcion_buscar_dni(registros)
        elif opcion != "4":
            print("Opcion no valida. Elija un numero del 1 al 4.")

        if opcion != "4":
            input("\nPresione Enter para volver al menu...")
            print()

    print("Fin del registro. Gracias.")


if __name__ == "__main__":
    main()
