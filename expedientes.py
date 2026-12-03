
"""expedientes.py - Gestion de expedientes, registro y derivacion."""

from datetime import date, datetime

from validaciones import (
    validar_expediente,
    ESTADOS_PERMITIDOS,
    texto_valido
)

from persistencia import (
    guardar_en_archivo,
    sobrescribir_archivo,
    generar_cargo_txt,
    guardar_historial
)

FORMATO_FECHA = "%Y-%m-%d %H:%M:%S"


def siguiente_numero(registros, anio):
    """Calcula el siguiente numero correlativo del anio."""

    prefijo = f"{anio}-"

    numeros = [
        int(registro["codigo"].split("-")[1])
        for registro in registros
        if registro["codigo"].startswith(prefijo)
    ]

    return max(numeros, default=0) + 1


def generar_codigo(registros, anio=None):
    """Genera un codigo unico para cada expediente."""

    if anio is None:
        anio = date.today().year

    numero = siguiente_numero(registros, anio)

    return f"{anio}-{numero:04d}"


def ordenar_expedientes(registros):
    """Ordenamiento por insercion ascendente por codigo."""

    for i in range(1, len(registros)):

        actual = registros[i]
        j = i - 1

        while j >= 0 and registros[j]["codigo"] > actual["codigo"]:

            registros[j + 1] = registros[j]
            j -= 1

        registros[j + 1] = actual


def registrar_expediente(
    registros,
    dni,
    nombres,
    correo,
    tipo,
    asunto,
    folios_texto
):
    """Registra un expediente y genera su cargo."""

    es_valido, error = validar_expediente(
        dni,
        nombres,
        correo,
        tipo,
        asunto,
        folios_texto
    )

    if not es_valido:
        return None, None, error

    registro = {
        "codigo": generar_codigo(registros),
        "dni": dni.strip(),
        "nombres": nombres.strip().upper(),
        "correo": correo.strip().lower(),
        "tipo": tipo.strip().upper(),
        "asunto": asunto.strip(),
        "folios": int(folios_texto),
        "fecha": datetime.now().strftime(FORMATO_FECHA),
        "estado": "REGISTRADO",
        "area": "MESA DE PARTES",
    }

    registros.append(registro)

    ordenar_expedientes(registros)

    guardar_en_archivo(registro)

    ruta_cargo = generar_cargo_txt(registro)

    return registro, ruta_cargo, ""


def actualizar_estado_expediente(
    registros,
    expediente,
    nuevo_estado,
    nueva_area
):
    """
    Actualiza el estado y el area del expediente.
    Registra automaticamente el movimiento en historial.txt.
    """

    nuevo_estado = nuevo_estado.strip().upper()
    nueva_area = nueva_area.strip().upper()

    # Validar el nuevo estado.
    if nuevo_estado not in ESTADOS_PERMITIDOS:

        return False, (
            "Estado no valido. Opciones: "
            + ", ".join(ESTADOS_PERMITIDOS)
            + "."
        )

    # Validar el area.
    if not texto_valido(nueva_area):

        return False, (
            "El area destino no puede estar vacia "
            "ni contener '|'."
        )

    # Guardar los valores anteriores.
    estado_anterior = expediente["estado"]
    area_anterior = expediente["area"]

    # Comprobar si realmente existe un cambio.
    if (
        estado_anterior == nuevo_estado
        and area_anterior == nueva_area
    ):

        return False, (
            "No hay cambios: el estado y el area "
            "son iguales a los actuales."
        )

    # Aplicar los nuevos valores.
    expediente["estado"] = nuevo_estado
    expediente["area"] = nueva_area

    try:

        # Actualizar el archivo principal.
        sobrescribir_archivo(registros)

        # Guardar el movimiento en el historial.
        guardar_historial(
            expediente,
            estado_anterior,
            area_anterior
        )

    except OSError as error:

        # Recuperar los valores anteriores en memoria.
        expediente["estado"] = estado_anterior
        expediente["area"] = area_anterior

        # Intentar recuperar el archivo principal.
        try:
            sobrescribir_archivo(registros)
        except OSError:
            pass

        return False, (
            f"No se pudo guardar el cambio en los archivos: {error}"
        )

    return True, (
        "Estado y derivacion actualizados. "
        "Movimiento guardado en historial.txt."
    )
