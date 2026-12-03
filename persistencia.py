
"""persistencia.py - Almacenamiento TXT, cargos e historial de movimientos."""

import os
from datetime import datetime

ARCHIVO = "expedientes.txt"
ARCHIVO_HISTORIAL = "historial.txt"
CARPETA_CARGOS = "cargos"

SEPARADOR = "|"

CAMPOS = [
    "codigo",
    "dni",
    "nombres",
    "correo",
    "tipo",
    "asunto",
    "folios",
    "fecha",
    "estado",
    "area",
]


def leer_desde_archivo():
    """Carga los expedientes guardados desde el archivo TXT."""

    registros = []

    if not os.path.exists(ARCHIVO):
        return registros

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:

        for num_linea, linea in enumerate(archivo, start=1):

            linea = linea.strip()

            if not linea:
                continue

            valores = linea.split(SEPARADOR)

            if len(valores) != len(CAMPOS):
                print(
                    f"[Advertencia] Linea {num_linea} "
                    "omitida por formato incorrecto."
                )
                continue

            try:
                registro = dict(zip(CAMPOS, valores))
                registro["folios"] = int(registro["folios"])
                registros.append(registro)

            except ValueError:
                print(
                    f"[Advertencia] Linea {num_linea} "
                    "omitida por datos corruptos."
                )

    return registros


def guardar_en_archivo(registro):
    """Agrega un nuevo expediente al archivo TXT."""

    linea = SEPARADOR.join(
        str(registro[campo]) for campo in CAMPOS
    )

    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write(linea + "\n")


def sobrescribir_archivo(registros):
    """Actualiza todos los expedientes almacenados."""

    with open(ARCHIVO, "w", encoding="utf-8") as archivo:

        for registro in registros:

            linea = SEPARADOR.join(
                str(registro[campo]) for campo in CAMPOS
            )

            archivo.write(linea + "\n")


def generar_cargo_txt(registro):
    """Genera el comprobante de recepcion del expediente."""

    os.makedirs(CARPETA_CARGOS, exist_ok=True)

    ruta = os.path.join(
        CARPETA_CARGOS,
        f"cargo_{registro['codigo']}.txt"
    )

    contenido = (
        "====================================================\n"
        "   CARGO DE RECEPCION - MESA DE PARTES DIGITAL\n"
        "           Cumplimiento Ley N. 31170\n"
        "====================================================\n"
        f" Nro. Expediente : {registro['codigo']}\n"
        f" Fecha y Hora    : {registro['fecha']}\n"
        f" Estado Actual   : {registro['estado']}\n"
        f" Area Asignada   : {registro['area']}\n"
        "----------------------------------------------------\n"
        f" Administrado    : {registro['nombres']}\n"
        f" DNI             : {registro['dni']}\n"
        f" Correo Notif.   : {registro['correo']}\n"
        f" Tipo Documento  : {registro['tipo']}\n"
        f" Asunto          : {registro['asunto']}\n"
        f" Folios          : {registro['folios']}\n"
        "====================================================\n"
        " Conserve este codigo para el seguimiento de su tramite.\n"
    )

    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write(contenido)

    return ruta


def guardar_historial(expediente, estado_anterior, area_anterior):
    """
    Guarda cada cambio de estado o area en historial.txt.
    """

    fecha_hora = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    datos = [
        fecha_hora,
        expediente["codigo"],
        estado_anterior,
        expediente["estado"],
        area_anterior,
        expediente["area"],
    ]

    # Evita que el separador o los saltos de linea
    # alteren el formato del archivo.
    datos = [
        str(dato).replace(SEPARADOR, "/").replace("\n", " ")
        for dato in datos
    ]

    with open(
        ARCHIVO_HISTORIAL,
        "a",
        encoding="utf-8"
    ) as archivo:

        archivo.write(
            SEPARADOR.join(datos) + "\n"
        )


def leer_historial_por_codigo(codigo):
    """
    Busca todos los movimientos de un expediente
    utilizando su codigo.
    """

    movimientos = []

    if not os.path.exists(ARCHIVO_HISTORIAL):
        return movimientos

    with open(
        ARCHIVO_HISTORIAL,
        "r",
        encoding="utf-8"
    ) as archivo:

        for linea in archivo:

            datos = linea.rstrip("\n").split(SEPARADOR)

            if len(datos) != 6:
                continue

            if datos[1] == codigo:

                movimiento = {
                    "fecha": datos[0],
                    "codigo": datos[1],
                    "estado_anterior": datos[2],
                    "estado_nuevo": datos[3],
                    "area_anterior": datos[4],
                    "area_nueva": datos[5],
                }

                movimientos.append(movimiento)

    return movimientos
