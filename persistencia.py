"""persistencia.py - Almacenamiento permanente en 'expedientes.txt' y cargos digitales."""

import os

ARCHIVO = "expedientes.txt"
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
    """Carga los expedientes guardados desde el archivo de texto."""
    registros = []
    if not os.path.exists(ARCHIVO):
        return registros

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        for num_linea, linea in enumerate(archivo, start=1):
            linea = linea.strip()
            if not linea:
                continue
            valores = linea.split(SEPARADOR)
            if len(valores) < len(CAMPOS):
                print(f"[Advertencia] Linea {num_linea} omitida por formato incompleto.")
                continue
            try:
                registro = dict(zip(CAMPOS, valores))
                registro["folios"] = int(registro["folios"])
                registros.append(registro)
            except ValueError:
                print(f"[Advertencia] Linea {num_linea} omitida por datos corruptos.")
    return registros


def guardar_en_archivo(registro):
    """Agrega un nuevo expediente al final del archivo."""
    linea = SEPARADOR.join(str(registro[campo]) for campo in CAMPOS)
    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write(linea + "\n")


def sobrescribir_archivo(registros):
    """Reescribe todo el archivo (usado tras ordenar o actualizar estados)."""
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        for registro in registros:
            linea = SEPARADOR.join(str(registro[campo]) for campo in CAMPOS)
            archivo.write(linea + "\n")


def generar_cargo_txt(registro):
    """Emite un comprobante fisico/digital en carpeta 'cargos/' (Ley N. 31170)."""
    os.makedirs(CARPETA_CARGOS, exist_ok=True)
    ruta = os.path.join(CARPETA_CARGOS, f"cargo_{registro['codigo']}.txt")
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