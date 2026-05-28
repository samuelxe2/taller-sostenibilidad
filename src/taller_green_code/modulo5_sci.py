# ==============================
# MODULO 5: Medicion real del SCI
# ==============================
#
# INSTRUCCIONES:
# Implementa el harness de medicion y el benchmark integrado.
# Este modulo orquesta todos los anteriores.

import time
import json
import csv
from typing import Callable


# ============================================================
# CLASE DE APOYO: SCI_Result
# ============================================================

class SCI_Result:
    def __init__(self, funcion: str, emisiones: float, duracion: float,
                 unidad_funcional: int, energia: float, reduccion: float = None):
        self.funcion = funcion
        self.emisiones_kg_co2 = emisiones
        self.duracion_segundos = duracion
        self.unidad_funcional = unidad_funcional
        self.sci = emisiones / unidad_funcional if unidad_funcional > 0 else 0.0
        self.energia_kwh = energia
        self.reduccion_vs_baseline = reduccion

    def to_dict(self) -> dict:
        return {
            'funcion': self.funcion,
            'emisiones_kg_co2': self.emisiones_kg_co2,
            'duracion_segundos': self.duracion_segundos,
            'unidad_funcional': self.unidad_funcional,
            'sci': self.sci,
            'energia_kwh': self.energia_kwh,
            'reduccion_vs_baseline': self.reduccion_vs_baseline,
        }


class CompareResult:
    def __init__(self, verde: SCI_Result, contaminante: SCI_Result):
        self.verde = verde
        self.contaminante = contaminante
        self.reduccion_pct = (
            ((contaminante.sci - verde.sci) / contaminante.sci * 100)
            if contaminante.sci > 0
            else 0.0
        )


# ============================================================
# TAREA: SCI_Harness
# ============================================================
# Instrumenta cualquier funcion y calcula su contribucion al SCI.
#
# Requisitos:
# - measure(fn: Callable, args: tuple, functional_unit: int) -> SCI_Result
#   Mide tiempo de ejecucion y estima emisiones basado en CPU time.
#   Formula: emisiones_kg = duracion_segundos * 0.00003 * 400.0
#
# - compare(fn_verde, fn_contaminante, args, fu) -> CompareResult
#   retorna la comparacion con reduccion porcentual de SCI
#
# - export_csv(resultados: list, path: str) -> None
#   exporta los resultados a un archivo CSV con headers correctos
#
# PISTA: usa time.perf_counter() para medir con precision.
# La constante 0.00003 representa kWh por segundo de CPU (~108W).
# La constante 400.0 es la intensidad de carbono promedio (gCO2/kWh).


class SCI_Harness:
    def measure(self, fn: Callable, args: tuple, functional_unit: int,
                name: str = None) -> SCI_Result:
        pass

    def compare(self, fn_verde: Callable, fn_contaminante: Callable,
                args: tuple, fu: int) -> CompareResult:
        pass

    def export_csv(self, resultados: list, path: str) -> None:
        pass


# ============================================================
# TAREA: ejecutar_benchmark_completo()
# ============================================================
# Ejecuta todos los algoritmos de modulos 1-4 instrumentados
# y genera el SCI final del taller.
#
# Retorna un dict con:
# {
#   'sci_total': float,         # SCI promedio de todas las implementaciones verdes
#   'resultados': list[dict],    # Lista de resultados individuales
# }
#
# Debes importar y ejecutar:
# - buscar_log_verde (con datos de prueba)
# - dedup_verde
# - top_k_verde
# - fib_iterativo
# - LRUCache (test de hits/misses)
# - BloomFilter (test de insercion/consulta)
# - procesar_csv_verde (crea un CSV temporal de prueba)
# - CarbonScheduler.schedule
#
# PISTA: crea datos sinteticos pequenos para cada benchmark
# (ej. 10000 logs en vez de 10M). El SCI_Harness se encarga
# de estimar las emisiones proporcionalmente.


def ejecutar_benchmark_completo() -> dict:
    pass


# ============================================================
# CONFIGURACION DE REFERENCIA (no modificar)
# ============================================================

BENCHMARK_CONFIG = {
    "m1_busqueda":      {"n": 1_000_000, "fu": 10_000},
    "m1_dedup":         {"n": 500_000,   "fu": 500_000},
    "m1_topk":          {"n": 1_000_000, "fu": 1_000_000, "k": 10},
    "m2_pipeline":      {"n": 1_000_000, "fu": 1_000_000},
    "m2_lru":           {"ops": 100_000, "fu": 100_000},
    "m3_bloom":         {"n": 1_000_000, "fu": 1_000_000},
    "m3_csv":           {"filas": 5_000_000, "fu": 5_000_000},
    "m4_scheduler":     {"jobs": 100,    "fu": 100},
}
