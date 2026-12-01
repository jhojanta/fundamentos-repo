"""main.py - Punto de entrada del prototipo Mesa de Partes Digital (Ley N. 31170)."""

from persistencia import leer_desde_archivo, sobrescribir_archivo
from expedientes import (
    registrar_expediente,
    ordenar_expedientes,
    actualizar_estado_expediente,
)
from busqueda import buscar_por_codigo, buscar_por_dni
from validaciones import es_numerico, TIPOS_PERMITIDOS, ESTADOS_PERMITIDOS


def mostrar_menu():
    print("=" * 60)
    print("   MESA DE PARTES DIGITAL - SISTEMA DE GESTION DOCUMENTAL")
    print("=" * 60)
    print(" 1. Registrar nuevo expediente")
    print(" 2. Consultar expediente por codigo")
    print(" 3. Buscar expedientes por DNI")
    print(" 4. Listar todos los expedientes")
    print(" 5. Derivar / Actualizar estado de expediente")
    print(" 6. Salir")
    print("-" * 60)


def mostrar_expediente(reg):
    print(f"  Codigo  : {reg['codigo']}  |  Estado: {reg['estado']}")
    print(f"  Fecha   : {reg['fecha']}  |  Area: {reg['area']}")
    print(f"  Ciudadano: {reg['nombres']} (DNI: {reg['dni']})")
    print(f"  Correo  : {reg['correo']}")
    print(f"  Doc/Fol : {reg['tipo']} ({reg['folios']} folios)")
    print(f"  Asunto  : {reg['asunto']}")


def opcion_registrar(registros):
    print("--- NUEVO REGISTRO DE EXPEDIENTE ---")
    dni = input("DNI (8 digitos): ").strip()
    nombres = input("Nombres y Apellidos: ").strip()
    correo = input("Correo electronico (notificaciones): ").strip()
    print(f"Tipos permitidos: {', '.join(TIPOS_PERMITIDOS)}")
    tipo = input("Tipo de documento: ").strip()
    asunto = input("Asunto del tramite: ").strip()
    folios = input("Cantidad de folios: ").strip()

    registro, ruta_cargo, error = registrar_expediente(
        registros, dni, nombres, correo, tipo, asunto, folios
    )
    if registro is not None:
        print("\n[OK] Expediente registrado con exito.")
        print(f"  Codigo generado : {registro['codigo']}")
        print(f"  Fecha de sellado: {registro['fecha']}")
        print(f"  Notificacion a  : {registro['correo']}")
        print(f"  Cargo guardado  : {ruta_cargo}")
    else:
        print(f"\n[ERROR] {error}")


def opcion_consultar_codigo(registros):
    codigo = input("Ingrese codigo de expediente (ej. 2026-0001): ").strip()
    registro = buscar_por_codigo(registros, codigo)
    if registro is None:
        print(f"\nNo se encontro ningun expediente con el codigo '{codigo}'.")
    else:
        print("\n--- EXPEDIENTE ENCONTRADO ---")
        mostrar_expediente(registro)


def opcion_buscar_dni(registros):
    dni = input("Ingrese DNI a buscar (8 digitos): ").strip()
    if len(dni) != 8 or not es_numerico(dni):
        print("\n[ERROR] El DNI debe tener 8 digitos numericos.")
        return
    encontrados = buscar_por_dni(registros, dni)
    if not encontrados:
        print(f"\nNo existen tramites registrados para el DNI {dni}.")
        return
    print(f"\nSe encontraron {len(encontrados)} expediente(s) para el DNI {dni}:")
    for reg in encontrados:
        print("-" * 45)
        mostrar_expediente(reg)


def opcion_listar_todos(registros):
    if not registros:
        print("No hay expedientes registrados en el sistema.")
        return
    ordenar_expedientes(registros)
    print(f"--- LISTADO GENERAL ORDENADO ({len(registros)} expedientes) ---")
    print(f"{'CODIGO':<10} | {'DNI':<8} | {'TIPO':<10} | {'ESTADO':<10} | {'AREA DESTINO'}")
    print("-" * 65)
    for r in registros:
        print(
            f"{r['codigo']:<10} | {r['dni']:<8} | {r['tipo']:<10} | "
            f"{r['estado']:<10} | {r['area']}"
        )


def opcion_actualizar_estado(registros):
    codigo = input("Ingrese codigo del expediente a actualizar: ").strip()
    expediente = buscar_por_codigo(registros, codigo)
    if expediente is None:
        print(f"\nNo se encontro el expediente '{codigo}'.")
        return

    print("\nExpediente actual:")
    mostrar_expediente(expediente)
    print(f"\nEstados validos: {', '.join(ESTADOS_PERMITIDOS)}")
    nuevo_estado = input("Nuevo estado: ").strip()
    nueva_area = input("Area destino (ej. GERENCIA LEGAL, TESORERIA): ").strip()

    ok, mensaje = actualizar_estado_expediente(registros, expediente, nuevo_estado, nueva_area)
    if ok:
        print(f"\n[OK] {mensaje}")
    else:
        print(f"\n[ERROR] {mensaje}")


def main():
    registros = leer_desde_archivo()
    ordenar_expedientes(registros)
    sobrescribir_archivo(registros)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion (1-6): ").strip()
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
            print("Cerrando Mesa de Partes Digital. Hasta pronto.")
            break
        else:
            print("[ERROR] Opcion no valida. Ingrese un numero del 1 al 6.")

        input("\nPresione Enter para continuar...")
        print()


if __name__ == "__main__":
    main()