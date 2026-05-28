# ==============================
# MODULO 3: Estructuras de datos y acceso a disco
# ==============================
#
# INSTRUCCIONES:
# Implementa las versiones "verde" de cada estructura/algoritmo.
# Las versiones contaminantes estan como referencia.

import math
import hashlib
import csv


# ============================================================
# VERSION CONTAMINANTE — dict plano, 12GB de RAM para 50M URLs
# ============================================================

class DictURLs:
    def __init__(self):
        self.data: dict[str, bool] = {}

    def insert(self, url: str) -> None:
        self.data[url] = True

    def search(self, url: str) -> bool:
        return self.data.get(url, False)

# ============================================================
# TAREA: PatriciaTrie (Trie comprimido)
# ============================================================
# Requisitos:
# - insert(url: str) -> None
# - search(url: str) -> bool   O(m) donde m = len(url)
# - starts_with(prefix: str) -> list[str]  O(m + k)
# - memory_footprint() -> int  (bytes aproximados)
# - El trie comprimido debe usar <=30% de la RAM del dict equivalente
#   para un conjunto de 100k URLs con prefijos comunes
#
# PISTA: en un Trie normal cada caracter es un nodo.
# En un Patricia Trie, comprimes caminos sin bifurcaciones en un solo nodo.


class PatriciaTrie:
    def insert(self, url: str) -> None:
        pass

    def search(self, url: str) -> bool:
        pass

    def starts_with(self, prefix: str) -> list[str]:
        pass

    def memory_footprint(self) -> int:
        pass


# ============================================================
# VERSION CONTAMINANTE — set en RAM para 500M eventos
# ============================================================

class SetDedup:
    def __init__(self):
        self.data: set[str] = set()

    def add(self, item: str):
        self.data.add(item)

    def contains(self, item: str) -> bool:
        return item in self.data

# ============================================================
# TAREA: BloomFilter
# ============================================================
# Filtro de Bloom para deduplicacion sin almacenar elementos.
#
# Requisitos:
# - __init__(n: int, fp_rate: float) — calcula automaticamente
#   tamano optimo del bitarray y numero de hash functions
# - add(item: str) -> None
# - __contains__(item: str) -> bool
# - false_positive_rate() -> float  (tasa real medida)
# - El bitarray debe ser un bytearray, NO una lista de bool
# - Para 1M inserciones con fp_rate=0.01: usar <2MB RAM
#
# Formulas:
#   m = -(n * ln(p)) / (ln(2)^2)   # tamano optimo del bitarray
#   k = (m / n) * ln(2)            # hash functions optimas
#
# PISTA: usa double hashing con sha256 + md5 para generar k posiciones


class BloomFilter:
    def __init__(self, n: int, fp_rate: float):
        pass

    def add(self, item: str):
        pass

    def __contains__(self, item: str) -> bool:
        pass

    def false_positive_rate(self) -> float:
        pass


# ============================================================
# VERSION CONTAMINANTE — carga todo el CSV en RAM (8GB)
# ============================================================

def procesar_csv_contaminante(path: str) -> dict:
    with open(path) as f:
        datos = f.readlines()
    valores = []
    for linea in datos[1:]:
        try:
            valores.append(float(linea.split(',')[1]))
        except (ValueError, IndexError):
            pass
    n = len(valores)
    media = sum(valores) / n
    varianza = sum((x - media) ** 2 for x in valores) / n
    valores.sort()
    p95 = valores[int(n * 0.95)]
    p99 = valores[int(n * 0.99)]
    return {
        'count': n,
        'mean': media,
        'std_dev': math.sqrt(varianza),
        'p95': p95,
        'p99': p99,
    }

# ============================================================
# TAREA: procesar_csv_verde(path, chunk_size=50000)
# ============================================================
# Debe calcular: media, desviacion estandar, percentil 95 y 99
# de la columna 'latency_ms' SIN cargar todo en memoria.
#
# PISTAS:
# - Usa el algoritmo de Welford para media/varianza en streaming
# - Para percentiles: implementa reservoir sampling con 1000 muestras
# - Lee el CSV por chunks/filas, nunca tengas mas de chunk_size
#   lineas en memoria
#
# Algoritmo de Welford (una sola pasada):
#   para cada valor x:
#     count += 1
#     delta = x - mean
#     mean += delta / count
#     delta2 = x - mean
#     M2 += delta * delta2
#   varianza = M2 / count


def procesar_csv_verde(path: str, chunk_size: int = 50000, col_idx: int = 0) -> dict:
    pass
