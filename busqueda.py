
"""busqueda.py - Algoritmos de consulta y filtrado de expedientes."""


def buscar_por_codigo(registros, codigo):
    """Busqueda binaria por codigo. Requiere lista ordenada por codigo."""
    inicio = 0
    fin = len(registros) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2
        actual = registros[medio]["codigo"]

        if actual == codigo:
            return registros[medio]

        if actual < codigo:
            inicio = medio + 1
        else:
            fin = medio - 1

    return None


def buscar_por_dni(registros, dni):
    """Busqueda lineal por DNI. Retorna todos los expedientes del ciudadano."""
    return [
        registro for registro in registros
        if registro["dni"] == dni
    ]


def filtrar_por_estado(registros, estado):
    """
    Filtra los expedientes segun su estado actual.
    Estados: REGISTRADO, DERIVADO, OBSERVADO y ATENDIDO.
    Complejidad temporal: O(n).
    """
    estado = estado.strip().upper()

    return [
        registro for registro in registros
        if registro["estado"] == estado
    ]
