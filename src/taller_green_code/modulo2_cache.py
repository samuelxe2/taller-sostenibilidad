# ==============================
# MODULO 2: Cache, memoizacion y computacion lazy
# ==============================
#
# INSTRUCCIONES:
# Implementa las versiones "verde" de cada funcion.
# Las versiones contaminantes estan como referencia.

import threading
from concurrent.futures import ThreadPoolExecutor, as_completed


# ============================================================
# VERSION CONTAMINANTE — O(2^n)
# ============================================================

def fib_contaminante(n: int) -> int:
    if n <= 1:
        return n
    return fib_contaminante(n - 1) + fib_contaminante(n - 2)

# ============================================================
# TAREA 1: fib_memo(n) — memoizacion manual con dict, sin lru_cache
# TAREA 2: fib_iterativo(n) — O(n) tiempo, O(1) espacio
# TAREA 3: fib_matrix(n) — O(log n) con exponenciacion de matrices 2x2
# ============================================================


def fib_memo(n: int) -> int:
    pass


def fib_iterativo(n: int) -> int:
    pass


def fib_matrix(n: int) -> int:
    pass


# ============================================================
# VERSION CONTAMINANTE — recalcula cada score sin cache
# ============================================================

def calcular_sin_cache(user_id: str) -> float:
    import random
    return random.random() * 100

# ============================================================
# TAREA: LRUCache desde cero
# ============================================================
# Requisitos:
# - get(key) -> valor o None, O(1)
# - set(key, value) -> None, O(1)
# - evict al insertar cuando capacity alcanzada
# - thread-safe (usa threading.Lock)
# - metodo stats() -> {'hits': int, 'misses': int, 'hit_rate': float}
#
# PISTA: usa un dict + lista doblemente enlazada


class LRUCache:
    def __init__(self, capacity: int):
        pass

    def get(self, key):
        pass

    def set(self, key, value):
        pass

    def stats(self) -> dict:
        pass


# ============================================================
# VERSION CONTAMINANTE — carga todos los usuarios en RAM
# ============================================================

import random as _random


def _cargar_usuario(uid):
    return {'id': uid, 'activo': _random.random() > 0.05, 'score_base': _random.random()}


def _calcular_score(u):
    return u['score_base'] * (1 + _random.random())


def pipeline_contaminante(user_ids: list) -> list:
    usuarios = [_cargar_usuario(uid) for uid in user_ids]
    activos = [u for u in usuarios if u['activo']]
    scores = [_calcular_score(u) for u in activos]
    top = sorted(scores, reverse=True)[:100]
    return top

# ============================================================
# TAREA: pipeline_verde(user_ids) usando generadores
# ============================================================
# Nunca debe tener mas de ~200 usuarios en memoria simultaneamente
# Retorna el top-100 de scores (lista de floats)


def pipeline_verde(user_ids):
    pass


# ============================================================
# TAREA BONUS: pipeline_paralelo(user_ids, workers=4)
# ============================================================
# Usa concurrent.futures para procesar en paralelo
# Retorna el top-100 de scores


def pipeline_paralelo(user_ids, workers=4):
    pass
