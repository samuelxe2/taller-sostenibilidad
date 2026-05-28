# ==============================
# MODULO 1: Complejidad algoritmica y consumo energetico
# ==============================
#
# INSTRUCCIONES:
# Cada funcion tiene una version "contaminante" que NO debes modificar.
# Implementa la version "verde" debajo de cada una.
# Los tests verificaran que tu implementacion:
#   - Produce el mismo resultado que la version contaminante
#   - Usa menos tiempo de CPU (menor complejidad algoritmica)
#
# PISTA: Antes de escribir codigo, identifica la complejidad de la version
# contaminante y piensa en una estructura de datos/algoritmo que la reduzca.

# ============================================================
# VERSION CONTAMINANTE (referencia, NO modificar)
# ============================================================

# VERSION CONTAMINANTE — O(n) por busqueda
def buscar_log_lineal(logs: list[dict], timestamp: int) -> dict | None:
    for entry in logs:
        if entry['ts'] == timestamp:
            return entry
    return None

# ============================================================
# TU TAREA: implementar buscar_log_verde(logs, timestamp)
# ============================================================
# Requisitos:
#  - O(log n) tiempo
#  - Sin imports de bisect (implementa tu la busqueda binaria)
#  - Maneja lista vacia y timestamp inexistente
#  - Asume que logs esta ordenado por 'ts' ascendentemente
#
# Ejemplo:
#   logs = [{'id':'1','ts':100},{'id':'2','ts':200}]
#   buscar_log_verde(logs, 100) -> {'id':'1','ts':100}


def buscar_log_verde(logs: list[dict], timestamp: int) -> dict | None:
    pass


# ============================================================
# VERSION CONTAMINANTE — O(n^2)
# ============================================================

def dedup_contaminante(logs: list[dict]) -> list[dict]:
    resultado = []
    for log in logs:
        if log not in resultado:
            resultado.append(log)
    return resultado

# ============================================================
# TU TAREA: dedup_verde(logs) en O(n) tiempo y O(n) espacio
# ============================================================
# El campo unico es log['id'] (str)
# Debes preservar el orden de primera aparicion


def dedup_verde(logs: list[dict]) -> list[dict]:
    pass


# ============================================================
# VERSION CONTAMINANTE — O(n log n)
# ============================================================

def top_k_contaminante(logs: list[dict], k: int) -> list[dict]:
    return sorted(logs, key=lambda x: x['severity'], reverse=True)[:k]

# ============================================================
# TU TAREA: top_k_verde(logs, k) en O(n log k)
# ============================================================
# Usa un heap manual de tamano maximo k (sin heapq, implementalo tu)
# Los elementos deben ordenarse por 'severity' descendente
# Si k >= len(logs), retorna todos ordenados
# Si k <= 0, retorna lista vacia


def top_k_verde(logs: list[dict], k: int) -> list[dict]:
    pass
