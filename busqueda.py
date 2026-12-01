"""busqueda.py - Consulta de expedientes por codigo (binaria) y por DNI (lineal)."""


def buscar_por_codigo(registros, codigo):
    """Busqueda binaria por codigo. Requiere la lista ordenada por codigo.
    Devuelve el expediente o None. Complejidad O(log n), frente al O(n) de
    revisar el cuaderno hoja por hoja."""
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
    """Un ciudadano puede tener varios expedientes: devuelve una lista
    (vacia si no hay ninguno). Busqueda lineal, O(n)."""
    return [r for r in registros if r["dni"] == dni]
