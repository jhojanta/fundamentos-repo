"""expedientes.py - Gestion de expedientes: codigo, ordenamiento, registro y derivacion."""

from datetime import date, datetime

from validaciones import validar_expediente, ESTADOS_PERMITIDOS, texto_valido
from persistencia import guardar_en_archivo, sobrescribir_archivo, generar_cargo_txt

FORMATO_FECHA = "%Y-%m-%d %H:%M:%S"


def siguiente_numero(registros, anio):
    """Calcula el siguiente numero correlativo del anio."""
    prefijo = f"{anio}-"
    numeros = [
        int(r["codigo"].split("-")[1])
        for r in registros
        if r["codigo"].startswith(prefijo)
    ]
    return max(numeros, default=0) + 1


def generar_codigo(registros, anio=None):
    """Genera codigo unico con formato AAAA-NNNN (ej. 2026-0001)."""
    if anio is None:
        anio = date.today().year
    return f"{anio}-{siguiente_numero(registros, anio):04d}"


def ordenar_expedientes(registros):
    """Ordenamiento por Insercion (Insertion Sort) ascendente por codigo.
    Garantiza la precondicion de la busqueda binaria. Eficiencia O(n) en listas casi ordenadas."""
    for i in range(1, len(registros)):
        actual = registros[i]
        j = i - 1
        while j >= 0 and registros[j]["codigo"] > actual["codigo"]:
            registros[j + 1] = registros[j]
            j -= 1
        registros[j + 1] = actual


def registrar_expediente(registros, dni, nombres, correo, tipo, asunto, folios_texto):
    """Valida, genera codigo, guarda en archivo, ordena y emite cargo.
    Retorna (registro, ruta_cargo, '') o (None, None, mensaje_error)."""
    es_valido, error = validar_expediente(dni, nombres, correo, tipo, asunto, folios_texto)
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


def actualizar_estado_expediente(registros, expediente, nuevo_estado, nueva_area):
    """Actualiza el estado y area de un expediente y persiste el cambio."""
    nuevo_estado = nuevo_estado.strip().upper()
    if nuevo_estado not in ESTADOS_PERMITIDOS:
        return False, f"Estado no valido. Opciones: {', '.join(ESTADOS_PERMITIDOS)}."
    if not texto_valido(nueva_area):
        return False, "El area destino no puede estar vacia ni contener '|'."

    expediente["estado"] = nuevo_estado
    expediente["area"] = nueva_area.strip().upper()
    sobrescribir_archivo(registros)
    return True, "Estado y derivacion actualizados correctamente."