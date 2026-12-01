"""validaciones.py - Reglas de validacion de entradas y formatos."""

TIPOS_PERMITIDOS = ("FUT", "CARTA", "OFICIO", "SOLICITUD", "MEMORANDUM")
ESTADOS_PERMITIDOS = ("REGISTRADO", "DERIVADO", "OBSERVADO", "ATENDIDO")


def es_numerico(cadena):
    """True si la cadena tiene solo digitos del '0' al '9'."""
    if not cadena:
        return False
    for caracter in cadena:
        if not ("0" <= caracter <= "9"):
            return False
    return True


def texto_valido(cadena):
    """True si el texto no esta vacio y no contiene el separador '|'."""
    limpio = cadena.strip()
    return len(limpio) > 0 and "|" not in limpio


def correo_valido(correo):
    """Valida formato basico de correo electronico (Ley N. 31170 - notificaciones)."""
    correo = correo.strip()
    if not texto_valido(correo) or " " in correo:
        return False
    if correo.count("@") != 1:
        return False
    usuario, dominio = correo.split("@")
    return len(usuario) > 0 and "." in dominio and not dominio.startswith(".") and not dominio.endswith(".")


def validar_expediente(dni, nombres, correo, tipo, asunto, folios_texto):
    """Valida todos los campos del registro. Retorna (True, '') o (False, mensaje_error)."""
    if len(dni) != 8 or not es_numerico(dni):
        return False, "El DNI debe tener exactamente 8 digitos numericos."
    if not texto_valido(nombres) or len(nombres.strip()) < 3:
        return False, "Ingrese nombres y apellidos validos (sin el caracter '|')."
    if not correo_valido(correo):
        return False, "Ingrese un correo electronico valido (ej. ciudadano@dominio.com)."
    if tipo.strip().upper() not in TIPOS_PERMITIDOS:
        return False, f"Tipo no valido. Use uno de: {', '.join(TIPOS_PERMITIDOS)}."
    if not texto_valido(asunto) or len(asunto.strip()) < 5:
        return False, "El asunto debe tener al menos 5 caracteres y no contener '|'."
    if not es_numerico(folios_texto) or int(folios_texto) <= 0:
        return False, "La cantidad de folios debe ser un numero entero mayor a 0."
    return True, ""