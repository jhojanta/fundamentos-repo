"""busqueda.py - Algoritmos de consulta de expedientes (binaria y lineal)."""


def buscar_por_codigo(registros, codigo):
    """Busqueda binaria por codigo. Requiere lista ordenada por codigo.
    Complejidad temporal: O(log n). Retorna el diccionario o None."""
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
    """Busqueda lineal por DNI. Retorna todos los expedientes del ciudadano.
    Complejidad temporal: O(n)."""
    return [r for r in registros if r["dni"] == dni]


def filtrar_por_estado(registros, estado):
    """Filtra expedientes segun su estado actual. Complejidad: O(n)."""
    estado = estado.strip().upper()
    return [r for r in registros if r["estado"] == estado]